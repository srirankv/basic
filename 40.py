class Car:
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print(f"The Car {self.model} of {self.make} which was made in {self.year} is starting")


sierra = Car("Tata","Sierra","2026")

sierra.start_engine()
