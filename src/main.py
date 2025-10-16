import modules.SayHello as App


def run() -> None:
    app = App.SayHello("Git")
    app.say()


if __name__ == "__main__":
    run()
