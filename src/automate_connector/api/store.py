"""In-memory item store.

Process-local and not persistent; intended for the sample server only.
"""

from automate_connector.api.schemas import Item, ItemCreate

_SAMPLE_ITEMS: tuple[ItemCreate, ...] = (
    ItemCreate(name="Sample widget", description="A basic sample item", price=9.99),
    ItemCreate(name="Sample gadget", description="Another sample item", price=24.5),
)


class ItemStore:
    """Stores items in a list with incremental integer IDs."""

    def __init__(self, seed: tuple[ItemCreate, ...] = _SAMPLE_ITEMS) -> None:
        self._items: list[Item] = []
        self._next_id: int = 1
        for payload in seed:
            self.create(payload)

    def list_items(self) -> list[Item]:
        return list(self._items)

    def get(self, item_id: int) -> Item | None:
        for item in self._items:
            if item.id == item_id:
                return item
        return None

    def create(self, payload: ItemCreate) -> Item:
        item = Item(id=self._next_id, **payload.model_dump())
        self._next_id += 1
        self._items.append(item)
        return item
