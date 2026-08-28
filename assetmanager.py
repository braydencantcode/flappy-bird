import arcade
import constants

class Asset_manager():
    def __init__(self):
        self.sounds = {}
        self.textures = {}
        self.fonts = {}

    def load_all_assets(self):
        print("loading assets")
        self.textures[constants.BACKGROUND_TEX] = arcade.load_texture("sprites/background22.png")

        self.textures[constants.GIRLS_GIRLS_GIRLS_TEX] = arcade.load_texture("sprites/summrs girls girls girls.png")
        self.textures[constants.TWENTYSEVENTEEN_TEX] = arcade.load_texture("sprites/summrs 2017.png")
        self.textures[constants.TWOSEASONS_TEX] = arcade.load_texture("sprites/summrs 2 seasons.png")
        self.textures[constants.BOX_BOYS_TEX] = arcade.load_texture("sprites/summrs boxboys.png")

        self.textures[constants.COIN_TEX] = arcade.load_texture("sprites/backends.png")
        self.textures[constants.STREET_TEX] = arcade.load_texture("sprites/black-road-texture_1160-806.png")
        self.textures[constants.TOP_PIPE_TEX] = arcade.load_texture("sprites/top_pipe.png")
        self.textures[constants.BOTTOM_PIPE_TEX] = arcade.load_texture("sprites/bottom_pipe.png")
        self.textures[constants.DEATHBLOCK_TEX] = arcade.load_texture("sprites/pixelofdeath.png.png")
        self.textures[constants.GAME_LOGO_TEX] = arcade.load_texture("sprites/gamelogo.png")

        self.textures[constants.PAUSE_ICON_TEX] = arcade.load_texture("sprites/wm-pause.png")
        self.textures[constants.PAUSE_HOVER_ICON_TEX] = arcade.load_texture("sprites/wm-pause - hover.png")
        self.textures[constants.PAUSE_PRESS_ICON_TEX] = arcade.load_texture("sprites/wm-pause - press.png")
        self.textures[constants.SPEED_POWERUP_ICON_TEX] = arcade.load_texture("sprites/speedpowerup.png")

        self.sounds[constants.JUMP_SFX] = arcade.load_sound("sounds/jump-boing.mp3")
        self.sounds[constants.BACKGROUNDMUSIC_SFX] = arcade.load_sound("sounds/Grezzzo - Jet Set Radio (Official Audio).mp3")
        self.sounds[constants.COIN_SFX] = arcade.load_sound("sounds/lean.mp3")

        arcade.load_font("fonts/NiseJSRF.TTF")

    def load_all_gui_textures(self):
        print("loading all gui textures")
        self.textures[constants.MUSIC_TOGGLE_ICON_TEX] = arcade.load_texture("sprites/change_song.png")
        self.textures[constants.PLAY_ICON_TEX] = arcade.load_texture("sprites/playbutton.png")
        self.textures[constants.PAUSE_ICON_TEX] = arcade.load_texture("sprites/wm-pause.png")
        self.textures[constants.PAUSE_HOVER_ICON_TEX] = arcade.load_texture("sprites/wm-pause - hover.png")
        self.textures[constants.PAUSE_PRESS_ICON_TEX] = arcade.load_texture("sprites/wm-pause - press.png")
        self.textures[constants.RESET_ICON_TEX] = arcade.load_texture("sprites/reset.jpg")
        
        arcade.load_font("fonts/NiseJSRF.TTF")

    def get_texture(self, name):
        return self.textures.get(name)
    
    def get_sound(self, name):
        return self.sounds.get(name)
    
    def get_font(self, name):
        return self.fonts.get(name)