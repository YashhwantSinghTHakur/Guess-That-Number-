# Guess That Number

Two terminal games explore input validation, random choices and narrowing a search range. Run them from the repository root with Python 3 in a UTF-8 terminal. Both use only the standard library.

## Play

- **Guess the computer's number** — run `python user_guessing_game.py`. Enter 1, 2 or 3. Each valid round updates the score. Choose Y to play again or Q to quit.
- **Let the computer guess** — run `python computer_guessing_game.py`. Think of a number from 1 through 100. Enter L when the guess is too low, H when too high and C when correct.

## Design and checks

Each script owns its input loop and round state. The first compares a guess with a random draw. The second updates the lower or upper bound based on feedback.

Run `python -m unittest discover -s tests -v`. The tests supply deterministic input and random draws without an interactive terminal.

## Next steps

Separate game rules from prompts, replace recursive replay with an outer loop and compare randomized guesses with a midpoint strategy. See [LICENSE](LICENSE) for reuse terms.
