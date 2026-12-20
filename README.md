# Pocket Calculator

Open [index.html](index.html) locally in a browser after downloading the repository. No installation or server is needed.

## Browser controls

- Use the keypad or type numbers and `+ - * /`. Enter calculates, Backspace deletes a digit, and Escape clears the current calculation.
- Operations run from left to right. For example, 2 + 3 × 4 gives 20. The % key divides the displayed number by 100.
- **M+** adds the displayed value to memory. **M−** subtracts it. **MR** recalls the balance and **MC** clears it. An M on the display indicates a nonzero balance.
- Open **History** and select a result to reuse it, including as the second number in a calculation. AC leaves memory and history intact. Reloading clears both.

The browser rounds results to 12 significant digits and keeps up to 20 calculations in the current tab.

## Python calculator

Run `python3 calculator.py` in a terminal and follow the prompts. This version uses Python’s standard decimal module for the four basic operations.

## Fair Share

Open [fair-share/index.html](fair-share/index.html) locally to divide a USD bill and tip among a group. When the total cannot be split evenly, the app shows how many people pay one extra cent.
