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
        sequence = [0, 1, 2, 3, 4, 5, 6, 7]
        for index, position in enumerate(sequence):
            player_id = "p1" if index % 2 == 0 else "p2"
            self.assertTrue(apply_move(self.match, player_id, position))

        self.assertTrue(apply_move(self.match, "p1", 8))

        # The newest move should remain, but the player's oldest prior mark should vanish.
        self.assertEqual(self.match.board[8], "〇")
        self.assertIsNone(self.match.board[0])

        counts = sum(cell is not None for cell in self.match.board)
        self.assertEqual(counts, 8)

        positions_for_p1 = [move["position"] for move in self.match.moves if move["player"] == "p1"]
        self.assertNotIn(0, positions_for_p1)
        self.assertIn(8, positions_for_p1)

        # The next player should see an empty space available for their move.
        self.assertEqual(self.match.turn, "p2")

    def test_board_recycles_marks_each_time_it_fills(self):
        """After every full board, the mover's oldest prior mark should disappear."""
        open_slots = []
        sequence = [0, 1, 2, 3, 4, 5, 6, 7, 8]

        # First time the board fills, p1 should lose their earliest mark.
        for index, position in enumerate(sequence):
            player_id = "p1" if index % 2 == 0 else "p2"
            self.assertTrue(apply_move(self.match, player_id, position))

        open_slots.append(self.match.board.index(None))
        self.assertEqual(self.match.turn, "p2")

        # p2 now fills the board and should have their earliest prior mark removed.
        self.assertTrue(apply_move(self.match, "p2", open_slots[-1]))
        open_slots.append(self.match.board.index(None))
        self.assertEqual(self.match.turn, "p1")

        # Fill the grid one more time to ensure recycling continues to work.
        self.assertTrue(apply_move(self.match, "p1", open_slots[-1]))

        # There must always be exactly one empty cell available after the removal.
        empty_count = sum(cell is None for cell in self.match.board)
        self.assertEqual(empty_count, 1)

        # Each stored move should correspond to an occupied cell.
        active_positions = {move["position"] for move in self.match.moves}
        expected_positions = {idx for idx, cell in enumerate(self.match.board) if cell is not None}
        self.assertSetEqual(active_positions, expected_positions)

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
