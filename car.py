class Car:
    def __init__(self,plate,total_fines):
        self.plate = plate
        self.total_fines = total_fines
    def add_fine(self,amount):
        self.total_fines += amount
    def get_total_fines(self):
        return self.total_fines