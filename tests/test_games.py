import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import call, patch

from computer_guessing_game import computer_guess_number
from user_guessing_game import guess_number


class GuessingGames(unittest.TestCase):
    def test_invalid_entries_do_not_count(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["x", "4", "2", "q"]), \
                patch("random.randint", return_value=2), redirect_stdout(output):
            guess_number()
        self.assertIn("Game Count: 1", output.getvalue())
        self.assertIn("Your wins: 1", output.getvalue())

    def test_feedback_narrows_range(self):
        with patch("builtins.input", side_effect=["", "l", "h", "c", "q"]), \
                patch("random.randint", side_effect=[20, 80, 50]) as draw, \
                redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
            computer_guess_number()
        self.assertEqual(draw.call_args_list, [call(1, 100), call(21, 100), call(21, 79)])
