from turtle import Turtle
import random

class Target:
    def __init__(self, shape, color, screen_width, screen_height, timer, scoreboard):
        self.turtle = Turtle()
        self.turtle.shape(shape)
        self.turtle.color(color)
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.timer = timer
        self.scoreboard = scoreboard
        self.is_moving = True

        self.turtle.penup()
        self.turtle.hideturtle()
        self.turtle.onclick(self.was_clicked)

    def random_appearances(self):
        x_limit = int(self.screen_width / 2.1)
        y_limit = int(self.screen_height / 2.1)

        random_x = random.randint(-x_limit, x_limit)
        random_y = random.randint(-y_limit, y_limit)
        print(f"Target's coordinates: {random_x, random_y}")

        self.turtle.goto(random_x, random_y)

        self.turtle.getscreen().update()

    def hide_turtle(self):
        self.turtle.hideturtle()

    def show_turtle(self):
        self.turtle.showturtle()

    def manage_appearance(self):
        if self.is_moving:
            self.turtle.hideturtle()
            self.random_appearances()
            self.turtle.showturtle()
            self.turtle.getscreen().ontimer(self.manage_appearance, self.timer)
        else:
            self.turtle.hideturtle()

    def stop_moving(self):
        self.is_moving = False

    def was_clicked(self, x, y):
        """
        Handles the event when the turtle is clicked.
        It checks if the click was close enough to be a "hit" and updates the score.
        """
        distance_from_target = self.turtle.distance(x, y)

        if distance_from_target < 20:
            # Writes "Hit!" on the screen briefly
            self.turtle.write("Hit!", align="center", font=("lato", 12, "normal"))
            print(f"Click's coordinates: {distance_from_target}")
            self.scoreboard.update_score()
            # Schedules the text to be cleared after 600 milliseconds
            self.turtle.getscreen().ontimer(self.clear_hit_text, 600)

    def clear_hit_text(self):
        """Clears the "Hit!" text from the screen."""
        self.turtle.clear()