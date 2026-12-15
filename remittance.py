from financial_record import FinancialRecord

class Remittance(FinancialRecord):
    def __init__(self, date, actual_amount, description, expected_amount, vehicle):

        super().__init__(date, actual_amount, description)    #super gives access to parent class, and the constructor calls the parent's constructors

        if expected_amount < 0:
            raise ValueError("Expected amount cannot be negative")

        self.expected_amount = expected_amount
        self.vehicle = vehicle
    
    def calculate_shortfall(self):
        shortfall = self.expected_amount - self.amount
        return max(0, shortfall)

    def display_details(self):
        super().display_details()
        print(f"Vehicle: {self.vehicle.registration}")
        print(f"Expected amount: KES {self.expected_amount}")
        print(f"Shortfall: KES {self.calculate_shortfall()}")