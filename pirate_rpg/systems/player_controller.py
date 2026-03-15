"""Player controller abstraction for movement/state transitions.

In an engine integration, these methods would be called by input handlers and
would forward movement vectors to the physics/character body system.
"""

from dataclasses import dataclass


@dataclass
class Transform:
    x: float = 0
    y: float = 0
    z: float = 0


class PlayerController:
    def __init__(self) -> None:
        self.position = Transform()
        self.is_sprinting = False

    def move(self, dx: float, dz: float, sprint: bool = False) -> Transform:
        speed = 2.5 if sprint else 1.4
        self.position.x += dx * speed
        self.position.z += dz * speed
        self.is_sprinting = sprint
        return self.position

    def jump(self) -> str:
        self.position.y += 1.2
        return "Captain jumped."

    def dash(self, dx: float, dz: float) -> Transform:
        self.position.x += dx * 3.6
        self.position.z += dz * 3.6
        return self.position
