class BPEModel:
    def __init__(self):
        self.name = "Simple Split Model"

    def tokenize(self, text: str):
        # Твоя логика из строки 12
        return text.split()

# Создаем объект сразу
model = BPEModel()
