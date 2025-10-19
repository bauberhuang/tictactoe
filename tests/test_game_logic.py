import unittest

from tests.test_utils import load_app

app_module = load_app()
Player = app_module.Player
Match = app_module.Match
apply_move = app_module.apply_move
evaluate_winner = app_module.evaluate_winner


class GameLogicTests(unittest.TestCase):
    """Verify the endless tic tac toe mechanics."""

    def setUp(self):
        self.player_one = Player("p1", "たろう", "sid1")
        self.player_two = Player("p2", "はなこ", "sid2")
        self.match = Match("m1", self.player_one, self.player_two)

    def test_apply_move_fills_and_switches_turn(self):
        """The board should record moves and alternate turns."""
        self.assertTrue(apply_move(self.match, "p1", 0))
        self.assertEqual(self.match.board[0], "〇")
        self.assertEqual(self.match.turn, "p2")
        self.assertFalse(apply_move(self.match, "p1", 1))
        self.assertTrue(apply_move(self.match, "p2", 1))

    def test_oldest_move_removed_when_board_full(self):
        """When all cells are filled, the oldest mark disappears before the next move."""
        sequence = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        for index, position in enumerate(sequence):
            player_id = "p1" if index % 2 == 0 else "p2"
            self.assertTrue(apply_move(self.match, player_id, position))
        next_player = self.match.turn
        existing_positions = [
            move["position"] for move in self.match.moves if move["player"] == next_player
        ]
        self.assertTrue(existing_positions)
        earliest_same_position = existing_positions[0]
        self.assertTrue(apply_move(self.match, next_player, earliest_same_position))

        counts = sum(cell is not None for cell in self.match.board)
        self.assertEqual(counts, 9)

        expected_symbol = "〇" if next_player == "p1" else "✕"
        self.assertEqual(self.match.board[earliest_same_position], expected_symbol)

        o_count = self.match.board.count("〇")
        x_count = self.match.board.count("✕")
        self.assertEqual(o_count + x_count, 9)

        updated_positions = [
            move["position"] for move in self.match.moves if move["player"] == next_player
        ]
        self.assertEqual(len(updated_positions), len(existing_positions))
        self.assertEqual(updated_positions[-1], earliest_same_position)
        self.assertNotIn(earliest_same_position, updated_positions[:-1])

    def test_evaluate_winner_detects_line(self):
        """Detect a winner when three marks align."""
        apply_move(self.match, "p1", 0)
        apply_move(self.match, "p2", 3)
        apply_move(self.match, "p1", 1)
        apply_move(self.match, "p2", 4)
        apply_move(self.match, "p1", 2)
        symbol = evaluate_winner(self.match)
        self.assertEqual(symbol, "〇")


if __name__ == "__main__":
    unittest.main()
