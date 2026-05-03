class Vehicle:
    def __init__(self, mark, model, birth_year, status):
        self.mark = mark
        self.model = model
        self.birth_year = birth_year
        self.status = status

    def display_info(self):
        print(f'{self.mark}, {self.model}, {self.birth_year}, {self.status}')

    def change_status(self, another_status):
        self.status = another_status

honda = Vehicle('Honda', 'Prelude', 1998, "On Sale")
honda.display_info()
honda.change_status('Sold')
honda.display_info()
