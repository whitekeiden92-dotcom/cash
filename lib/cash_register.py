#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.discount = self._validate_discount(discount)
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def _validate_discount(self, discount):
        try:
            discount = int(discount)
        except (ValueError, TypeError):
            print("Not valid discount")
            return 0

        if 0 <= discount <= 100:
            return discount

        print("Not valid discount")
        return 0

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if self.discount <= 0:
            print("There is no discount to apply.")
            return

        self.total = self.total * (100 - self.discount) / 100
        if self.total.is_integer():
            self.total = int(self.total)

        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        item = last_transaction["item"]
        price = last_transaction["price"]
        quantity = last_transaction["quantity"]

        self.total -= price * quantity
        self.items = self.items[: -quantity] if quantity else self.items
        if self.total == 0:
            self.total = 0
