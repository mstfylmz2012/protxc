def greet(name="Databricks"):
    if not name.strip():
        raise ValueError("Name cannot be empty")

    return f"Hello, {name}!!!!!"
