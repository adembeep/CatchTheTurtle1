class Game:
    def __init__(self,screen,target,scoreboard,game_timer_seconds):
        self.screen = screen
        self.target = target
        self.scoreboard = scoreboard
        self.game_timer_seconds = game_timer_seconds * 1000
        self.game_is_on = True

    def start_game(self):
        self.scoreboard.update_time()
        self.screen.ontimer(self.game_over, self.game_timer_seconds)
        self.target.manage_appearance()

    def game_over(self):
        self.scoreboard.stop_timer()
        self.target.stop_moving()
        self.scoreboard.write_final_score()


