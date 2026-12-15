import arcade
import random
import math
from Player import Player
from Asteroid import *
from Projectile import Lazer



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

        #----------instance variables----------#
        #collections 
        self.all_sprites = arcade.SpriteList()
        self.enemies_list = arcade.SpriteList()
        self.projectile_list = arcade.SpriteList()
        self.hit_enemies = []

        #tool
        self.display_tools = False
        self.asteroid_count = 0;
        
        #player control
        self.continue_rotate_left = False
        self.continue_rotate_right = False
        self.thrusting = False
        self.backwards_thrusting = False
        #game
        self.lives = 3;
        self.score  = 0;
        
        


        #---------------------GAME SOUNDS------------#
        #background sounds
        self.background_music = arcade.load_sound("sounds/Born of a Star.mp3")

        #player sounds
        self.laser_sound = arcade.load_sound("sounds/blastnoise.mp3")
        self.blow_up = arcade.load_sound("sounds/blowup.mp3")

        #asteroid sounds
        self.asteroid_sounds = [
             arcade.load_sound("sounds/asteroid_destroyed1.mp3"),
             arcade.load_sound("sounds/asteroid_destroyed2.mp3"), 
             arcade.load_sound("sounds/asteroid_destroyed3.mp3")
        ]

        #background music
        self.music_player = arcade.play_sound(
                    self.background_music,
                    volume=0.2,
                    loop=True
                    )
        #---------------------END GAME SOUNDS----------#

    
    def setup(self): # sets the stage, called once
           
            # Set the background color
            arcade.set_background_color(arcade.color.SPACE_CADET)
    
            # Set up the player
            self.player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
            self.all_sprites.append(self.player)

            #add enemy to the scene
            arcade.schedule(self.add_enemy, .50) # runs at a time interval (every .50 seconds enemy spawns)


            
#-----------Custom Functions----------------------------------#
    def add_enemy(self, delta_time): # creates an asteroid and adds it to the sprite lists
        asteroid = Asteroid(self.width, self.height)
        self.enemies_list.append(asteroid)
        self.all_sprites.append(asteroid)

    def add_small_enemy(self, asteroid): #creates a small asteroid and adds it to the sprite lists
         small_asteroid = SmallAsteroid(asteroid, self.width, self.height)
         self.enemies_list.append(small_asteroid)
         self.all_sprites.append(small_asteroid)
        
    def respawn(self): #handels lives and calls game over on using all three
        arcade.play_sound(self.blow_up, volume=1)
        self.player.reset()
        self.lives = self.lives - 1
        if self.lives <= 0 : 
            self.game_over()
    def game_over(self):  #closes game
         arcade.close_window()


    def draw_tools(self): #called in update to dispaly tools 
            arcade.draw_text(
                f"Velocity: {round(self.player.change_y , 5)}", 50,100, arcade.color.WHITE, 24
            )     
            arcade.draw_text(
                round(self.player.change_y, 5), 400, 100, arcade.color.WHITE, 24
            )
            arcade.draw_text(
                len(self.enemies_list), 1000,800, arcade.color.WHITE, 24
            )
            arcade.draw_line(
                self.player.center_x,
                self.player.center_y,
                self.player.center_x + self.player.velocity[0] * 5,
                self.player.center_y + self.player.velocity[1] * 5,
                arcade.color.RED,
                3
            )
     
#----------- END Custom Functions----------------------------------#



#---------------Input Handeling-----------------------------------------# 
    
    def on_key_press(self, symbol, modifiers):

         

            if symbol in (arcade.key.W, arcade.key.UP):
                
                self.thrusting = True

            if symbol in (arcade.key.S, arcade.key.DOWN):
                
                self.backwards_thrusting = True

            if symbol in (arcade.key.A, arcade.key.LEFT):
                self.continue_rotate_left = True

            if symbol in (arcade.key.D, arcade.key.RIGHT):
                self.continue_rotate_right = True
            if symbol == arcade.key.R:
                if not self.display_tools:
                 self.display_tools = True
                else: self.display_tools = False
            if symbol == arcade.key.SPACE:
                        lazer = Lazer(self.player, self.enemies_list, SCREEN_WIDTH, SCREEN_HEIGHT)
                        self.projectile_list.append(lazer)
                        self.all_sprites.append(lazer)
                        arcade.play_sound(self.laser_sound, volume=2)
                        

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
        
   #---------------END Input Handeling-----------------------------------------# 
     




    def on_update(self, delta_time: float):
          
            
    
        #update player movement
            if self.continue_rotate_left:
                self.player.rotate_left(delta_time)

            if self.continue_rotate_right:
                 self.player.rotate_right(delta_time)

            if self.thrusting:
                self.player.move_forward(delta_time)

            if self.backwards_thrusting:
                 self.player.move_backwards(delta_time)

            self.player.check_screen_collision(delta_time)            
            
            

            #Keep the player on screen
            if self.player.top > self.height:
                self.player.top = self.height
            if self.player.right > self.width:
                self.player.right = self.width
            if self.player.bottom < 0:
                self.player.bottom = 0
            if self.player.left < 0:
                self.player.left = 0    


        #player collision with asteroid
            if self.player.collides_with_list(self.enemies_list):
                self.respawn()
                
        #Handel projectile asteroid Collision 
            for projectile in list(self.projectile_list):
                hit_enemies = projectile.collides_with_list(self.enemies_list)

                for enemy in hit_enemies:
                    projectile.remove_from_sprite_lists()
                    
                    if type(enemy) is Asteroid:

                        for i in range(3):
                            self.add_small_enemy(enemy)
                        

                    sound = random.choice(self.asteroid_sounds)
                    arcade.play_sound(sound, volume=.3)
                    enemy.remove_from_sprite_lists()
                    self.score += 10
            
            self.all_sprites.update(delta_time)


        
            
    def on_draw(self): # like update but for rendering 
            self.clear() #clear previous render

            self.all_sprites.draw() #draw new render based off new values
            
            if(self.display_tools): #if tool dispaly is on draw tools 
                 self.draw_tools()

            arcade.draw_text(
                             f"LIVES: {self.lives} SCORE:  {self.score}", 50, 900, arcade.color.WHITE, 24
                        )
           
        
        
           

    




def main():

    game = AsteroidGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

    game.setup()

    arcade.run()

if __name__ == "__main__":
    main()