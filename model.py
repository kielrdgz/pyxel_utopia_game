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
                        "A classmate quietly approaches you and asks if they may borrow your book, not because they had forgotten it, but due to the fact that their family cannot afford it.",
                        [
                            {"text": "A. Let them borrow it whenever they need.", "effects": {"Empathy": 3, "Equality": 1, "Responsibility": 1}},
                            {"text": "B. You stand up and propose to organize a class-wide sharing system.", "effects": {"Equality": 2, "Empathy": 2, "Responsibility": 1, "Intrepidity": 1}},
                            {"text": "C. Suggest that they consult the teacher instead.", "effects": {"Responsibility": 2,}},
                            {"text": "D. Keep the book for yourself and let them ask someone else.", "effects": {"Responsibility": 1, "Equality": -1, "Empathy": -1}}
                        ],
                        art_coords=(16, 0) 
                    ),
                    Scenario(
                        "The student council wants to protest against the removal of student financial aid programs. You are reminded of your classmate who cannot afford the books for your lessons.",
                        [
                            {"text": "A. Join the protest.", "effects": {"Intrepidity": 3, "Empathy": 2, "Equality": 2, "Responsibility": -1}},
                            {"text": "B. Work on the sidelines, attending meetings with officials to negotiate regarding the issue.", "effects": {"Responsibility": 1, "Empathy": 1, "Intrepidity": 1}},
                            {"text": "C. I’d rather stay focused on my studies.", "effects": {"Responsibility": 2, "Empathy": -1, "Equality": -1, "Intrepidity": -1}},
                            {"text": "D. Compromise the removal by proposing accessible free education for those who cannot afford it.", "effects": {"Responsibility": 1, "Intrepidity": 1, "Empathy": 1, "Equality": 1}}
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
                        "Your father was fired from his job and is replaced by automation. His fellow coworkers who experienced the same organize demonstrations against the company.",
                        [
                            {"text": "A. Join the demonstrations.", "effects": {"Intrepidity": 3, "Empathy": 2, "Equality": 2, "Responsibility": -1}},
                            {"text": "B. Help them prepare legal complaints.", "effects": {"Responsibility": 1, "Empathy": 1, "Intrepidity": 1}},
                            {"text": "C. Encourage your father to accept severance pay.", "effects": {"Responsibility": 2, "Equality": -1, "Empathy": -1}},
                            {"text": "D. Focus on finding alternative options for your family.", "effects": {"Responsibility": 2, "Empathy": 1, "Equality": -1}}
                        ],
                        art_coords=(0, 16) 
                    ),
                    Scenario(
                        "You observe that your older sibling, a member of the LGBTQ+ community, is often in a sour mood when they come home. You then discover that they are being discriminated against in their workplace.",
                        [
                            {"text": "A. Speak publicly, criticizing the company against this injustice.", "effects": {"Intrepidity": 2, "Equality": 1, "Empathy": 2, "Responsibility": -1}},
                            {"text": "B. Support them privately.", "effects": {"Empathy": 1, "Responsibility": 1, "Intrepidity": -1}},
                            {"text": "C. Advise them to avoid inciting conflict for their own safety.", "effects": {"Responsibility": -2, "Intrepidity": -1, "Empathy": 1}},
                            {"text": "D. Advise them to resign and switch jobs to a similar company that’s more welcoming.", "effects": {"Responsibility": -1, "Equality": -1, "Intrepidity": -1}}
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
                        "You created a successful manufacturing company, but quarterly profits are lower than expected. You sense that workers are underpaid, affecting their performance and efficiency.",
                        [
                            {"text": "A. Risk to increase worker wages proportional to worker efficiency.", "effects": {"Responsibility": 1, "Intrepidity": 1, "Empathy": 1, "Equality": -1}},
                            {"text": "B. Keep the current wages unchanged while investing profits.", "effects": {"Responsibility": 1, "Intrepidity": 1, "Empathy": -1}},
                            {"text": "C. Replace some jobs with automation, but open more opportunities in developing sectors.", "effects": {"Responsibility": 1, "Empathy": -1, "Equality": 1}},
                            {"text": "D. Introduce profit-sharing to increase worker efficiency and company growth.", "effects": {"Equality": 2, "Responsibility": 1, "Empathy": 1}}
                        ],
                        art_coords=(48, 16)
                    ),
                    Scenario(
                        "Your employees formally request shorter, healthier working hours.",
                        [
                            {"text": "A. Reduce required work hours, reduce wages, but give bonuses to those who work more hours.", "effects": {"Empathy": 1, "Equality": -1, "Responsibility": 1}},
                            {"text": "B. Keep the work schedule unchanged.", "effects": {"Responsibility": 1, "Empathy": -2, "Intrepidity": -1}},
                            {"text": "C. Change the work hours to a weekly quota, and offer flexible schedules.", "effects": {"Responsibility": 1, "Empathy": 1, "Equality": 1}},
                            {"text": "D. Reduce required work hours, keeping the pay unchanged.", "effects": {"Responsibility": 1, "Empathy": 2, "Equality": 2}}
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
                        "A poor neighborhood stands precisely where investors want to construct and redevelop the land into luxury condominiums.",
                        [
                            {"text": "A. Approve redevelopment.", "effects": {"Responsibility": 2, "Equality": -2, "Empathy": -2}},
                            {"text": "B. Require affordable housing and just compensation in the project.", "effects": {"Equality": 1, "Responsibility": 2, "Empathy": 1}},
                            {"text": "C. Reject redevelopment entirely.", "effects": {"Intrepidity": 2, "Empathy": 2, "Responsibility": -1}},
                            {"text": "D. Delay the decision by consulting with the local residents first.", "effects": {"Empathy": 1, "Responsibility": 1, "Intrepidity": -1}}
                        ],
                        art_coords=(32, 32) 
                    ),
                    Scenario(
                        "The public transportation system is rapidly deteriorating.",
                        [
                            {"text": "A. Raise the taxation of private vehicles to obtain the means to improve public transportation.", "effects": {"Equality": 2, "Responsibility": 1, "Empathy": -1}},
                            {"text": "B. Invest in the privatization of the transit system instead.", "effects": {"Responsibility": 2, "Equality": -2}},
                            {"text": "C. Keep the current status quo.", "effects": {"Responsibility": -1, "Equality": -1, "Empathy": -1, "Intrepidity": -2}},
                            {"text": "D. Risk investing in making public transportation more comfortable and systematic.", "effects": {"Responsibility": 2, "Equality": 1, "Intrepidity": 1}}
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
                        "A massive conglomerate offers to privately fund your presidential bid. Hidden strings are to be expected later.",
                        [
                            {"text": "A. Accept the funding.", "effects": {"Responsibility": 2, "Equality": -1}, "integrity_mod": -2},
                            {"text": "B. Decline the funding.", "effects": {"Intrepidity": 2, "Responsibility": -1}},
                            {"text": "C. Accept the funding and publicly disclose every donation.", "effects": {"Responsibility": 2, "Equality": 1, "Intrepidity": 1}},
                            {"text": "D. Decline the funding but gratefully accept only small public donations.", "effects": {"Equality": 1, "Empathy": 1, "Intrepidity": 1}}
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
            "text": "Choice A. Comprehensive Social Democracy" if unlocked_a else "[LOCKED] Choice A: Social Democracy",
            "unlocked": unlocked_a,
            "id": "A"
        })

        unlocked_b = (res >= 4 and eq >= 6 and emp >= 4 and integ >= 5)
        options.append({
            "text": "Choice B. Gradual Reform" if unlocked_b else "[LOCKED] Choice B: Gradual Reform",
            "unlocked": unlocked_b,
            "id": "B"
        })

        unlocked_d = (res >= 7 and it >= 2 and integ < 5)
        options.append({
            "text": "[LOCKED] Choice C: Market Liberalization" if unlocked_d else "Choice C. Market Liberalization", 
            "unlocked": not unlocked_d,
            "id": "C"
        })

        options.append({
            "text": "Choice D. Centralized Authority" if unlocked_d else "[LOCKED] Choice D: Centralized Authority",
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
                "You vow to eradicate the injustices of the past. Through your experience, your EMPATHY to your community, "
                "your INTREPIDITY to fight for what's right, while staying RESPONSIBLE to never lose your way, "
                "you build universal healthcare, robust labor protections, and "
                "strong environmental guards. Growth slows momentarily, but trust "
                "skyrockets. The Republic enters an era of high equity and stability as true EQUALITY is achieved.\n\n"
                " \n"
                "--- UTOPIAN ENDING ---"
            )
        elif ending_id == "B":
            self.final_ending_text = (
                "ENDING B: GRADUAL REFORM\n\n"
                "With such strong RESPONSBILITY, you strengthen social safety nets safely while protecting established market "
                "institutions. You value EQUALITY above all, as your EMPATHY allowed you to seek the needs of your people. "
                "Standards of living elevate steadily across classes, though structural "
                "unevenness and political lobbying remain unresolved as you lack the INTREPIDITY or RESPONSIBILITY to address them.\n\n"
                " \n"
                "--- GOOD ENDING ---"
            )
        elif ending_id == "C":
            self.final_ending_text = (
                "ENDING C: MARKET LIBERALIZATION\n\n"
                "Economic growth explodes through deep deregulation and private initiative. "
                "Technological innovation thrives, but wealth concentrates heavily in corporate "
                "pockets, leaving vulnerable sectors isolated. Perhaps if the choices you made in the past were different, "
                "are the values you hold and the qualities you embody will break through the shackles of capitalistic injustice.\n\n"
                " \n"
                "--- NEUTRAL ENDING ---"
            )
        elif ending_id == "D":
            self.final_ending_text = (
                "ENDING D: CENTRALIZED AUTHORITY\n\n"
                "Believing swift execution is paramount, you consolidate wealth and power. "
                "Infrastructure improves rapidly. But for you, dissenting opinions are muted; with civic "
                "liberties and checks-and-balances slowly fading away. Your strong sense of a selfish RESPONSIBILITY "
                "blinds you of EMPATHY, becoming an INTREPID authoritarian ruler who believes progress can be achieved at the expense of others, robbing people of their EQUALITY.\n\n\n"
                " \n"
                "--- BAD ENDING ---"
            )

    def restart(self):
        self.__init__()
