import pyxel

class GameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        pyxel.run(self.update, self.draw)

    def update(self):
        if self.model.game_state == "START":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.model.game_state = "TRANSITION"
                pyxel.play(0, 0)

        elif self.model.game_state == "TRANSITION":
            if pyxel.btnp(pyxel.KEY_RETURN):
                self.model.game_state = "PLAYING"
                pyxel.play(0, 0)

        elif self.model.game_state == "PLAYING":
            scenario = self.model.get_current_scenario()
            num_choices = len(scenario.choices)

            if pyxel.btnp(pyxel.KEY_DOWN):
                iterations = 0
                while iterations < num_choices:
                    self.model.selected_choice_idx = (self.model.selected_choice_idx + 1) % num_choices
                    choice = scenario.choices[self.model.selected_choice_idx]
                    if choice.get("unlocked", True):
                        break
                    iterations += 1
                
            elif pyxel.btnp(pyxel.KEY_UP):
                iterations = 0
                while iterations < num_choices:
                    self.model.selected_choice_idx = (self.model.selected_choice_idx - 1) % num_choices
                    choice = scenario.choices[self.model.selected_choice_idx]
                    if choice.get("unlocked", True):
                        break
                    iterations += 1

            if pyxel.btnp(pyxel.KEY_RETURN):
                success = self.model.apply_choice(self.model.selected_choice_idx)
                if success:
                    pyxel.play(0, 0)
                else:
                    pyxel.play(0, 1)

        elif self.model.game_state == "END":
            if pyxel.btnp(pyxel.KEY_R):
                self.model.restart()
                pyxel.play(0, 0)

    def draw(self):
        if self.model.game_state == "START":
            self.view.draw_start_screen()
        elif self.model.game_state == "TRANSITION":
            self.view.draw_transition_screen(self.model)
        elif self.model.game_state == "PLAYING":
            self.view.draw_game_screen(self.model)
        elif self.model.game_state == "END":
            self.view.draw_end_screen(self.model)