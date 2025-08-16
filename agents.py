class Agent:
    def __init__(self, name):
        self.name = name

    def ask(self, question):
        # Simple placeholder response
        return f"{self.name} received your question: '{question}'"