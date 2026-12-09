
import arcade

window = arcade.Window(800, 600, "Arcade Test")

arcade.set_background_color(arcade.color.BLUE)

def on_draw():
    window.clear()
    arcade.draw_text("Window works!", 300, 300, arcade.color.WHITE, 24)

window.push_handlers(on_draw=on_draw)

arcade.run()
