# Паттерн Стратегия (Strategy)
# Позволяет выбирать алгоритм во время выполнения

class PaymentStrategy:
    """Абстрактная стратегия - определяет интерфейс для всех алгоритмов"""
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    """Конкретная стратегия 1: оплата кредитной картой"""
    def pay(self, amount):
        return f"Оплачено ${amount} кредитной картой"

class PayPalPayment(PaymentStrategy):
    """Конкретная стратегия 2: оплата через PayPal"""
    def pay(self, amount):
        return f"Оплачено ${amount} через PayPal"

class ShoppingCart:
    """Контекст, который использует стратегию"""
    def __init__(self):
        self._strategy = None

    def set_payment_strategy(self, strategy):
        self._strategy = strategy

    def checkout(self, amount):
        if self._strategy:
            return self._strategy.pay(amount)
        return "Не выбран метод оплаты"

# Пример использования
if __name__ == "__main__":
    cart = ShoppingCart()
    cart.set_payment_strategy(CreditCardPayment())
    print("Тест 1:", cart.checkout(100))
    cart.set_payment_strategy(PayPalPayment())
    print("Тест 2:", cart.checkout(200))
