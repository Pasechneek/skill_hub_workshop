# pip install langchain langchain-openai langgraph

# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langgraph.prebuilt import create_react_agent

# llm = ChatOpenAI(
#     base_url="http://localhost:8080/v1",
#     api_key="none",  # llama-server ключ не требует, но поле обязательно
#     model="local-model",  # имя можно любое, сервер его не проверяет
#     temperature=0.2,
# )

# @tool
# def read_file(path: str) -> str:
#     """Читает содержимое файла."""
#     with open(path, encoding="utf-8") as f:
#         return f.read()

# @tool
# def write_file(path: str, content: str) -> str:
#     """Записывает текст в файл."""
#     with open(path, "w", encoding="utf-8") as f:
#         f.write(content)
#     return f"OK: записано {path}"

# agent = create_react_agent(llm, [read_file, write_file])

# result = agent.invoke({
#     "messages": [{"role": "user", "content": "Прочитай notes.txt и перепиши его, заменив все 'да' на 'нет'"}]
# })
# print(result["messages"][-1].content)



def main() -> None:
    print("Hello from skill-hub-1!")
