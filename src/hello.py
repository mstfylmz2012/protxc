def greet(name: str = "Databricks") -> str:
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name cannot be empty")
    return f"Hello, {cleaned}!"


if __name__ == "__main__":
    print(greet())
