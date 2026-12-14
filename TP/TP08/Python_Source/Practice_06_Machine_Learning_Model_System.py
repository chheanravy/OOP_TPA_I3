# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Practice 6 — Machine Learning Model System

from abc import ABC, abstractmethod
from statistics import mean

class MLModel(ABC):
    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass

    def validate(self, X, y):
        if not X or len(X) != len(y):
            raise ValueError("X and y must be nonempty and have equal lengths")

class LinearRegression(MLModel):
    def __init__(self):
        self.slope = 0.0
        self.intercept = 0.0

    def train(self, X, y):
        self.validate(X, y)
        x_mean, y_mean = mean(X), mean(y)
        denominator = sum((x - x_mean)**2 for x in X)
        self.slope = (sum((x-x_mean)*(t-y_mean) for x,t in zip(X,y)) / denominator
                      if denominator else 0.0)
        self.intercept = y_mean - self.slope * x_mean

    def predict(self, X):
        return [self.slope * x + self.intercept for x in X]

class DecisionTree(MLModel):
    def __init__(self):
        self.threshold = None
        self.left = self.right = 0.0

    def train(self, X, y):
        self.validate(X, y)
        values = sorted(set(X))
        self.threshold = None
        self.left = self.right = mean(y)
        best_error = sum((t - self.left)**2 for t in y)
        for a, b in zip(values, values[1:]):
            threshold = (a + b) / 2
            left = [t for x, t in zip(X, y) if x <= threshold]
            right = [t for x, t in zip(X, y) if x > threshold]
            l_mean, r_mean = mean(left), mean(right)
            error = sum((t-l_mean)**2 for t in left) + sum((t-r_mean)**2 for t in right)
            if error < best_error:
                best_error = error
                self.threshold = threshold
                self.left, self.right = l_mean, r_mean

    def predict(self, X):
        return [self.left if self.threshold is None or x <= self.threshold
                else self.right for x in X]

class NeuralNetwork(MLModel):
    def __init__(self, learning_rate=0.01, epochs=2000):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weight = self.bias = 0.0

    def train(self, X, y):
        self.validate(X, y)
        self.weight = self.bias = 0.0
        n = len(X)
        for _ in range(self.epochs):
            errors = [self.weight*x + self.bias - t for x,t in zip(X,y)]
            dw = 2 * sum(e*x for e,x in zip(errors,X)) / n
            db = 2 * sum(errors) / n
            self.weight -= self.learning_rate * dw
            self.bias -= self.learning_rate * db

    def predict(self, X):
        return [self.weight*x + self.bias for x in X]

def run_model(model):
    X, y = [1, 2, 3, 4], [2, 4, 6, 8]
    model.train(X, y)
    predictions = model.predict([2, 5])
    print(type(model).__name__, "trained")
    print("Predictions for [2, 5]:", [round(p, 4) for p in predictions])
    return predictions

models = [LinearRegression(), DecisionTree(), NeuralNetwork()]
results = [run_model(model) for model in models]
assert results[0] == [4.0, 10.0]
assert results[1] == [3.0, 7.0]
assert all(abs(a-b) < 0.02 for a,b in zip(results[2], [4, 10]))
