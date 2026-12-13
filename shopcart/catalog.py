from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int  # paise
    category: str
    taxable: bool = True


class Catalog:
    def __init__(self, products=None):
        self._by_sku = {p.sku: p for p in (products or [])}

    def get(self, sku: str):
        return self._by_sku.get(sku)

    def add(self, p: Product) -> None:
        self._by_sku[p.sku] = p

    def by_category(self, category: str) -> list:
        """Products in a category, cheapest first."""
        return sorted((p for p in self._by_sku.values() if p.category == category), key=lambda p: (p.price, p.sku))

    def search(self, text: str) -> list:
        t = text.lower()
        return [p for p in self._by_sku.values() if t in p.name.lower()]
