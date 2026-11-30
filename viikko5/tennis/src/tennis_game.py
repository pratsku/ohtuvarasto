
class TennisGame:
    POINT_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self.get_tied_score()

        if self.player1_score >= 4 or self.player2_score >= 4:
            return self.get_advantage_or_winner()

        return self.get_regular_score()

    def get_tied_score(self):
        if self.player1_score == 0:
            return "Love-All"
        if self.player1_score == 1:
            return "Fifteen-All"
        if self.player1_score == 2:
            return "Thirty-All"
        return "Deuce"

    def get_advantage_or_winner(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        if score_difference == -1:
            return "Advantage player2"
        if score_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def get_regular_score(self):
        player1_points = self.POINT_NAMES[self.player1_score]
        player2_points = self.POINT_NAMES[self.player2_score]

        return f"{player1_points}-{player2_points}"
