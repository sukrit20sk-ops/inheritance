class Birdi:
    def __init__(self):
        print("Birdi id ready")

    def who_am_i(self):
        print("Birdi")

    def swim(self):
        print("swim faster")

class Penguin(Birdi):
    def __init__(self):
        super().__init__()
        print("Penguin is ready")

    def who_am_i(self):
        print("Penguin")

    def run(self):
        print("Run faster")

peggy = Penguin()
peggy.who_am_i()
peggy.swim()
peggy.run()