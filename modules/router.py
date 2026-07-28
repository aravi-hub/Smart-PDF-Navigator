def detect_topic(question: str) -> str:
    q = question.lower()

    vb_keywords = [
        "vb", "visual basic", "dialog", "textbox", "command button",
        "form", "label", "checkbox", "radiobutton"
    ]

    db_keywords = [
        "dbms", "database", "rdbms", "sql", "table", "oracle",
        "mysql", "normalization", "primary key", "foreign key"
    ]

    python_keywords = [
        "python", "loop", "function", "list", "tuple", "dictionary",
        "class", "module", "exception", "file handling"
    ]

    if any(word in q for word in vb_keywords):
        return "vb"

    if any(word in q for word in db_keywords):
        return "database"

    if any(word in q for word in python_keywords):
        return "python"

    return "general"