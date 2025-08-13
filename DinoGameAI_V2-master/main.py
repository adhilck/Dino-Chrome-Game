from Game import Game
import sys

if __name__ == "__main__":
    game = Game()
    if len(sys.argv) > 1 and sys.argv[1] == "auto":
        game.play_auto()
    else:
        game.play()

