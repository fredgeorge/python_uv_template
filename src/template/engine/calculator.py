"""Core engine functionality for the template project."""


class Calculator:
    """A simple calculator class demonstrating engine functionality."""

    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Divide a by b.

        Raises:
            ValueError: If b is zero.
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


class DataProcessor:
    """Processes and transforms data."""

    def __init__(self, data: list):
        """Initialize with a list of data."""
        self.data = data

    def get_sum(self) -> float:
        """Calculate the sum of all data."""
        return sum(self.data)

    def get_average(self) -> float:
        """Calculate the average of all data."""
        if not self.data:
            raise ValueError("Cannot calculate average of empty list")
        return self.get_sum() / len(self.data)

    def get_max(self) -> float:
        """Get the maximum value."""
        if not self.data:
            raise ValueError("Cannot get max of empty list")
        return max(self.data)

    def get_min(self) -> float:
        """Get the minimum value."""
        if not self.data:
            raise ValueError("Cannot get min of empty list")
        return min(self.data)
