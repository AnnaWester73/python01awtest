def hello_lines(name: str) -> list[str]:
    return ["Hello world", f"This program was made by {name}"]


def run_hello() -> None:
    # Byt till ditt namn
    for line in hello_lines("Ditt Namn"):
        print(line)
