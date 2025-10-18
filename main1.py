from turtle import Screen
from target import Target
from scoreboard import Scoreboard
from game import Game
from ascii import ascii_turtle


print("----------------------------------------------------")
print("----------------------------------------------------")
print(ascii_turtle)
print("----------------------------------------------------")
print("----------------------------------------------------")


screen_width = int(input("Enter desired screen width (e.g., 800): \n"))
screen_height = int(input("Enter desired screen height (e.g., 600): \n"))
user_timer = int(input("Enter time between appearances (in milliseconds): \n"))
game_timer_seconds = int(input("Set an overall time for the game (in seconds): \n"))

screen = Screen()
screen.colormode(255)
screen.title("Catch the Turtle")
screen.setup(screen_width, screen_height)

game_scoreboard = Scoreboard(screen_height, game_timer_seconds * 1000)
game_target = Target(
    "turtle", "deepskyblue4", screen_width, screen_height, user_timer, game_scoreboard
)

game_manager = Game(screen, game_target, game_scoreboard, game_timer_seconds)

game_manager.start_game()
screen.listen()
screen.mainloop()