import os

PROJECT_DIR = "/home/danil/Programming/llm/my-project"  # поменяйте на свой путь

def _safe_path(path: str) -> str:
    """Приводит путь к проекту и запрещает выходить за его пределы."""
    abs_path = os.path.realpath(os.path.join(PROJECT_DIR, path))
    if not abs_path.startswith(os.path.realpath(PROJECT_DIR) + os.sep):
        raise ValueError(f"Путь вне папки проекта запрещён: {path}")
    return abs_path

@tool
def list_dir(path: str = ".") -> str:
    """Показывает файлы и папки внутри проекта."""
    try:
        root = _safe_path(path)
        entries = os.listdir(root)
        result = []
        for name in sorted(entries):
            full = os.path.join(root, name)
            prefix = "[dir] " if os.path.isdir(full) else "      "
            result.append(prefix + name)
        return "\n".join(result) if result else "Папка пуста."
    except Exception as e:
        return f"Ошибка: {e}"

@tool
def read_file(path: str) -> str:
    """Читает содержимое файла в проекте."""
    try:
        with open(_safe_path(path), encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Ошибка: файл '{path}' не найден."

@tool
def write_file(path: str, content: str) -> str:
    """Создаёт новый файл или полностью перезаписывает существующий."""
    answer = interrupt({
        "question": "Разрешаете запись в файл?",
        "path": path,
        "content": content,
    })
    if answer != "yes":
        return f"Запись в {path} отменена."
    abs_path = _safe_path(path)
    os.makedirs(os.path.dirname(abs_path), exist_ok=True)
    with open(abs_path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"OK: записано {path}"

@tool
def edit_file(path: str, old: str, new: str) -> str:
    """Точечная правка: заменяет фрагмент old на new в существующем файле."""
    answer = interrupt({
        "question": "Разрешаете правку файла?",
        "path": path,
        "old": old,
        "new": new,
    })
    if answer != "yes":
        return f"Правка {path} отменена."
    try:
        with open(_safe_path(path), encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return f"Ошибка: файл '{path}' не найден."
    count = text.count(old)
    if count == 0:
        return f"Ошибка: фрагмент не найден в {path}. Прочитай файл и найди точный текст."
    if count > 1:
        return f"Ошибка: фрагмент встречается {count} раз в {path}. Укажи более длинный уникальный фрагмент."
    with open(_safe_path(path), "w", encoding="utf-8") as f:
        f.write(text.replace(old, new, 1))
    return f"OK: правка применена к {path}"

@tool
def delete_file(path: str) -> str:
    """Удаляет файл в проекте."""
    answer = interrupt({"question": "Разрешаете удалить файл?", "path": path})
    if answer != "yes":
        return f"Удаление {path} отменено."
    try:
        os.remove(_safe_path(path))
        return f"OK: удалён {path}"
    except FileNotFoundError:
        return f"Ошибка: файл '{path}' не найден."

tools = [list_dir, read_file, write_file, edit_file, delete_file]

system_prompt = (
    f"Ты — агент-программист. Папка проекта: {PROJECT_DIR}. "
    "Сначала изучай структуру проекта через list_dir и читай нужные файлы, "
    "потом вноси правки через edit_file (предпочтительно) или write_file "
    "(только для новых файлов). Всегда объясняй, что и зачем ты меняешь."
)

agent = create_react_agent(llm, tools, checkpointer=checkpointer, prompt=system_prompt)
