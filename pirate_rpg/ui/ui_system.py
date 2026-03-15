"""UI presenter layer.

In production this can be replaced by actual UI widgets; here it composes
readable strings for status and debug output.
"""

from pirate_rpg.core.models import PlayerState


class UISystem:
    def captain_hud(self, state: PlayerState) -> str:
        return (
            f"Captain: {state.captain.name} | Lv {state.captain.level} | "
            f"HP {state.captain.health:.0f} | Bounty {state.bounty} | "
            f"Crew {len(state.crew)}"
        )
