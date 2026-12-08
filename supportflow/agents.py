class Agent:
    def __init__(self, name):
        self.rename(name)

    def introduce(self):
        return f"Agent: {self.name}"

    def rename(self, new_name):
        name = new_name.strip()
        if name == "":
            raise ValueError("Agent name cannot be empty")
        self.name = name


if __name__ == "__main__":
    first = Agent("  Alice  ")
    print(first.introduce())
    # first = Agent("Alice")
    # second = Agent("Kate")

    # first.rename("  Alex  ")  # имя станет "Alex"
    # first.rename("   ")

    # first.rename("Alex")

    # print(first.introduce())
    # print(second.introduce())
