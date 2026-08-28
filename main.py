import arcade
import pyglet
import random
import constants
import hangman
from protagonist import Player
from assetmanager import Asset_manager
import arcade.gui
from arcade.gui import (
    UIManager,
    UIAnchorLayout,
    UITextureButton,
    UIView  # i dont know why these are greyed out
)

print("is this divine intellect") # yes. 

def add_to_runs():
    with open("savedata/runs.txt") as f:
        runs = int(f.read())
    runs += 1
    string_runs = str(runs)
    with open("savedata/runs.txt", "w") as f:
        f.write(string_runs)

class GameView(arcade.View): # basically the whole game goes in this class
    def __init__(self) -> None:
        super().__init__()
        print("loading all assets")
        def speed_powerup_activate():
            print("speed powerup button clicked")

        self.assets = Asset_manager()
        self.assets.load_all_assets() # pretty self explanatory
        # this makes the button which switches to the pause view 
        self.ui = arcade.gui.UIManager()
        switch_menu_button = arcade.gui.UITextureButton(texture=self.assets.get_texture(constants.PAUSE_ICON_TEX),
                                                        scale=0.1,
                                                        texture_hovered=self.assets.get_texture(constants.PAUSE_HOVER_ICON_TEX),
                                                        texture_pressed=self.assets.get_texture(constants.PAUSE_PRESS_ICON_TEX)
                                                        )
        @switch_menu_button.event("on_click")
        def on_click_switch_menu(event):
            pause_menu_view = PauseView(self)
            self.window.show_view(pause_menu_view)
            print("pause button pressed")
        
        self.anchor = self.ui.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            anchor_x="right",
            anchor_y="top",
            align_x=-10,
            align_y=-10,
            child=switch_menu_button
        )

        speed_powerup_button = arcade.gui.UITextureButton(texture=self.assets.get_texture(constants.SPEED_POWERUP_ICON_TEX),
                                                        scale=0.1,
        )
        @speed_powerup_button.event("on_click")
        def on_click_speed_powerup(event):
            speed_powerup_activate()

        self.anchor.add(
            anchor_x="left",
            anchor_y="top",
            align_x=10,
            align_y=-10,
            child=speed_powerup_button
        )
       
        self.music_player = None
        self.jump_sfx_player = None
        self.coin_sfx_player = None
        
        print("initializing variables") # cheers
        self.player_sprite = None
        self.pipe_sprite = None
        self.canmove = None
        self.physics_engine = None

        self.pipe_points = None

        self.camera = None
        self.gui_camera = None
        self.logo_sprite = None
        self.aurapoints = None
        self.aurapoints_text = None
        self.deathmessage = None
        self.aurapoints_text_shadow = None
        self.pipe_points_text = None
        self.pipe_points_text_shadow = None
        self.immortal = False
        self.pipe_amount = 0
        self.scene = None
        self.background = None
        self.show_hitboxes = False

    def setup(self) -> None: # setup stuff goes here instead of init so it can be re called on game reset
        add_to_runs()
        self.scene = arcade.Scene() # make an object of the scene class from arcade
        self.canmove = True 
        self.camera = arcade.Camera2D() # need this camera for sprites n stuff
        self.gui_camera = arcade.Camera2D() # need this camera for the GUI
        self.scene.add_sprite_list("coin_list", use_spatial_hash=True) 
        self.spawn_pipe(x_pos=1000, gapcenter=1000)
        self.aurapoints = 0
        self.has_game_started = False
        self.background = self.assets.get_texture(constants.BACKGROUND_TEX)
        self.background_sprite1 = arcade.Sprite(self.background, center_x=constants.WINDOW_WIDTH / 2, center_y=constants.WINDOW_HEIGHT / 2, scale=1)
        self.background_sprite2 = arcade.Sprite(self.background, center_x=constants.WINDOW_WIDTH, center_y=constants.WINDOW_HEIGHT / 2, scale=1)
        self.aurapoints_text = arcade.Text(f"lean gut size: {self.aurapoints}", x=10, y=7, font_size=30, color=arcade.color.ORANGE, font_name="NiseJSRF")
        self.aurapoints_text_shadow = arcade.Text(f"lean gut size: {self.aurapoints}", x=8, y=5, font_size=30, color=arcade.color.BLACK, font_name="NiseJSRF")
        self.pipe_points_text = arcade.Text(f"score: {self.pipe_points}", x=10, y=39, font_size=17, color=arcade.color.BLACK, font_name="NiseJSRF")
        self.pipe_points_text_shadow = arcade.Text(f"score: {self.pipe_points}", x=8, y=37, font_size=17, color=arcade.color.ORANGE, font_name="NiseJSRF")
        self.deathmessage = arcade.Text(f"you died after drinking {self.aurapoints} double cups of lean", x=60, y=300, color=arcade.color.BLACK, font_size=15, font_name="NiseJSRF")
        self.logo_sprite = arcade.Sprite(self.assets.get_texture(constants.GAME_LOGO_TEX), scale=1)
        self.logo_sprite.center_x = 390
        self.logo_sprite.center_y = 400
        self.scene.add_sprite("logo_list", self.logo_sprite)
        self.player_texture = self.assets.get_texture(constants.GIRLS_GIRLS_GIRLS_TEX)
        self.player_sprite = Player(self.player_texture)
        self.scene.add_sprite("player_sprite_list", self.player_sprite)
        self.scene.add_sprite_list("pipe_list")
        self.last_pipe_x_pos = 1000
        
        for _ in range(20):
            self.spawn_pipe(self.last_pipe_x_pos, gapcenter=random.uniform(100,600))
            self.last_pipe_x_pos += 450
  
        self.scene.add_sprite_list("street_list", use_spatial_hash=True)

        for i in range(0, 900, 50):
            street_sprite = arcade.Sprite(self.assets.get_texture(constants.STREET_TEX), scale=0.3)
            street_sprite.center_x = i
            street_sprite.center_y = 35
            # self.scene.add_sprite("street_list", street_sprite)

        self.physics_engine = arcade.PhysicsEnginePlatformer(self.player_sprite, walls=self.scene["street_list"], gravity_constant=constants.GRAVITY)

        if not self.music_player:
            self.music_player = arcade.play_sound(self.assets.get_sound(constants.BACKGROUNDMUSIC_SFX), volume=0.5, loop=True)

        self.dead = False

    def get_high_score(self):
        try:    
            with open("savedata/save.txt") as f:
                high_score = int(f.read())
                return high_score
        except FileNotFoundError:
            print("file not found")
            return 0 
        except PermissionError:
            print("permission error")
            return 0
    def get_runs(self):
        try:
            with open("savedata/runs.txt") as f:
                runs = f.read()
                return runs
        except FileNotFoundError:
            print("file not found")
            return 0
        except PermissionError:
            print("permission error")
            return 0

    def on_draw(self) -> None:
        self.clear(arcade.color.WHITE)
        arcade.draw_sprite(self.background_sprite1)
        arcade.draw_sprite(self.background_sprite2)
        
        #world stuff goes here
        self.camera.use()
        self.scene.draw()
        arcade.draw_text(f"Lean: {self.get_high_score()}", x=500, y=400, font_name="NiseJSRF", font_size=14, color=arcade.color.BLACK)
        arcade.draw_text(f"Runs: {self.get_runs()}", x=500, y=380, font_name="NiseJSRF", font_size=14, color=arcade.color.BLACK)

        if self.show_hitboxes == True:
            for pipe in self.scene["pipe_list"]:
                pipe.draw_hit_box(arcade.color.RED, line_thickness=2)
            self.player_sprite.draw_hit_box(arcade.color.BLUE, line_thickness=2)

        # gui stuff goes here
        self.gui_camera.use()
        self.aurapoints_text.draw()
        self.aurapoints_text_shadow.draw()
        self.pipe_points_text_shadow.draw()
        self.pipe_points_text.draw()
        self.ui.draw()
        if self.dead:
            self.deathmessage.draw()

    def on_key_press(self, key, modifiers):
        if self.canmove == True:
            if key == arcade.key.W or key == arcade.key.SPACE:
                self.has_game_started = True
                print("pressing W")
                self.jump_sfx_player = arcade.play_sound(self.assets.get_sound(constants.JUMP_SFX), volume=0.7)
                if self.physics_engine.can_jump():
                    self.player_sprite.jump()
                elif not self.physics_engine.can_jump() and constants.DOUBLE_JUMP == True:
                    self.player_sprite.jump()
            elif key == arcade.key.A:
                print("pressing A")
                self.player_sprite.walk_left()
            elif key == arcade.key.S:
                print("pressing S")
                self.player_sprite.change_y = -constants.PLAYER_MOVEMENT_SPEED
            elif key == arcade.key.D:
                print("pressing D")
                self.player_sprite.walk_right()
        if key == arcade.key.R: # there's definitely a more graceful way to do this
            print("game reset")
            self.setup()
        if key == arcade.key.I and self.immortal == False:
            print("immortality enabled")
            self.immortal = True
        elif key == arcade.key.I and self.immortal == True:
            print("immortality disabled")
            self.immortal = False
        if key == arcade.key.P:
            pause_menu_view = PauseView(self)
            self.window.show_view(pause_menu_view)
            print("game paused")
        if key == arcade.key.J:
            hangman.main()
        if key == arcade.key.Z:
            saveGame(aurapoints=self.aurapoints)
        if self.dead:
            if key == arcade.key.SPACE:
                self.setup()
        if self.show_hitboxes == False:
            if key == arcade.key.H:
                self.show_hitboxes = True
        elif self.show_hitboxes == True:
            if key == arcade.key.H:
                self.show_hitboxes = False # restructure this . its easy

    def on_key_release(self, key, modifiers):   
        if key == arcade.key.A or key == arcade.key.D:
            if self.physics_engine.can_jump():    
                self.player_sprite.stop()

    def on_update(self, delta_time):
        if self.has_game_started == False:
            self.player_sprite.change_x = 0
            self.player_sprite.change_y += 1

        speedfactor = 1.0
        if self.aurapoints >= 5:
            speedfactor += 0.1
        if self.aurapoints >= 10:
            speedfactor += 0.1
        if self.aurapoints >= 20:
            speedfactor += 0.2 # horrible difficulty scaling
        if self.aurapoints >= 40:
            speedfactor += 0.2 # whoever wrote this leveling logic is an imbecile
        
        if self.has_game_started:
            self.player_sprite.walk_right(speedfactor)
        
        self.background_sprite1.center_x -= constants.SCROLL_SPEED
        self.background_sprite2.center_x -= constants.SCROLL_SPEED
        if self.background_sprite1.center_x <= -constants.WINDOW_WIDTH / 2:
            self.background_sprite1.center_x = self.background_sprite2.center_x + constants.WINDOW_WIDTH
        if self.background_sprite2.center_x <= -constants.WINDOW_WIDTH / 2:
            self.background_sprite2.center_x = self.background_sprite1.center_x + constants.WINDOW_WIDTH
        
        if self.player_sprite.center_y >= constants.WINDOW_HEIGHT + 100 or self.player_sprite.center_y <= -100:
            self.dead = True # these arbitrary values are A little sketch bUt if it aint broke dont fix it
            print("out of bounds") # 2wks later update i dont even know what this does

        touchingpipe = arcade.check_for_collision_with_list(self.player_sprite, self.scene["pipe_list"])
        if touchingpipe and self.immortal == False:
            print("touching pipe")
            self.dead = True
            self.deathmessage.text = f"you died after drinking {self.aurapoints} double cups of lean"

        if self.dead:
            self.player_sprite.kill()
            self.canmove = False
            self.player_sprite.change_x = 0
            self.player_sprite.change_y = 0
            if self.aurapoints > self.get_high_score():
                saveGame(aurapoints=self.aurapoints)
            return

        if self.player_sprite.center_x == self.last_pipe_x_pos:
            self.pipe_points += 1
        
        self.physics_engine.update()

        target_x = self.player_sprite.center_x + 270
        target_y = self.player_sprite.center_y - 100
        new_x = arcade.math.lerp(self.camera.position.x, target_x, 0.1)
        new_y = arcade.math.lerp(self.camera.position.y, target_y, 0.1)
        final_y = new_y + 20
        clamped_y = arcade.math.clamp(final_y, 200,400)
        self.camera.position = (new_x, clamped_y)

        coin_hitlist = arcade.check_for_collision_with_list(self.player_sprite, self.scene["coin_list"])
        for coin in coin_hitlist:
            coin.remove_from_sprite_lists()
            self.coin_sfx_player = arcade.play_sound(self.assets.get_sound(constants.COIN_SFX), volume=0.45)
            self.aurapoints += 1
            self.aurapoints_text.text = f"lean gut size: {self.aurapoints}"
            self.aurapoints_text_shadow.text = f"lean gut size: {self.aurapoints}"
            newskin = random.randint(1,4)
            match newskin:
                case 1:
                    self.player_sprite.texture = self.assets.get_texture(constants.BOX_BOYS_TEX)
                case 2:
                    self.player_sprite.texture = self.assets.get_texture(constants.GIRLS_GIRLS_GIRLS_TEX)
                case 3:
                    self.player_sprite.texture = self.assets.get_texture(constants.TWOSEASONS_TEX)
                case 4:
                    self.player_sprite.texture = self.assets.get_texture(constants.TWENTYSEVENTEEN_TEX)
                case _:
                    print("error")

        if self.player_sprite.center_x > self.last_pipe_x_pos - 450 - 450 - 450:
            for _ in range(20):
                self.spawn_pipe(self.last_pipe_x_pos, gapcenter=random.uniform(100,600))
                self.last_pipe_x_pos += 450
                print("new pipes spawned")

    def spawn_pipe(self, x_pos, gapcenter) -> None:
        top_pipe_sprite = arcade.Sprite(self.assets.get_texture(constants.TOP_PIPE_TEX))
        top_pipe_sprite.height = 1000
        top_pipe_sprite.center_x = x_pos + 8.3
        top_pipe_sprite.bottom = gapcenter + (constants.PIPE_GAP / 2)

        bottom_pipe_sprite = arcade.Sprite(self.assets.get_texture(constants.BOTTOM_PIPE_TEX))
        bottom_pipe_sprite.height = 1000
        bottom_pipe_sprite.center_x = x_pos
        bottom_pipe_sprite.top = gapcenter - (constants.PIPE_GAP / 2)

        self.scene.add_sprite("pipe_list", top_pipe_sprite)
        self.scene.add_sprite("pipe_list", bottom_pipe_sprite)

        coin_y_coordinate_variator = random.randint(0,1)
        coin_sprite = arcade.Sprite(self.assets.get_texture(constants.COIN_TEX), scale=1.5)
        coin_sprite.center_x = x_pos + (450 / 2)
        if coin_y_coordinate_variator == 0:    
            coin_sprite.center_y = gapcenter + random.randint(50, constants.COIN_Y_COORDINATE_VARIATION)
        elif coin_y_coordinate_variator == 1:
            coin_sprite.center_y = gapcenter - random.randint(50, constants.COIN_Y_COORDINATE_VARIATION)
        self.scene.add_sprite("coin_list", coin_sprite)
        self.pipe_amount += 1
        print(f"{self.pipe_amount} pipes spawned.")

    def on_show_view(self):
        self.ui.enable()

    def on_hide_view(self):
        self.ui.disable()

class PauseView(arcade.View):
    def __init__(self, game_view):
        super().__init__()
        self.game_view = game_view
        self.assets = Asset_manager()
        self.assets.load_all_gui_textures()
        self.ui = arcade.gui.UIManager()
        play_button = arcade.gui.UITextureButton(texture=self.assets.get_texture(constants.PLAY_ICON_TEX),
                                                        scale=0.201
                                                        )
        @play_button.event("on_click")
        def on_click_switch_menu(event):
            self.window.show_view(game_view)
            print("play button pressed")
        
        self.anchor = self.ui.add(arcade.gui.UIAnchorLayout())
        self.anchor.add(
            anchor_x="center",
            anchor_y="center",
            align_x= -10,
            child=play_button
        )
        reset_high_score = arcade.gui.UITextureButton(texture=self.assets.get_texture(constants.RESET_ICON_TEX),
                                                      scale=0.451
                                                      )
        @reset_high_score.event("on_click")
        def on_click_reset_high_score(event):
            deleteSaveData()
            self.window.show_view(game_view)
            print("reset button pressed")

        self.anchor.add(
            anchor_x="center",
            anchor_y="center",
            align_x= 100,
            child=reset_high_score,        
            )

        arcade.set_background_color(arcade.color.WHITE)
        self.pause_text = arcade.Text("Paused!", color=arcade.color.BLACK, font_name="NiseJSRF", x=300, y=600) # fix later

    def on_show_view(self):
        self.ui.enable()

    def on_hide_view(self):
        self.ui.disable()

    def on_draw(self): 
        self.clear()
        self.ui.draw()
        self.pause_text.draw()
        arcade.draw_text("this is the pause menu. \n ",
                         multiline=True,
                         width=600,
                         x=150,
                         y=180,
                         align="center",
                         color=arcade.color.BLACK,
                         font_name="NiseJSRF")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.P:
            self.window.show_view(self.game_view)
            print("game unpaused")

def saveGame(aurapoints):
    print("game saved")
    straurapoints = str(aurapoints)
    with open("savedata/save.txt", "w") as f:
        f.write(straurapoints)

def deleteSaveData() -> None:
    print("save data cleared")
    with open("savedata/save.txt", "w") as f:
        f.write("0")
    with open("savedata/runs.txt", "w") as f:
        f.write("0")

def main() -> None:
    window = arcade.Window(title="Summrs Bird", resizable=False, width=constants.WINDOW_WIDTH, height=constants.WINDOW_HEIGHT)
    window.center_window()
    game = GameView()
    icon = pyglet.image.load(constants.GAME_ICON_TEX_PATH)
    icon_rgba = icon.get_image_data()
    game.window.set_icon(icon_rgba)
    window.show_view(game)
    game.setup()
    arcade.run()

if __name__ == "__main__":
    main() # to be honest i cant be bothered to write comments for 400 lines of code. DIY