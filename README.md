Python practice project for Slot machine

🎰 Python Console Slot Machine
A modular, text-based slot machine game built with Python. This project simulates a 3x3 slot grid with weighted symbol frequencies and custom payout values.

🚀 How It Works
The game uses a "Pool & Strip" logic to determine results:

Symbol Generation: A pool of symbols is created based on the Symbol_count dictionary. rarer symbols (like 'A') appear less frequently than common ones (like 'D').

Column Creation: For each spin, the program randomly selects symbols from the pool and removes them to ensure no duplicates within a single column (simulating a physical reel).

Win Calculation: The program checks the horizontal lines the user bet on. If all symbols in a line match, the user wins a multiplier of their bet based on the Symbol_value.

🕹️ Features
Customizable Betting: Set your own MAX_BET and MIN_BET constants.

Balance System: Deposit initial funds and track your total balance as you play.

Weighted Probabilities: | Symbol | Count | Multiplier | | :--- | :--- | :--- | | A | 2 | 5x | | B | 4 | 4x | | C | 6 | 3x | | D | 8 | 2x |

📂 Code Structure
The project is broken down into functional components for better maintainability:

get_slot_machine_spin(): Handles the RNG logic for generating the 3x3 grid.

check_winings(): Logic to iterate through rows and identify matching symbols.

print_slot_machines(): Formats the internal list data into a visual "reel" look.

main(): Controls the game loop and user interaction.
