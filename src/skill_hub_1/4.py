from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver

llm = ChatOpenAI(
    base_url="http://localhost:8080/v1",
    api_key="none",
    model="local-model",
    temperature=0.2,
)
checkpointer = InMemorySaver()

@tool
def read_file(path: str) -> str:
    """Читает содержимое файла."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Ошибка: файл '{path}' не найден."

@tool
def write_file(path: str, content: str) -> str:
    """Записывает текст в файл, перезаписывая содержимое."""
    answer = interrupt({
        "question": "Разрешаете запись в файл?",
        "path": path,
        "content": content,
    })
    if answer != "yes":
        return f"Запись в {path} отменена."
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"OK: записано {path}"

agent = create_react_agent(llm, [read_file, write_file], checkpointer=checkpointer)
config = {"configurable": {"thread_id": "session-1"}}


def run_agent(user_text: str) -> str:
    """Отправляет сообщение агенту, обрабатывает паузы, возвращает финальный ответ."""
    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_text}]},
        config,
    )
    # цикл по всем прерываниям: агент может попросить разрешения несколько раз
    while "__interrupt__" in result:
        intr = result["__interrupt__"][0].value
        print(f"\n[Агент просит разрешения] {intr['question']}")
        print(f"  Файл: {intr['path']}")
        print("  Содержимое:")
        print(intr["content"])
        ans = input("\nРазрешить? (yes/no): ").strip().lower()
        result = agent.invoke(Command(resume=ans), config)
    return result["messages"][-1].content


# --- основной цикл диалога ---
print("Агент готов. Пустой ввод или 'exit' — выход.")

first = True
while True:
    if first:
        user = input("\nВы: ")
        first = False
    else:
        user = input("\nЕсть ещё замечания? (текст замечания / нет): ")

    if user.strip().lower() in ("нет", "no", ""):
        print("Завершаем. Пока!")
        break
    if user.strip().lower() in ("exit", "quit"):
        break

    print("\n>>> Агент думает (на CPU это может занять несколько минут)...")
    reply = run_agent(user)
    print(f"\nАгент: {reply}")
