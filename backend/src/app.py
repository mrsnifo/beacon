from robyn import Robyn


class App(Robyn):

    def __init__(self) -> None:
        super().__init__(__file__)
        self.startup_handler(self.on_startup)
        self.shutdown_handler(self.on_shutdown)

    def on_startup(self):
        print("works")

    def on_shutdown(self):
        print("nort badd")



if __name__ == "__main__":
    App().start()
