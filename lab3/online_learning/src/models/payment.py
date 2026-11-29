from src.exceptions import PaymentFailedException
class Payment:
    def __init__(self, amount: float, method: str): self.amount, self.method, self.status = amount, method, "Pending"
    def process(self):
        if self.amount <= 0: raise PaymentFailedException("Invalid amount")
        self.status = "Completed"