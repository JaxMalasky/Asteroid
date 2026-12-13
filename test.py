import arcade
import random



# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Arcade Space Shooter"
SCALING = 0.2



class SpaceShooter(arcade.Window):
    # """Space Shooter side scroller game
    # Player starts on the left, enemies appear on the right
    # Player can move anywhere, but not off screen
    # Enemies fly to the left at variable speed
    # Collisions end the game
    # """
        

    def __init__(self, width, height, title):
        """Initialize the game
        """
        super().__init__(width, height, title)

        # Set up the empty sprite lists
        self.enemies_list = arcade.SpriteList()
        self.clouds_list = arcade.SpriteList()
        self.all_sprites = arcade.SpriteList()

        self.paused = False
        
    def on_close(self):
        print("THE GAME WINDOW IS CLOSING!")
        super().on_close()
  


    def setup(self):
        """Get the game ready to play
        """

        # Set the background color
        arcade.set_background_color(arcade.color.SKY_BLUE)

        # Set up the player
        self.player = arcade.Sprite("images/jet.png", SCALING)
        self.player.center_y = self.height / 2
        self.player.left = 10
        self.all_sprites.append(self.player)

        # Spawn a new enemy every 0.25 seconds
        arcade.schedule(self.add_enemy, 0.25)

        # Spawn a new cloud every second
        arcade.schedule(self.add_cloud, 1.0)


##-------------------end intialization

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

   
    def add_cloud(self, delta_time: float):
        """Adds a new cloud to the screen

        Arguments:
            delta_time {float} -- How much time has passed since the last call
        """

        # First, create the new cloud sprite
        cloud = FlyingSprite("images/cloud.png", SCALING)

        # Set its position to a random height and off screen right
        cloud.left = random.randint(self.width, self.width + 80 +)
        cloud.top = random.randint(10, self.height - 10)

        # Set its speed to a random speed heading left
        cloud.velocity = (random.randint(-5, -2), 0)

        # Add it to the enemies list
        self.clouds_list.append(cloud)
        self.all_sprites.append(cloud)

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
        if symbol in (arcade.key.I, arcade.key.UP):
            self.player.velocity = (self.player.velocity[0], 10)

        if symbol in (arcade.key.K, arcade.key.DOWN):
            self.player.velocity = (self.player.velocity[0], -10)

        if symbol in (arcade.key.J, arcade.key.LEFT):
            self.player.velocity = (-10, self.player.velocity[1])

        if symbol in (arcade.key.L, arcade.key.RIGHT):
            self.player.velocity = (10, self.player.velocity[1])

    def on_key_release(self, symbol: int, modifiers: int):
        """Undo movement vectors when movement keys are released

        Arguments:
            symbol {int} -- Which key was pressed
            modifiers {int} -- Which modifiers were pressed
        """
        if symbol in (
            arcade.key.I, arcade.key.K,
            arcade.key.UP, arcade.key.DOWN
        ):
            self.player.velocity = (self.player.velocity[0], 0)

        if symbol in (
            arcade.key.J, arcade.key.L,
            arcade.key.LEFT, arcade.key.RIGHT
        ):
            self.player.velocity = (0, self.player.velocity[1])


    def on_update(self, delta_time: float):
    # """Update the positions and statuses of all game objects
    # If paused, do nothing

    # Arguments:
    #     delta_time {float} -- Time since the last update
    # """

        def on_update(self, delta_time: float):
            print("Game is updating")

        

    # If paused, don't update anything
        if self.paused:
            return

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
    print("1. Starting game")

    game = SpaceShooter(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    print("2. Window created")

    game.setup()
    print("3. Setup completed")

    arcade.run()
    print("4. Game loop ended")


if __name__ == "__main__":
    main()
    
