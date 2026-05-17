# Wordle Solver (Information Theory) 🟩🟨⬛

A Python-based Wordle solver that utilizes Information Theory and Entropy to dynamically calculate the most optimal guesses and solve the game efficiently.

## 🚀 How It Works
The solver evaluates every possible guess by calculating its Expected Information Gain. It simulates the outcome of each guess against all remaining possible target words, groups them by the resulting color pattern, and calculates the entropy using the following formula:

H(Y) = \sum p(y) \cdot \log_2\left(\frac{1}{p(y)}\right)

Where p(y) is the probability of a specific color pattern y occurring. 

By maximizing the entropy, the script suggests the word that eliminates the most uncertainty. To optimize performance in the first round, the script defaults to the statistically optimal starting word: **soare**.

## 📁 Project Structure
* `main.py`: The core script containing the entropy logic, color scoring, and the interactive game loop.
* `dictionary_5_letter.json`: A comprehensive dataset of all valid 5-letter Wordle guesses.
* `targets_5_letter.json`: The curated list of potential target answers.

## 🛠️ Usage
1. Clone this repository to your local machine.
2. Ensure both `.json` files are in the same directory as `main.py`.
3. The script will output the prior entropy, expected information gain, and recommend the `BEST` word to play.
4. Play the suggested word in Wordle.
5. Provide the script with your played word and the color feedback pattern you received.
   * **Format:** Use `r` for gray, `y` for yellow, and `g` for green (e.g., if you played `soare` and got gray, yellow, gray, green, gray, you would input `ryrgr`).
6. The solver will update its search space and recommend the next optimal guess until the puzzle is solved!
7. Run the script via your terminal:
   ```bash
   python main.py

## 👥 Authors & Contributors
This project was developed collaboratively by:

* **Badr Ashraf** (Boda) - [@BadrAshraf20](https://github.com/BadrAshraf20)
* **Amr Ahmed** - [@AmrAhmed292](https://github.com/AmrAhmed292)

*Computer and Systems Engineering Students at Alexandria University.*