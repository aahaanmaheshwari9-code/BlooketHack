"""Captain customization system.

Handles character creation input validation and construction of a Captain model.
"""

from pirate_rpg.core.models import Captain, CaptainAppearance, Personality, WeaponType


class CaptainCustomizationSystem:
    """Builds a captain from user-selected cosmetic and gameplay choices."""

    def create_captain(
        self,
        name: str,
        gender: str,
        face: str,
        hair_style: str,
        hair_color: str,
        clothing: str,
        body_type: str,
        voice_style: str,
        personality: Personality,
        starting_weapon: WeaponType,
    ) -> Captain:
        if not name.strip():
            raise ValueError("Captain name cannot be empty.")

        appearance = CaptainAppearance(
            gender=gender,
            face=face,
            hair_style=hair_style,
            hair_color=hair_color,
            clothing=clothing,
            body_type=body_type,
            voice_style=voice_style,
        )
        return Captain(
            name=name.strip(),
            appearance=appearance,
            personality=personality,
            starting_weapon=starting_weapon,
        )
