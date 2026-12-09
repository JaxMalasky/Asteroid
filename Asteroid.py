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

    def setup(self):
            """Get the game ready to play
            """
    
            # Set the background color
            arcade.set_background_color(arcade.color.SPACE_CADET)
    
            # Set up the player
            self.player = arcade.Sprite("images/ship.png", SCALING)
            self.player.center_y = self.height/2
            self.player.center_x =  self.height/2
            self.all_sprites.append(self.player)

            self.paused = False

            # Spawn a new enemy every 0.25 seconds
           # arcade.schedule(self.add_enemy, 0.25)



    
    def add_enemy(self, delta_time: float):
            # """Adds a new enemy to the screen
    
            # Arguments:
            #     delta_time {float} -- How much time has passed since the last call
            # """
    
            # First, create the new enemy sprite
            #enemy = arcade.Sprite("images/missile.png", SCALING)
            # First, create the new enemy sprite
            enemy = FlyingSprite("images/missile.png", SCALING)
    
            # Set its position to a random height and off screen right
            enemy.left = random.randint(self.width, self.width + 80)
            enemy.top = random.randint(10, self.height - 10)   
    
            # Set its speed to a random speed heading left
            enemy.velocity = (random.randint(-20, -5), 0)
    
            # Add it to the enemies list
            self.enemies_list.append(enemy)
            self.all_sprites.append(enemy)
    
            if enemy.right < 0:
                enemy.remove_from_sprite_lists()


   #player input handeling 
    



    def move_forward(self):
        speed = 10

        angle = math.radians(self.player.angle + 90)

        self.player.velocity = (
            math.cos(angle) * speed,
            math.sin(angle) * speed
        )

    def move_backwards(self):

         speed = -8

         angle = math.radians(self.player.angle + 90)

         self.player.velocity = (
            math.cos(angle) * speed,
            math.sin(angle) * speed
         )

    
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
                self.move_backwards()

            if symbol in (arcade.key.A, arcade.key.LEFT):
                self.continue_rotate_left = True

            if symbol in (arcade.key.D, arcade.key.RIGHT):
                self.continue_rotate_right = True

    def on_key_release(self, symbol: int, modifiers: int):
        """Undo movement vectors when movement keys are released

        Arguments:
            symbol {int} -- Which key was pressed
            modifiers {int} -- Which modifiers were pressed
        """
        # if symbol in (
        #     arcade.key.W, arcade.key.S,
        #     arcade.key.UP, arcade.key.DOWN
        # ):
        #     self.player.velocity = (self.player.velocity[0], 0)

        if symbol in (
            arcade.key.A, arcade.key.D,
            arcade.key.LEFT, arcade.key.RIGHT
        ):
            self.thrusting = False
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
                 self.player.angle += self.rotate_speed * delta_time

            if self.thrusting:
                 self.move_forward()

    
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
            self.all_sprites.draw()

            ##testing dirction
            arcade.draw_line(
                self.player.center_x,
                self.player.center_y,
                self.player.center_x + self.player.velocity[0] * 5,
                self.player.center_y + self.player.velocity[1] * 5,
                arcade.color.RED,
                3
            )

    


class FlyingSprite(arcade.Sprite):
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