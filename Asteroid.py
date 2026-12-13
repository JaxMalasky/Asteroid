import arcade
import random
import math


# Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 1000
SCREEN_TITLE = "Asteroid"
SCALING = 1.0   



class Asteroid(arcade.Window):


    def __init__(self, width, height, title):

        super().__init__(width, height, title) #super allows a class to access methods from its parent class
                                                #the parent arcades intialization is what creates and configures the actual game window
        
        self.enemies_list = arcade.SpriteList()
        self.all_sprites = arcade.SpriteList()
       
       
        self.continue_rotate_left = False
        self.continue_rotate_right = False
        self.rotate_speed = 180
        self.thrusting = False
        self.backwards_thrusting = False
        self.acceleration = 5; 
        self.velocity_limit = 5;

    def setup(self):
            """Get the game ready to playaaaaaaa
            """
    
            # Set the background color
            arcade.set_background_color(arcade.color.SPACE_CADET)
    
            # Set up the player
            self.player = arcade.Sprite("images/ship.png", SCALING)
            self.player.center_y = self.height/2
            self.player.center_x =  self.height/2
            self.all_sprites.append(self.player)

            self.paused = False

            #arcade.schedule(self.add_enemy, 1)
            
           



    
    def add_enemy(self, delta_time: float):
            # """Adds a new enemy to the screen
    
            # Arguments:
            #     delta_time {float} -- How much time has passed since the last call
            # """
    
            # First, create the new enemy sprite
            #enemy = arcade.Sprite("images/missile.png", SCALING)
            # First, create the new enemy sprite
            enemy = FloatingSprite("images/asteroid.png", SCALING)
    
            # Set its position to a random height and off screen right
            enemy.left = random.randint(self.width, self.width + 80)
            enemy.top = random.randint(10, self.height - 10)   
    
            # Set its speed to a random speed heading left
            enemy.velocity = (random.randint(-5, -1), random.randint(-5, -1))
    
            # Add it to the enemies list
            self.enemies_list.append(enemy)
            self.all_sprites.append(enemy)
    
            if enemy.right < 0:
                enemy.remove_from_sprite_lists()


   #player input handeling 
    



    def move_forward(self, delta_time):
        acceleration = self.acceleration  
         #  speed = -8
 
        angle = math.radians(90 - self.player.angle)

        #  self.player.velocity = (
        #     math.cos(angle) * speed,
        #     math.sin(angle) * speed
        #  )

        self.player.change_x += math.cos(angle) * acceleration * delta_time
        self.player.change_y += math.sin(angle) * acceleration * delta_time



    def move_backwards(self, delta_time):
        acceleration = self.acceleration  * -1
        #  speed = -8

        angle = math.radians(90 - self.player.angle)

        #  self.player.velocity = (
        #     math.cos(angle) * speed,
        #     math.sin(angle) * speed
        #  )

        self.player.change_x += math.cos(angle) * acceleration * delta_time
        self.player.change_y += math.sin(angle) * acceleration * delta_time
        
   



    def reset(self):
        self.player.center_x = SCREEN_WIDTH / 2
        self.player.center_y = SCREEN_HEIGHT / 2

        self.player.change_x = 0
        self.player.change_y = 0

        self.player.angle = 0
        self.continue_rotate_left = False
        self.continue_rotate_right = False
        self.rotate_speed = 180
        self.thrusting = False
        self.enemies_list.clear()
        
    
    def on_key_press(self, symbol, modifiers):

            
            """Handle user keyboard input
            Q: Quit the game
            P: Pause/Unpause the game
            I/J/K/L: Move Up, Left, Down, Right
            Arrows: Move Up, Left, Down, Right

            Arguments:
                symbol {int} -- Which key was pressed
                modifiers {int} -- Which modifiers were pressed
            """
            if symbol in (arcade.key.W, arcade.key.UP):
                
                self.thrusting = True

            if symbol in (arcade.key.S, arcade.key.DOWN):
                
                self.backwards_thrusting = True

            if symbol in (arcade.key.A, arcade.key.LEFT):
                self.continue_rotate_left = True

            if symbol in (arcade.key.D, arcade.key.RIGHT):
                self.continue_rotate_right = True
            if symbol == arcade.key.R:
                        self.reset()

    def on_key_release(self, symbol: int, modifiers: int):
        # """Undo movement vectors when movement keys are released

        # Arguments:
        #     symbol {int} -- Which key was pressed
        #     modifiers {int} -- Which modifiers were pressed
        # """
        if symbol in (
            arcade.key.W, arcade.key.S,
            arcade.key.UP, arcade.key.DOWN
        ):
            
            self.backwards_thrusting = False
            self.thrusting = False

        if symbol in (
            arcade.key.A, arcade.key.D,
            arcade.key.LEFT, arcade.key.RIGHT
        ):
            
            print(self.thrusting)
            self.continue_rotate_right = False
            self.continue_rotate_left = False

    def on_update(self, delta_time: float):
        # """Update the positions and statuses of all game objects
        # If paused, do nothing
    
        # Arguments:
        #     delta_time {float} -- Time since the last update
        # ""

            def on_update(self, delta_time: float):
                print("Game is updating")
    
            
    
        # If paused, don't update anything
            if self.paused:
                return


            if self.continue_rotate_left:
                self.player.angle += -self.rotate_speed * delta_time

            if self.continue_rotate_right:
                 self.player.angle += +self.rotate_speed * delta_time

            if self.thrusting:
                self.move_forward(delta_time)

            if self.backwards_thrusting:
                 self.move_backwards(delta_time)
    
            # Update everything
            self.all_sprites.update(delta_time)







    
            # Keep the player on screen
            if self.player.top > self.height:
                self.player.top = self.height
            if self.player.right > self.width:
                self.player.right = self.width
            if self.player.bottom < 0:
                self.player.bottom = 0
            if self.player.left < 0:
                self.player.left = 0    
        # Did you hit anything? If so, end the game
            if self.player.collides_with_list(self.enemies_list):
                arcade.close_window()



    def on_draw(self):
            # """Draw all game objects
            # """
            self.clear()
            arcade.draw_line(
                        self.player.center_x,
                        self.player.center_y,
                        self.player.center_x + self.player.velocity[0] * 5,
                        self.player.center_y + self.player.velocity[1] * 5,
                        arcade.color.RED,
                        3
                    )
            self.all_sprites.draw()
            arcade.draw_text(
                 f"Acceleartion: {round(self.player.change_y , 5)}", 50,900, arcade.color.WHITE, 24
                 
            )     
            
            arcade.draw_text(
                 round(self.player.change_y, 5), 400, 900, arcade.color.WHITE, 24
            )
            ##testing dirction
           

    


class FloatingSprite(arcade.Sprite):
    # """Base class for all flying sprites
    # Flying sprites include enemies and clouds
    # """

        def update(self, delta_time: float):
            """Update the position of the sprite
            When it moves off screen to the left, remove it
            """

            # Move the sprite
            super().update(delta_time)

            # Remove if off the screen
            if self.right < 0:
                self.remove_from_sprite_lists()


def main():

    game = Asteroid(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

    game.setup()

    arcade.run()

if __name__ == "__main__":
    main()