from turtle import Turtle
import time


class Scoreboard:
    def __init__(self, screen_height, game_time_milliseconds):
        self.score = 0
        self.game_time_milliseconds = game_time_milliseconds
        self.game_time_seconds = self.game_time_milliseconds / 1000
        self.timer_is_on = True

        self.score_turtle = Turtle()
        self.score_turtle.penup()
        self.score_turtle.hideturtle()
        score_x_cor = 0
        score_y_cor = (screen_height / 2) - 40
        self.score_turtle.goto(score_x_cor, score_y_cor)
        self.display_score()

        self.time_turtle = Turtle()
        self.time_turtle.penup()
        self.time_turtle.hideturtle()
        time_x_cor = 0
        time_y_cor = (screen_height / 2) - 80
        self.time_turtle.goto(time_x_cor, time_y_cor)

        self.start_time = time.time()
        self.update_time()

    def update_score(self):
        self.score += 1
        self.display_score()

    def display_score(self):
        self.score_turtle.clear()
        self.score_turtle.write(
            f"Score: {self.score}", align="center", font=("lato", 20, "normal")
        )

    def update_time(self):
        if self.timer_is_on:
            remaining_time = round(
                self.game_time_seconds - (time.time() - self.start_time)
            )
            self.time_turtle.clear()
            self.time_turtle.write(
                f"Time: {remaining_time}", align="center", font=("lato", 20, "normal")
            )
            self.time_turtle.getscreen().ontimer(self.update_time, 1000)

    def stop_timer(self):
        self.timer_is_on = False

    def write_final_score(self):
        self.score_turtle.goto(0, 0)
        self.score_turtle.write(
            f"Final Score: {self.score}", align="center", font=("lato", 30, "bold")
        )