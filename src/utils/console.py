def print_step(step_number: int, title: str) -> None:
    print("\n" + "-" * 72)
    print(f"STEP {step_number}: {title}")
    print("-" * 72)


def print_detail(label: str, value: str) -> None:
    print(f"{label}: {value}")
