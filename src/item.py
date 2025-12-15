# src/item.py

class Item:
    """
    A simple class to represent an item with a name, weight, and value.
    This helps in keeping the code organized and readable.
    """
    def __init__(self, name: str, weight: int, value: int):
        """
        Initializes an Item object.

        Args:
            name (str): The name or identifier of the item.
            weight (int): The weight of the item.
            value (int): The value of the item.
        """
        self.name = name
        self.weight = weight
        self.value = value

    def __repr__(self):
        """
        Provides a developer-friendly string representation of the item,
        which is useful for debugging.
        """
        return f"Item(name='{self.name}', weight={self.weight}, value={self.value})"