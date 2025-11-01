class Car:
    def __init__(self, model):
        self.model = model
        self.running = False
    def start(self):
        self.running = True
        print(f"{self.model} запущено.")
    def stop(self):
        self.running = False
        print(f"{self.model} зупинено.")
car = Car("Tesla Model S")
car.start()
car.stop()
