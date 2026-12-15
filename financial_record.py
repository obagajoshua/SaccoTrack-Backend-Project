class FinancialRecord:
    def __init__(self, date, amount, description):

        if amount < 0:
            raise ValueError("Amount cannot be negative")

        # Parent attributes
        self.date = date
        self.amount = amount
        self.description = description

    def display_details(self):
        print(f"Date: {self.date}")
        print(f"Amount: KSh {self.amount}")
        print(f"Description: {self.description}")