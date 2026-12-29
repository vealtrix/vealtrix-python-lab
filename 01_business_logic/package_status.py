"""
Vealtrix Python Lab
Exercise 01: Package Status

Concepts:
- Functions
- Conditional logic
- Input validation
- Business rules

Inspired by EM Dance Academy.
"""


def get_package_status(remaining_classes: int) -> str:
    if remaining_classes < 0:
        return "Invalid value"

    if remaining_classes == 0:
        return "Completed"

    if remaining_classes <= 2:
        return "Running low"

    return "Active"


# Example usage
if __name__ == "__main__":
    examples = [10, 5, 2, 1, 0, -1]

    for classes in examples:
        status = get_package_status(classes)
        print(f"Remaining classes: {classes} | Status: {status}")
