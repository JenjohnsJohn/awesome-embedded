class Ring:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.items = []

    def put(self, value):
        if len(self.items) == self.capacity:
            return False
        self.items.append(value)
        return True

    def get(self):
        return self.items.pop(0) if self.items else None
