def greet(name: str) -> str:
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("Name cannot be empty")
    return f"My name is {cleaned}, I am Aspiring Data Scientist"

if __name__ == "__main__":
    print(greet("Tanish Shaikh"))
