import arcade
import random

class FloatingSprite(arcade.Sprite):
    # """Base class for all flying sprites
    # Flying sprites include enemies and clouds
    # """
    def __init__(self, screen_width, screen_height):
        super().__init__()

        def update(self, delta_time: float):
            """Update the position of the sprite
            When it moves off screen to the left, remove it
            """

            # Move the sprite
            super().update(delta_time)

            # Remove if off the screen
            if (
                self.right < -100
                or self.left > screen_width + 80
                or self.top < -100
                or self.bottom > screen_height + 80
                ):
                    self.remove_from_sprite_lists()