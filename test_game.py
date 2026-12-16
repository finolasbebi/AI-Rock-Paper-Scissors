import unittest

from game_logic import check_winner
from ai_model import AIPlayer


class TestGame(unittest.TestCase):

    # Test game rules

    def test_rock_beats_scissors(self):
        self.assertEqual(
            check_winner("rock", "scissors"), "Win"
        )

    def test_paper_beats_rock(self):
        self.assertEqual(
            check_winner("paper", "rock"), "Win"
        )

    def test_scissors_beats_paper(self):
        self.assertEqual(
            check_winner("scissors", "paper"), "Win"
        )

    def test_draw(self):
        self.assertEqual(
            check_winner("rock", "rock"), "Draw"
        )

    # Test AI learning

    def test_ai_learning(self):
        ai = AIPlayer()

        ai.learn("rock")
        ai.learn("rock")
        ai.learn("paper")

        self.assertEqual(ai.predict_move(), "rock")

    def test_ai_counter_move(self):
        ai = AIPlayer()

        ai.learn("rock")
        ai.learn("rock")

        self.assertEqual(ai.get_ai_move(), "paper")

    def test_ai_valid_move(self):
        ai = AIPlayer()

        self.assertIn(
            ai.get_ai_move(),
            ["rock", "paper", "scissors"]
        )


if __name__ == "__main__":
    unittest.main()