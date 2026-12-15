import arcade
import math



class Player(arcade.Sprite):

    def __init__(self, screen_width, screen_height):
        
        super().__init__("images/ship.png", 1.0)

        self.acceleration = 5; 
        self.rotate_speed = 180
        self.screen_width = screen_width 
        self.screen_height = screen_height

        self.collision_timer = 0
        self.collision_delay = 0.5

        self.center_x = 600
        self.center_y = 500


     #player input handeling 
    def move_forward(self, delta_time):
            acceleration = self.acceleration  
            #  speed = -8
    
            angle = math.radians(90 - self.angle)
            #self.enemies_list = arcade.SpriteList()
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
   
    def check_screen_collision(self, delta_time):

        if self.collision_timer > 0:
            self.collision_timer -= delta_time
            return

        if self.left <= 0:
            self.left = 0
            self.change_x = 0
            self.collision_timer = self.collision_delay

        if self.right >= self.screen_width:
            self.right = self.screen_width
            self.change_x = 0
            self.collision_timer = self.collision_delay

        if self.bottom <= 0:
            self.bottom = 0
            self.change_y = 0
            self.collision_timer = self.collision_delay

        if self.top >= self.screen_height:
            self.top = self.screen_height
            self.change_y = 0
            self.collision_timer = self.collision_delay

    
         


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


    

                

    
   



            


 