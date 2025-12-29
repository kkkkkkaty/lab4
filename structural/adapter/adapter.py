# Паттерн Адаптер (Adapter)

class EuropeanSocket:
    def european_plug(self):
        return "Connected to European socket (220V)"

class USPlugInterface:
    def us_plug(self):
        pass

class EuropeanToUSAdapter(USPlugInterface):
    def __init__(self, european_socket):
        self._european_socket = european_socket

    def us_plug(self):
        result = self._european_socket.european_plug()
        return f"Adapter: {result} -> converted for US plug (110V)"

class AmericanLaptop:
    def __init__(self, plug):
        self._plug = plug

    def charge(self):
        return f"Laptop charging: {self._plug.us_plug()}"

if __name__ == "__main__":
    european_socket = EuropeanSocket()
    adapter = EuropeanToUSAdapter(european_socket)
    laptop = AmericanLaptop(adapter)
    print("American laptop in Europe:")
    print(laptop.charge())
