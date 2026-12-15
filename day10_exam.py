def build_category_label(category: str | None, count: int) -> str:
    if category is None:
        return "uncategorized"
    category_s = category.strip().lower()
    if category_s == "":
        raise ValueError("Category cannot be empty")
    if count < 0:
        raise ValueError("Count cannot be negative")

    return f"{category}: {count}"


if __name__ == "__main__":
    print(build_category_label("  BILLING  ", 3))  # "billing: 3"
    print(build_category_label(None, 0))  # "uncategorized: 0"
    build_category_label("   ", 2)  # ValueError
    build_category_label("delivery", -1)  # ValueError
