import random
from collections import Counter


class AIPlayer:

    def __init__(self):
        self.player_history = []

    def learn(self, player_move):
        self.player_history.append(player_move)

    def predict_move(self):

        if not self.player_history:
            return random.choice(
                ["rock", "paper", "scissors"]
            )

        counts = Counter(self.player_history)

        return counts.most_common(1)[0][0]

    def get_ai_move(self):

        prediction = self.predict_move()

        counter_moves = {
            "rock": "paper",
            "paper": "scissors",
            "scissors": "rock"
        }

        return counter_moves[prediction]

    def get_statistics(self):

        counts = Counter(self.player_history)

        return counts