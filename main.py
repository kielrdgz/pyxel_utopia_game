import pyxel
from model import *
from view import *
from controller import *


if __name__ == "__main__":
    model = GameModel()
    view = GameView()

    pyxel.sounds[0].set("r", "p", "3", "n", 10)
    pyxel.sounds[1].set("g1", "t", "7", "n", 15)

    controller = GameController(model, view)