from financial_record import FinancialRecord

class Expense(FinancialRecord):
    def __init__(self, date, amount, description, category, payment_method):

        super().__init__(date, amount, description)

        self.category = category
        self.payment_method = payment_method

    def display_details(self):
        super().display_details()
        print(f"Category: {self.category}")
        print(f"Payment method: {self.payment_method}")