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
    """Записывает текст в файл."""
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

print(">>> Запускаю агента (на CPU генерация может занять несколько минут)...")
result = agent.invoke({
    "messages": [{"role": "user", "content": "Прочитай файл src/skill_hub_1/currate.py и напиши в него функцию cuurate(), которая будет возвращать в командную строку число 75"}]
}, config)

print(">>> invoke вернулся, ключи результата:", list(result.keys()))

if "__interrupt__" in result:
    print(">>> Агент запросил разрешение:", result["__interrupt__"][0].value)
    ans = input("Разрешить? (yes/no): ")
    result = agent.invoke(Command(resume=ans), config)

print(">>> Финальный ответ агента:")
print(result["messages"][-1].content)
