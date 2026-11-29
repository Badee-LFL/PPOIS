class User:
    def __init__(self, user_id: int, name: str, email: str):
        self.user_id, self.name, self.email, self.is_active = user_id, name, email, True
    def deactivate(self): self.is_active = False