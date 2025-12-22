# src/item.py

class Item:
    def __init__(self, name: str, weight: int, value: int):
    
        self.name = name
        self.weight = weight
        self.value = value

    def __repr__(self):
        
        return f"Item(name='{self.name}', weight={self.weight}, value={self.value})"