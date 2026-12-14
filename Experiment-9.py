from unittest.mock import Mock

# Calculator class
class Calculator:
    def __init__(self, obj):
        self.obj = obj

    def add(self, a, b):
        return self.obj.add(a, b)

# Create mock object
m = Mock()

# Set fake result
m.add.return_value = 30

# Inject dependency
c = Calculator(m)

# Test addition
print("Addition:", c.add(10, 20))

print("Test Passed")
