# Design Patterns Lab Work 4

from behavioral.strategy.strategy import ShoppingCart, CreditCardPayment, PayPalPayment
from behavioral.chain_of_responsibility.chain import ManagerHandler, DirectorHandler, CEOHandler
from behavioral.iterator.iterator import BookCollection
from structural.proxy.proxy import DatabaseProxy
from structural.bridge.bridge import TV, Radio, RemoteControl, AdvancedRemoteControl
from structural.adapter.adapter import EuropeanSocket, EuropeanToUSAdapter, AmericanLaptop

def main():
    print("DESIGN PATTERNS LAB WORK 4")
    print()

    print("PART 1: BEHAVIORAL PATTERNS")
    print()

    # 1. STRATEGY
    print("1. STRATEGY PATTERN")
    cart = ShoppingCart()
    cart.set_payment_strategy(CreditCardPayment())
    print(f"  Cart 1: {cart.checkout(100)}")
    cart.set_payment_strategy(PayPalPayment())
    print(f"  Cart 2: {cart.checkout(200)}")
    print()

    # 2. CHAIN OF RESPONSIBILITY
    print("2. CHAIN OF RESPONSIBILITY PATTERN")
    manager = ManagerHandler()
    director = DirectorHandler()
    ceo = CEOHandler()
    manager.set_next(director).set_next(ceo)

    requests = [500, 2500, 10000]
    for amount in requests:
        result = manager.handle(amount)
        print(f"  Request ${amount}: {result}")
    print()

    # 3. ITERATOR
    print("3. ITERATOR PATTERN")
    library = BookCollection()
    books = ["Book 1: War and Peace", "Book 2: Crime and Punishment", "Book 3: Master and Margarita"]
    for book in books:
        library.add_book(book)

    print("  Books in library:")
    for i, book in enumerate(library, 1):
        print(f"    {i}. {book}")
    print()

    print("PART 2: STRUCTURAL PATTERNS")
    print()

    # 4. PROXY
    print("4. PROXY PATTERN")
    db_proxy = DatabaseProxy()
    print("  First call (creating real object):")
    print(f"    {db_proxy.connect()}")
    print("  Subsequent call (using existing):")
    print(f"    {db_proxy.execute_query('SELECT * FROM users')}")
    print()

    # 5. BRIDGE
    print("5. BRIDGE PATTERN")
    tv = TV()
    radio = Radio()
    tv_remote = RemoteControl(tv)
    radio_remote = AdvancedRemoteControl(radio)

    print("  TV:")
    print(f"    {tv_remote.toggle_power()}")
    print(f"    {tv_remote.volume_up()}")

    print("  Radio:")
    print(f"    {radio_remote.toggle_power()}")
    print(f"    {radio_remote.mute()}")
    print()

    # 6. ADAPTER
    print("6. ADAPTER PATTERN")
    european_socket = EuropeanSocket()
    adapter = EuropeanToUSAdapter(european_socket)
    laptop = AmericanLaptop(adapter)

    print("  Situation: American laptop in Europe")
    print(f"    {laptop.charge()}")
    print()

    print("RESULT: ALL 6 PATTERNS IMPLEMENTED")
    print()

    summary = [
        "1. STRATEGY - algorithm selection at runtime",
        "2. CHAIN OF RESPONSIBILITY - request passing through chain",
        "3. ITERATOR - sequential collection traversal",
        "4. PROXY - access control to object",
        "5. BRIDGE - separation of abstraction and implementation",
        "6. ADAPTER - compatibility of incompatible interfaces"
    ]

    print("Implemented patterns:")
    for item in summary:
        print(f"  {item}")
    print()

    print("LAB WORK COMPLETED!")

if __name__ == "__main__":
    main()
