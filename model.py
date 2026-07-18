import pyxel
import math

class Scenario:
    def __init__(self, text, choices, art_coords=(0, 0)):
        self.text = text
        self.choices = choices
        self.art_coords = art_coords  

class Chapter:
    def __init__(self, title, age_text, scenarios):
        self.title = title
        self.age_text = age_text
        self.scenarios = scenarios

class GameModel:
    def __init__(self):
        self.metrics = {
            "Equality": 0,
            "Empathy": 0,
            "Responsibility": 0,
            "Intrepidity": 0
        }
        self.integrity_modifier = 0 
        self.integrity_score = 0
        
        self.current_chapter_idx = 0
        self.current_scenario_idx = 0
        self.selected_choice_idx = 0
        
        self.game_state = "START"
        self.final_ending_id = ""
        self.final_ending_text = ""

        self.chapters = [
            # CHAPTER 1
            Chapter(
                "CHAPTER 1: Student", "Age 16",
                [
                    Scenario(
                        "A classmate quietly asks to borrow your notebook because they cannot afford the required workbook.",
                        [
                            {"text": "A. Let them borrow it whenever they need.", "effects": {"Empathy": 2, "Equality": 1, "Responsibility": -1}},
                            {"text": "B. Organize a class-wide sharing system.", "effects": {"Equality": 2, "Responsibility": 1, "Intrepidity": -1}},
                            {"text": "C. Suggest they ask the teacher instead.", "effects": {"Responsibility": 2, "Empathy": -1}},
                            {"text": "D. Keep your notebook for yourself.", "effects": {"Responsibility": 1, "Equality": -2, "Empathy": -1}}
                        ],
                        art_coords=(16, 0) 
                    ),
                    Scenario(
                        "The student council wants to protest the removal of financial aid programs.",
                        [
                            {"text": "A. Join the protest.", "effects": {"Intrepidity": 2, "Equality": 1, "Responsibility": -1}},
                            {"text": "B. Attend the meeting and negotiate with officials.", "effects": {"Responsibility": 2, "Empathy": 1, "Intrepidity": -1}},
                            {"text": "C. Stay focused on your studies.", "effects": {"Responsibility": 1, "Equality": -1}},
                            {"text": "D. Publicly criticize the protest.", "effects": {"Responsibility": 1, "Empathy": -2, "Equality": -1}}
                        ],
                        art_coords=(32, 0) 
                    )
                ]
            ),
            # CHAPTER 2
            Chapter(
                "CHAPTER 2: Young Adult", "Age 22",
                [
                    Scenario(
                        "Your father was replaced by automation. Former employees organize demonstrations against the company.",
                        [
                            {"text": "A. Join the demonstrations.", "effects": {"Intrepidity": 2, "Empathy": 1, "Responsibility": -1}},
                            {"text": "B. Help workers prepare legal complaints.", "effects": {"Responsibility": 2, "Equality": 1, "Intrepidity": -1}},
                            {"text": "C. Encourage your father to accept severance.", "effects": {"Responsibility": 2, "Equality": -1, "Empathy": -1}},
                            {"text": "D. Focus on finding options for your family.", "effects": {"Responsibility": 1, "Empathy": 1, "Equality": -2}}
                        ],
                        art_coords=(0, 16) 
                    ),
                    Scenario(
                        "Your sibling asks you to speak publicly about discrimination in their workplace.",
                        [
                            {"text": "A. Speak publicly.", "effects": {"Intrepidity": 2, "Equality": 1, "Responsibility": -1}},
                            {"text": "B. Support them privately.", "effects": {"Empathy": 2, "Intrepidity": -1}},
                            {"text": "C. Advise them to avoid conflict.", "effects": {"Responsibility": 2, "Equality": -1}},
                            {"text": "D. Stay uninvolved.", "effects": {"Responsibility": 1, "Empathy": -2}}
                        ],
                        art_coords=(16, 16) 
                    )
                ]
            ),
            # CHAPTER 3
            Chapter(
                "CHAPTER 3: Entrepreneur", "Age 30",
                [
                    Scenario(
                        "You created a successful manufacturing company, but quarterly profits are lower than expected.",
                        [
                            {"text": "A. Increase wages anyway.", "effects": {"Equality": 2, "Empathy": 2, "Responsibility": -2}},
                            {"text": "B. Keep wages unchanged while investing profits.", "effects": {"Responsibility": 2, "Equality": 1, "Empathy": -1}},
                            {"text": "C. Replace some jobs with automation.", "effects": {"Responsibility": 2, "Empathy": -2, "Equality": -1}},
                            {"text": "D. Introduce profit-sharing.", "effects": {"Equality": 2, "Responsibility": 1, "Intrepidity": -1}}
                        ],
                        art_coords=(48, 16)
                    ),
                    Scenario(
                        "Your employees formally request shorter, healthier working hours.",
                        [
                            {"text": "A. Reduce work hours.", "effects": {"Empathy": 2, "Equality": 1, "Responsibility": -2}},
                            {"text": "B. Maintain current hours.", "effects": {"Responsibility": 2, "Empathy": -1}},
                            {"text": "C. Offer flexible schedules.", "effects": {"Responsibility": 1, "Empathy": 1, "Equality": -1}}
                        ],
                        art_coords=(0, 32) 
                    )
                ]
            ),
            # CHAPTER 4
            Chapter(
                "CHAPTER 4: Mayor", "Age 40",
                [
                    Scenario(
                        "A poor neighborhood stands precisely where investors want to construct luxury condominiums.",
                        [
                            {"text": "A. Approve redevelopment.", "effects": {"Responsibility": 2, "Equality": -2, "Empathy": -1}},
                            {"text": "B. Require affordable housing in the project.", "effects": {"Equality": 2, "Responsibility": 2, "Intrepidity": -1}},
                            {"text": "C. Reject redevelopment entirely.", "effects": {"Intrepidity": 2, "Empathy": 2, "Responsibility": -2}},
                            {"text": "D. Delay decision to consult residents.", "effects": {"Empathy": 1, "Responsibility": 2, "Intrepidity": -1}}
                        ],
                        art_coords=(32, 32) 
                    ),
                    Scenario(
                        "The public transportation system is rapidly deteriorating.",
                        [
                            {"text": "A. Raise taxes to improve it.", "effects": {"Equality": 2, "Responsibility": 2, "Empathy": -1}},
                            {"text": "B. Privatize transit system.", "effects": {"Responsibility": 2, "Equality": -2}},
                            {"text": "C. Keep the current operating budget.", "effects": {"Responsibility": 1, "Equality": -1, "Empathy": -1}}
                        ],
                        art_coords=(48, 32)
                    )
                ]
            ),
            # CHAPTER 5
            Chapter(
                "CHAPTER 5: Presidential Campaign", "Age 50",
                [
                    Scenario(
                        "A massive conglomerate offers to fund your presidential bid. Hidden strings are expected later.",
                        [
                            {"text": "A. Accept the funding.", "effects": {"Responsibility": 2}, "integrity_mod": -2},
                            {"text": "B. Decline the funding.", "effects": {"Intrepidity": 2, "Responsibility": -1}},
                            {"text": "C. Accept it and publicly disclose every donation.", "effects": {"Responsibility": 2, "Equality": 1, "Intrepidity": -1}},
                            {"text": "D. Seek only small public donations.", "effects": {"Equality": 2, "Empathy": 2, "Responsibility": -2}}
                        ],
                        art_coords=(16, 48) 
                    )
                ]
            ),
            # CHAPTER 6
            Chapter(
                "CHAPTER 6: President", "Reform Package",
                [
                    Scenario(
                        "The Republic awaits your historic first major reform package. Which route will you execute?",
                        [],
                        art_coords=(0, 48) 
                    )
                ]
            )
        ]

        self.transition_art_map = [
            (0, 0),    # Student
            (48, 0),   # Adult
            (32, 16),  # Entrepreneur
            (16, 32),  # Mayor
            (0, 48),   # Campaign
            (32, 48)   # President
        ]

    def get_current_chapter(self):
        return self.chapters[self.current_chapter_idx]

    def get_current_scenario(self):
        chapter = self.get_current_chapter()
        return chapter.scenarios[self.current_scenario_idx]

    def calculate_integrity(self):
        sum_scores = (
            self.metrics["Equality"] +
            self.metrics["Empathy"] +
            self.metrics["Responsibility"] +
            self.metrics["Intrepidity"]
        )
        val = math.floor(sum_scores / 4) + self.integrity_modifier
        return max(0, val)

    def get_available_presidential_options(self):
        self.integrity_score = self.calculate_integrity()
        eq = self.metrics["Equality"]
        emp = self.metrics["Empathy"]
        res = self.metrics["Responsibility"]
        it = self.metrics["Intrepidity"]
        integ = self.integrity_score

        options = []

        unlocked_a = (eq >= 8 and emp >= 7 and res >= 7 and it >= 6 and integ >= 7)
        options.append({
            "text": "A. Comprehensive Social Democracy" if unlocked_a else "[LOCKED] Choice A: Social Democracy",
            "unlocked": unlocked_a,
            "id": "A"
        })

        unlocked_b = (res >= 8 and eq >= 6 and integ >= 5)
        options.append({
            "text": "B. Gradual Reform" if unlocked_b else "[LOCKED] Choice B: Gradual Reform",
            "unlocked": unlocked_b,
            "id": "B"
        })

        options.append({
            "text": "C. Market Liberalization",
            "unlocked": True,
            "id": "C"
        })

        unlocked_d = (res >= 8 and it >= 6 and integ < 5)
        options.append({
            "text": "D. Centralized Authority" if unlocked_d else "[LOCKED] Choice D: Centralized Authority",
            "unlocked": unlocked_d,
            "id": "D"
        })

        return options

    def apply_choice(self, choice_idx):
        chapter = self.get_current_chapter()
        
        if self.current_chapter_idx == 5:
            options = self.get_available_presidential_options()
            chosen_opt = options[choice_idx]
            if not chosen_opt["unlocked"]:
                return False

            self.evaluate_ending(chosen_opt["id"])
            self.game_state = "END"
            return True

        scenario = self.get_current_scenario()
        choice = scenario.choices[choice_idx]

        for metric, val in choice.get("effects", {}).items():
            self.metrics[metric] = max(0, min(8, self.metrics[metric] + val))

        if "integrity_mod" in choice:
            self.integrity_modifier += choice["integrity_mod"]

        if self.current_scenario_idx + 1 < len(chapter.scenarios):
            self.current_scenario_idx += 1
        else:
            self.current_chapter_idx += 1
            self.current_scenario_idx = 0
            
            if self.current_chapter_idx == 5:
                self.chapters[5].scenarios[0].choices = self.get_available_presidential_options()
                for idx, opt in enumerate(self.chapters[5].scenarios[0].choices):
                    if opt["unlocked"]:
                        self.selected_choice_idx = idx
                        break

            self.game_state = "TRANSITION"

        return True

    def evaluate_ending(self, ending_id):
        self.integrity_score = self.calculate_integrity()
        if ending_id == "A":
            self.final_ending_text = (
                "ENDING A: COMPREHENSIVE SOCIAL DEMOCRACY\n\n"
                "You build universal healthcare, robust labor protections, and "
                "strong environmental guards. Growth slows momentarily, but trust "
                "skyrockets. The Republic enters an era of high equity and stability."
            )
        elif ending_id == "B":
            self.final_ending_text = (
                "ENDING B: GRADUAL REFORM\n\n"
                "You strengthen social safety nets safely while protecting established market "
                "institutions. Standards of living elevate steadily across classes, though structural "
                "unevenness and political lobbying remain unresolved."
            )
        elif ending_id == "C":
            self.final_ending_text = (
                "ENDING C: MARKET LIBERALIZATION\n\n"
                "Economic growth explodes through deep deregulation and private initiative. "
                "Technological innovation thrives, but wealth concentrates heavily in corporate "
                "pockets, leaving vulnerable sectors isolated."
            )
        elif ending_id == "D":
            self.final_ending_text = (
                "ENDING D: CENTRALIZED AUTHORITY\n\n"
                "Believing swift execution is paramount, you consolidate power. "
                "Infrastructure improves rapidly, but dissenting opinions are muted as civic "
                "liberties and checks-and-balances slowly fade away."
            )

    def restart(self):
        self.__init__()







