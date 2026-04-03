from pycat.core import Window, Sprite, KeyCode, Scheduler
import random

window = Window(background_image = "img/forest.png", width = 2560, height = 1000)

class Player(Sprite):

    def on_create(self):
        self.image = "img/Log.png"
        self.y = 80
        self.scale = 1

    def on_update(self, dt):
        self.set_random_color()
        if window.is_key_pressed(KeyCode.LEFT):
            self.x -= random.randint(5, 75)
            self.scale_x = -1
        
        if window.is_key_pressed(KeyCode.RIGHT):
            self.x += random.randint(5, 75)
            self.scale_x = 1

class Gem(Sprite):
    def on_create(self):
        self.image = "img/car pro.png"
        self.rotation = 90
        self.goto_random_position()
        self.y = 1280

    def on_update(self, dt):
        self.set_random_color()
        self.x -= random.randint(-75, 75)
        self.y -= random.randint(-10, 25)
        if self.y <= 40:
            self.delete()
        
        if self.is_touching_sprite(player):
            self.delete()

def create_Gem():
    window.create_sprite(Gem)


Scheduler.update(create_Gem, 0.05)
    

player = window.create_sprite(Player)
window.run()