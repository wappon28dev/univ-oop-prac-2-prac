from dataclasses import dataclass  # noqa: N999


@dataclass
class SayHello:
    target: str = "World"

    def say(self) -> None:
        print(f"Hello, {self.target}!!")


if __name__ == "__main__":
    app = SayHello()
    app.say()
    app = SayHello("Someone")
    app.say()
