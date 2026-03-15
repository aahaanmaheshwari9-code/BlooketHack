"""Inventory and loot management."""

from pirate_rpg.core.models import PlayerState


class InventorySystem:
    def add_item(self, state: PlayerState, item: str, qty: int = 1) -> None:
        state.inventory[item] = state.inventory.get(item, 0) + qty

    def remove_item(self, state: PlayerState, item: str, qty: int = 1) -> bool:
        if state.inventory.get(item, 0) < qty:
            return False
        state.inventory[item] -= qty
        if state.inventory[item] <= 0:
            del state.inventory[item]
        return True
