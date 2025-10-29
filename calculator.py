class Calculator:
    def __init__(self, op1: float, op2: float):
        self.op1 = op1
        self.op2 = op2

    def sum(self):
        return self.op1 + self.op2

    def subtract(self):
        return self.op1 - self.op2

    def multiply(self):
        return self.op1 * self.op2

    def divide(self):
        if self.op2 != 0:
            return self.op1 / self.op2
        else:
            print("Nie można dzielić przez zero")


if __name__ == "__main__":
    kalkulator1 = Calculator(op1=14, op2=7)
    print(kalkulator1.sum())
    print(kalkulator1.subtract())
    print(kalkulator1.multiply())
    print(kalkulator1.divide())

    kalkulator2 = Calculator(op1=14, op2=0)
    print(kalkulator2.divide())