import arcade
import random
import math
from Player import Player
from Asteroid import *
from Projectile import Lazer

START_SCREEN = 0
PLAYING = 1
GAME_OVER = 2
PAUSED = 3


# Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 1000
SCREEN_TITLE = "Asteroid"
SCALING = 1.0   



class AsteroidGame(arcade.Window):


    def __init__(self, width, height, title):
        

        super().__init__(width, height, title) #super allows a class to access methods from its parent class
                                                #the parent arcades intialization is what creates and configures the actual game window
       # Add it to the enemies list


        self.all_sprites = arcade.SpriteList()
        self.enemies_list = arcade.SpriteList()
        self.projectile_list = arcade.SpriteList()
        self.hit_enemies = []
        self.lives = 3;
        
        
       
        self.continue_rotate_left = False
        self.continue_rotate_right = False
        
        self.thrusting = False
        self.backwards_thrusting = False
        
        self.asteroid_count = 0;

    
    def setup(self):
            """Get the game ready to playaaaaaaa
            """
    
            # Set the background color
            arcade.set_background_color(arcade.color.SPACE_CADET)
    
            # Set up the player
            
            self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
            
            self.player.center_y = self.height/2
            self.player.center_x =  self.height/2
            self.all_sprites.append(self.player)

            self.paused = False

            arcade.schedule(self.add_enemy, .50)
            
          
    def add_enemy(self, delta_time):

        asteroid = Asteroid(self.width, self.height)

        self.enemies_list.append(asteroid)
        self.all_sprites.append(asteroid)

    def add_small_enemy(self, asteroid):

         small_asteroid = SmallAsteroid(asteroid, self.width, self.height)
         self.enemies_list.append(small_asteroid)
         self.all_sprites.append(small_asteroid)
        
    def respawn(self):
        
        
        self.player.reset()
        self.lives = self.lives - 1
        if self.lives <= 0 : 
            self.game_over(self)
    
    def game_over(self):
         arcade.close_window()
     
    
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
                 self.player.reset
                        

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
        if symbol == arcade.key.SPACE:
            lazer = Lazer(self.player, self.enemies_list, SCREEN_WIDTH, SCREEN_HEIGHT)
            self.projectile_list.append(lazer)
            self.all_sprites.append(lazer)


     
        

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
                self.player.rotate_left(delta_time)

            if self.continue_rotate_right:
                 self.player.rotate_right(delta_time)

            if self.thrusting:
                self.player.move_forward(delta_time)

            if self.backwards_thrusting:
                 self.player.move_backwards(delta_time)

            self.player.check_screen_collision(delta_time)            
            # Update everything
            


    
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
                self.respawn()
                

        #Handel Collision 
            
            for projectile in list(self.projectile_list):
                hit_enemies = projectile.collides_with_list(self.enemies_list)

                for enemy in hit_enemies:
                    projectile.remove_from_sprite_lists()
                    
                    if type(enemy) is Asteroid:

                        for i in range(3):
                            self.add_small_enemy(enemy)
                        

                    enemy.remove_from_sprite_lists()
            
            self.all_sprites.update(delta_time)


        

            
            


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

            arcade.draw_text(
                             f"LIVES: {self.lives}", 800, 900, arcade.color.WHITE, 24
                        )


            arcade.draw_text(
                 len(self.enemies_list), 1000,800, arcade.color.WHITE, 24
            )

            ##testing dirction
           

    




def main():

    game = AsteroidGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

    game.setup()

    arcade.run()

if __name__ == "__main__":
    main()