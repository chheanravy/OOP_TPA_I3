# CHHEAN Ravy | e20241154 | I3-AMS
# TP 8 | Homework — Data Analysis System

from abc import ABC, abstractmethod
import statistics
import math

class DataProcessor(ABC):
    def __init__(self, data):
        self.data = list(data)
        if not self.data:
            raise ValueError("Dataset cannot be empty")
        if not all(isinstance(x, (int, float)) and math.isfinite(x) for x in self.data):
            raise ValueError("Dataset must contain finite numerical values")

    @abstractmethod
    def process(self):
        pass

    @abstractmethod
    def summary(self):
        pass

    def __str__(self):
        return f"{type(self).__name__}: {self.data}"

    def __len__(self):
        return len(self.data)

    def __add__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented
        return type(self)([x + other for x in self.data])

    def __mul__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented
        return type(self)([x * other for x in self.data])

class NumericalProcessor(DataProcessor):
    def process(self):
        return {"Sum": sum(self.data), "Mean": statistics.mean(self.data),
                "Minimum": min(self.data), "Maximum": max(self.data)}

    def summary(self):
        print("Numerical summary")
        for key, value in self.process().items():
            print(f"{key}: {value}")

class StatisticalProcessor(DataProcessor):
    def normalize(self):
        low, high = min(self.data), max(self.data)
        if low == high:
            return [0.0 for _ in self.data]
        return [(x-low)/(high-low) for x in self.data]

    def process(self):
        return {"Standard deviation": statistics.pstdev(self.data),
                "Normalized data": self.normalize()}

    def summary(self):
        print("Statistical summary")
        for key, value in self.process().items():
            print(f"{key}: {value}")

def run_processor(processor):
    result = processor.process()
    processor.summary()
    return result

data = [10, 20, 30, 40, 50]
numerical = NumericalProcessor(data)
statistical = StatisticalProcessor(data)
numerical_result = run_processor(numerical)
statistical_result = run_processor(statistical)
print("\nSpecial methods:")
for processor in [numerical, statistical]:
    print("Original:", processor)
    print("Length:", len(processor))
    print("Addition:", processor + 5)
    print("Multiplication:", processor * 2)
    assert len(processor) == 5
    assert (processor + 5).data == [15, 25, 35, 45, 55]
    assert (processor * 2).data == [20, 40, 60, 80, 100]
    assert type(processor + 5) is type(processor)
    assert processor.data == data
assert numerical_result == {"Sum": 150, "Mean": 30, "Minimum": 10, "Maximum": 50}
assert math.isclose(statistical_result["Standard deviation"], math.sqrt(200))
assert statistical_result["Normalized data"] == [0, .25, .5, .75, 1]
assert StatisticalProcessor([7,7]).normalize() == [0,0]
