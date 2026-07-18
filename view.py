import pyxel

class GameView:
    def __init__(self):
        self.width = 256
        self.height = 220
        pyxel.init(self.width, self.height, title="Capitopolis: Path to Utopia", display_scale=3)
        
        try:
            pyxel.load("utopia.pyxres")
        except Exception:
            pass

    def draw_scaled_art(self, screen_x, screen_y, src_u, src_v):
        for px in range(16):
            for py in range(16):
                # Read color code from image bank 0
                color = pyxel.images[0].pget(src_u + px, src_v + py)
                # If the color matches 6, skip drawing to keep transparency alive
                if color != 6:
                    pyxel.rect(screen_x + (px * 2), screen_y + (py * 2), 2, 2, color)

    def draw_start_screen(self):
        pyxel.cls(0)
        pyxel.rectb(6, 6, self.width - 12, self.height - 12, 5)
        pyxel.rectb(10, 10, self.width - 20, self.height - 20, 1)

        pyxel.text(80, 45, "C A P I T O L O P I S", 8)
        pyxel.text(88, 57, "The Road to Reform", 7)

        desc = (
            "Guide your character from a struggling 16-year-old student to "
            "President. Your decisions on social struggles shape four critical "
            "values: Equality, Empathy, Responsibility, and Intrepidity.\n\n"
            "Will your integrity survive the political machine?"
        )
        self.draw_wrapped_text(25, 85, desc, 6, 206)

        if pyxel.frame_count % 30 < 15:
            pyxel.text(75, 175, "PRESS [ENTER] TO START", 11)

    def draw_transition_screen(self, model):
        pyxel.cls(0)
        pyxel.rectb(10, 10, self.width - 20, self.height - 20, 13)

        chapter = model.get_current_chapter()
        pyxel.text(105, 55, f"--- {chapter.age_text} ---", 10)
        pyxel.text(62, 70, chapter.title, 7)
        
        art_x = (self.width // 2) - 18
        pyxel.rect(art_x, 90, 36, 36, 6)   
        pyxel.rectb(art_x, 90, 36, 36, 5)
        
        art_idx = min(model.current_chapter_idx, len(model.transition_art_map) - 1)
        u, v = model.transition_art_map[art_idx]
        self.draw_scaled_art(art_x + 2, 92, u, v)

        if pyxel.frame_count % 30 < 15:
            pyxel.text(68, 175, "PRESS [ENTER] TO CONTINUE", 13)

    def draw_game_screen(self, model):
        pyxel.cls(0)

        pyxel.rect(0, 0, self.width, 26, 1)
        pyxel.line(0, 26, self.width, 26, 13)

        metrics = ["Equality", "Empathy", "Responsibility", "Intrepidity"]
        colors = [11, 8, 10, 12]

        for idx, key in enumerate(metrics):
            x = 6 + (idx * 63)
            val = model.metrics[key]
            pyxel.text(x, 4, key[:4].upper(), 7)
            pyxel.text(x, 12, f"{val}/8", colors[idx])
            
            pyxel.rect(x, 19, 32, 2, 5)
            bar_width = int((val / 8.0) * 32)
            pyxel.rect(x, 19, bar_width, 2, colors[idx])

        chapter = model.get_current_chapter()
        scenario = model.get_current_scenario()

        pyxel.text(48, 32, f"{chapter.title} | {chapter.age_text}", 14)
        self.draw_wrapped_text(48, 43, scenario.text, 7, 200)

        pyxel.rect(6, 34, 36, 36, 6)
        pyxel.rectb(6, 34, 36, 36, 13)
        
        u, v = scenario.art_coords
        self.draw_scaled_art(8, 36, u, v)

        start_y = 112
        for idx, choice in enumerate(scenario.choices):
            y_pos = start_y + (idx * 22)
            is_selected = (idx == model.selected_choice_idx)
            is_unlocked = choice.get("unlocked", True)

            if not is_unlocked:
                bg, border, text_col = 0, 5, 5
            elif is_selected:
                bg = 5
                border = 11 if pyxel.frame_count % 12 < 6 else 10
                text_col = 7
            else:
                bg, border, text_col = 1, 13, 6

            pyxel.rect(8, y_pos, 240, 19, bg)
            pyxel.rectb(8, y_pos, 240, 19, border)
            self.draw_wrapped_text(14, y_pos + 3, choice["text"], text_col, 230)

        pyxel.text(8, 206, "[UP/DOWN] Switch Option   [ENTER] Accept", 5)

    def draw_end_screen(self, model):
        pyxel.cls(0)
        pyxel.rectb(6, 6, self.width - 12, self.height - 12, 11)

        pyxel.text(12, 15, "--- THE REPUBLIC'S DESTINY ---", 10)
        self.draw_wrapped_text(12, 32, model.final_ending_text, 7, 232)

        pyxel.line(12, 132, self.width - 12, 132, 13)
        pyxel.text(12, 140, "RECORDS & INTERNAL INTEGRITY DEBRIEF:", 14)
        
        debrief = (
            f"Final Qualities:\n"
            f"  Equality: {model.metrics['Equality']}  Empathy: {model.metrics['Empathy']}\n"
            f"  Responsibility: {model.metrics['Responsibility']}  Intrepidity: {model.metrics['Intrepidity']}\n"
            f"Calculated Integrity: {model.integrity_score}  (Integrity Modifier: {model.integrity_modifier})"
        )
        self.draw_wrapped_text(12, 150, debrief, 6, 232)

        if pyxel.frame_count % 30 < 15:
            pyxel.text(70, 198, "PRESS [R] TO PLAY AGAIN", 9)

    def draw_wrapped_text(self, x, y, text, color, max_width):
        lines = text.split('\n')
        current_y = y
        for line in lines:
            words = line.split(' ')
            current_line = ""
            for word in words:
                test_line = current_line + (" " if current_line else "") + word
                if len(test_line) * 4 > max_width:
                    pyxel.text(x, current_y, current_line, color)
                    current_line = word
                    current_y += 8
                else:
                    current_line = test_line
            if current_line:
                pyxel.text(x, current_y, current_line, color)
                current_y += 8