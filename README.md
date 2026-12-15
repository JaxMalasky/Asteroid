# Overview

This game is a twist/replication of the game asteroids using the Arcade game frame work for Python. It should be runnable in any python interpreter with the right dependencies and assets. I ran it in VS code in the video demo. I had to use Python 3.13.17, im not sure if the Arcade framework supports later versions but it seemed to only be working with this one for me. The game is ran through the Main.py file which contains the AsteroidGame class and the main method for launching the game. 
The other .py files define Player, Asteroid, and projectile behavior. Of course the behavior is actually split between the AsteroidGame class and its respected class based on what I thought made the most sense at the time. 

As part of my learning process I followed a tutorial listed in the usefull websites bellow. That served as an introduction to using the overriden arcade methods and establishing player and enemy objects. That tutorial was for a side scrolling plane shooter, My code is heavly different from the turtorials but it did build off some of the most basic concepts. I developed  different physics for movement and defined seperate enemy and player classes as well as included music and soundeffects. 

The assets such as the asteroids, lazer, and player were created using MS paint. The Background color is provided by the built-in arcade.color. The background music is the song [Born of Star](https://www.youtube.com/watch?v=jwIWJIdpNFs&list=RDjwIWJIdpNFs&start_radio=1) By Izar. All other sounds were created by me.

Instructions:
There is not a complete game loop at the moment as when lives are zero the window closes. You move around with the arrow keys or WASD and SPACE is the fire button. Each asteroid destroyed is worth 10 points. You go until all lives are used up and the game closes. 

Purpose:
I wrote this as an exploration into the Arcade Framework and for expanding my knowlege of Python. With this project I wanted practice in creating a good foundation that can be scaled to more easily support additional features. It was difficult at first determining what went where but I think I did a decent job from a beginners stand point. 


[Software Demo Video](https://www.youtube.com/watch?v=oAjVvzqvDqs)

# Development Environment

Tools used to develop the software
-Microsoft Visual Studio - IDE
-Microsoft Paint - Creating the sprite images
-Audacity - creating the sound effects

Language and Libraries used
-Python 3.13.17(programming language)
  - Python Libraries
    - Arcade (Frame Work)
    - Math (standard library)
    - Random (standard library)



# Useful Websites

{Make a list of websites that you found helpful in this project}
* [Arcade Frame Work Tutorial](https://realpython.com/arcade-python-game-framework/)
* [Python 3.13](https://docs.python.org/3.13/)
* [GitHub](https://github.com/)
* [Arcade install tutorial](https://api.arcade.academy/en/stable/get_started/install.html)

# Future Work

{Make a list of things that you need to fix, improve, and add in the future.}
* Full screen mode/ multiple screen size support
* Add Start Screen and Restart functionality 
* Astroid hit boxes 
* Fix rotational bug when switching between left and right very fast
* Fix Asteroid spawn rate(make it more effecient)
* Add more projectiles 
* add different astroids
* Have projectile spawn at tip of ship instead of middle 
