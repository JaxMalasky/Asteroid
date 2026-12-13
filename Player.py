import arcade
import math



class Player(arcade.Sprite):

    def __init__(self):
        
        super().__init__("images/ship.png", 1.0)

        self.acceleration = 5; 
        self.rotate_speed = 180
        
        





     #player input handeling 
    def move_forward(self, delta_time):
            acceleration = self.acceleration  
            #  speed = -8
    
            angle = math.radians(90 - self.angle)
            self.enemies_list = arcade.SpriteList()
            #  self.player.velocity = (
            #     math.cos(angle) * speed,
            #     math.sin(angle) * speed
            #  )

            self.change_x += math.cos(angle) * acceleration * delta_time
            self.change_y += math.sin(angle) * acceleration * delta_time



    def move_backwards(self, delta_time):
            acceleration = self.acceleration  * -1
            #  speed = -8
    
            angle = math.radians(90 - self.angle)
    
            #  self.player.velocity = (
            #     math.cos(angle) * speed,
            #     math.sin(angle) * speed
            #  )
    
            self.change_x += math.cos(angle) * acceleration * delta_time
            self.change_y += math.sin(angle) * acceleration * delta_time

    def rotate_left(self, delta_time):
        self.angle += -self.rotate_speed * delta_time
    def rotate_right(self, delta_time):
        self.angle += +self.rotate_speed * delta_time



    def reset(self):
            self.center_x = 600
            self.center_y = 500
    
            self.change_x = 0
            self.change_y = 0
    
            self.angle = 0
            self.continue_rotate_left = False
            self.continue_rotate_right = False
            self.rotate_speed = 180
            self.thrusting = False
            


 