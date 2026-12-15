import arcade
import math

class Projectile(arcade.Sprite):
   # Asteroid_list is not actually needed sense collsion is no longer being handeled by it. 
    def __init__(self, player, speed, asteroid_list, screen_width, screen_height):
        super().__init__()

        self.asteroid_list = asteroid_list

        self.center_y = player.center_y 
        self.center_x = player.center_x  

        angle = math.radians(90 - player.angle)
        self.angle = player.angle

        velocity_x = math.cos(angle) * speed 
        velocity_y = math.sin(angle) * speed 

        self.velocity = (velocity_x, velocity_y)

        if (
        self.right < -100
        or self.left > screen_width + 80
        or self.top < -100
        or self.bottom > screen_height + 80
        ):
         self.remove_from_sprite_lists()




class Lazer(Projectile):

    def __init__(self, player, asteroid_list, screen_width, screen_height):
        
        super().__init__(player, 10, asteroid_list, screen_width, screen_height)  


        self.texture = arcade.load_texture("images/lazer.png")  


    # UNUSED OBJECT COLLISSION, MAYBE USEFULL FOR OTHERTHINGS BUT IS BEST HANDELD IN ASTEROIDGAME CLASS
    # def update(self, delta_time):

    #     super().update(delta_time)

    #     hit_asteroids = arcade.check_for_collision_with_list(self, self.asteroid_list)

    #     for asteroid in hit_asteroids:
    #         asteroid.remove_from_sprite_lists()
    #         self.remove_from_sprite_lists()