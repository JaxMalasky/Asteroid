import arcade
import random
from FloatingSprite import FloatingSprite

class Asteroid(FloatingSprite):
    
    
    def __init__(self, projectile_list, screen_width, screen_height):
              
    
        super().__init__(screen_width, screen_height)

        self.texture = arcade.load_texture("images/asteroid.png")  
        self.projectile_list = projectile_list
        
        self.center_x = random.choice([random.randint(screen_width, screen_width + 80), random.randint(-100, -20)])
        self.center_y = random.choice([random.randint(screen_height, screen_height + 80), random.randint(-100, -20)])


        # Set its speed to a random speed heading left
        self.velocity = (random.randint(-5, 5), random.randint(-5, 5))
    
    def update(self, delta_time):
    
            super().update(delta_time)
    
            hit_projectile = arcade.check_for_collision_with_list(self, self.projectile_list)
    
            for asteroid in hit_projectile:
                asteroid.remove_from_sprite_lists()
                self.remove_from_sprite_lists()

        
                
        
                


