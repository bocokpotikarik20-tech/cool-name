class Item:
    def __init__(self, name: str, weight: float):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} ({self.weight} kg)"


class Weapon(Item):
    def __init__(self, name: str, weight: float, damage_bonus: int):
        super().__init__(name, weight)
        self.damage_bonus = damage_bonus


class Potion(Item):
    def __init__(self, name: str, weight: float, heal_amount: int):
        super().__init__(name, weight)
        self.heal_amount = heal_amount


class Inventory:
    def __init__(self, max_weight: float =20.0):
        self.max_weight = max_weight
        self.items = list[Item] = []

    def current_item(self) -> float:
        return sum(item.weight for item in self.items)

    def add_item(self, item: Item) -> bool:
        if self.current_weight() + item.weight <= self.max_weight:
            self.items.append(item)
            print(f"[Inventory] Added: {item}")
            return True
        print(f"[Inventory] Overweight.|. Couldn`t pick up {item.name}")
        return False
