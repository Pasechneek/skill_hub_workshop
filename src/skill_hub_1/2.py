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

checkpointer = InMemorySaver()  # хранит состояние между вызовами

@tool
def read_file(path: str) -> str:
    """Читает содержимое файла по указанному пути."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Ошибка: файл '{path}' не найден."

@tool
def write_file(path: str, content: str) -> str:
    """Записывает текст в файл, перезаписывая содержимое."""
    # вот здесь агент останавливается и ждёт человека
    answer = interrupt({
        "question": "Разрешаете запись в файл?",
        "path": path,
        "content": content,
    })
    if answer != "yes":
        return f"Запись в {path} отменена пользователем."
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"OK: записано {path}"

agent = create_react_agent(llm, [read_file, write_file],
                           checkpointer=checkpointer)

config = {"configurable": {"thread_id": "session-1"}}


result = agent.invoke({
    "messages": [{"role": "user", "content": "Прочитай notes.txt и перепиши его, заменив 'да' на 'нет'"}]
}, config)
