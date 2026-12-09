"""TP-07 Practice 6: AI and Data Science Model System (overriding)"""


class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print(f"Training {self.model_name} ...")

    def predict(self, data):
        return None


class LinearRegression(MLModel):
    def __init__(self, learning_rate=0.01):
        super().__init__("Linear Regression", learning_rate)

    def train(self):
        print(f"Training {self.model_name} ...")

    def predict(self, data):
        return 125.5


class DecisionTree(MLModel):
    def __init__(self, learning_rate=0.1):
        super().__init__("Decision Tree", learning_rate)

    def train(self):
        print(f"Training {self.model_name} ...")

    def predict(self, data):
        return "Class A"


class NeuralNetwork(MLModel):
    def __init__(self, learning_rate=0.001, epochs=100):
        super().__init__("Neural Network", learning_rate)
        self.epochs = epochs

    def train(self):
        print(f"Epochs : {self.epochs}")
        print(f"Training {self.model_name} ...")

    def predict(self, data):
        return 0.95


if __name__ == "__main__":
    print("========== MACHINE LEARNING MODELS ==========\n")

    models = [LinearRegression(), DecisionTree(), NeuralNetwork()]
    sample_data = [1, 2, 3]

    for model in models:
        print(f"Model : {model.model_name}")
        model.train()
        print(f"Prediction : {model.predict(sample_data)}")
        print()
