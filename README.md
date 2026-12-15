# Overview

{Important!  Do not say in this section that this is college assignment.  Talk about what you are trying to accomplish as a software engineer to further your learning.}


{Provide a description the game that you wrote. Describe how to play your game.}
This game is a twist/replication of the game asteroids using the Arcade game frame work for Python. It should be runnable in any python interpreter with the right dependencies and assets. I ran it in VS code in the video demo. The game is ran through the Main.py file which contains the AsteroidGame class and the main method for launching the game. 
The other .py files define Player, Asteroid, and projectile behavior. Of course the behavior is actually split between the AsteroidGame class and its respected class based on what I thought made the most sense at the time. 

The assets such as the asteroids, lazer, and player were created using MS paint. The Background color is provided by the built-in arcade.color. The background music is the song [Born of Star](https://www.youtube.com/watch?v=jwIWJIdpNFs&list=RDjwIWJIdpNFs&start_radio=1) By Izar. All other sounds were created by me.

Instructions 
There is not a complete game loop at the moment as when lives are zero the window closes. You move around with the arrow keys or WASD and SPACE is the fire button. Each asteroid destroyed is worth 10 points. You go until all lives are used up and the game closes. 


 

{Describe your purpose for writing this software.}

I wrote this as an exploration into the Arcade Framework and for expanding my knowlege of Python. With this project I wanted practice in creating a good foundation that can be scaled to more easily support additional features. It was difficult at first determining what went where but I think I did a decent job from a beginners stand point. 

{Provide a link to your YouTube demonstration.  It should be a 4-5 minute demo of the game being played and a walkthrough of the code.}

[Software Demo Video](http://youtube.link.goes.here)

# Development Environment

{Describe the tools that you used to develop the software}
-Microsoft Visual Studio - IDE
-Microsoft Paint - Creating the sprite images
-Audacity - creating the sound effects

{Describe the programming language that you used and any libraries.}
-Python (programming language)
  - Python Libraries
    - Arcade
    - Math
    - Random



# Useful Websites

{Make a list of websites that you found helpful in this project}
* [Web Site Name](http://url.link.goes.here)
* [Web Site Name](http://url.link.goes.here)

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
