# Паттерн Цепочка обязанностей (Chain of Responsibility)
# Позволяет передавать запрос по цепочке обработчиков

class Handler:
    """Базовый класс обработчика"""
    def __init__(self):
        self._next_handler = None  # Следующий обработчик в цепочке
    
    def set_next(self, handler):
        """Установить следующий обработчик в цепочке"""
        self._next_handler = handler
        return handler  # Возвращаем handler для удобства цепочки
    
    def handle(self, request):
        """Обработать запрос или передать следующему"""
        if self._next_handler:
            return self._next_handler.handle(request)
        return None  # Если это последний в цепочке

class ManagerHandler(Handler):
    """Обработчик для менеджера (обрабатывает запросы до 1000)"""
    def handle(self, request):
        if request <= 1000:
            return f"Менеджер одобрил запрос на ${request}"
        else:
            # Передаем дальше по цепочке
            return super().handle(request)

class DirectorHandler(Handler):
    """Обработчик для директора (обрабатывает запросы до 5000)"""
    def handle(self, request):
        if request <= 5000:
            return f"Директор одобрил запрос на ${request}"
        else:
            return super().handle(request)

class CEOHandler(Handler):
    """Обработчик для CEO (обрабатывает любые запросы)"""
    def handle(self, request):
        return f"CEO одобрил запрос на ${request}"

# Пример использования
if __name__ == "__main__":
    # Создаем цепочку: менеджер -> директор -> CEO
    manager = ManagerHandler()
    director = DirectorHandler()
    ceo = CEOHandler()
    
    # Собираем цепочку
    manager.set_next(director).set_next(ceo)
    
    # Тестируем разные запросы
    print("Запрос $500:", manager.handle(500))
    print("Запрос $2500:", manager.handle(2500))
    print("Запрос $10000:", manager.handle(10000))
