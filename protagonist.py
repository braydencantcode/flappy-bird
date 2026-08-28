import arcade
import pymunk
import constants

class Player(arcade.Sprite):
    def __init__(self, player_texture):
        super().__init__(player_texture, scale=2)
        self.center_x = 450
        self.center_y = 500
    
    def jump(self):
        self.change_y = constants.PLAYER_JUMP_POWER

    def walk_left(self):
        self.change_x = -constants.PLAYER_MOVEMENT_SPEED

    def walk_right(self, factor):
        self.change_x = constants.PLAYER_MOVEMENT_SPEED * factor

    def stop(self):
        self.change_x = 0