import json
import math

# 1. Load the Data
# The dictionary contains all allowed guesses, and targets are the possible answers.
def load_data():
    try:
        with open('targets_5_letter.json', 'r') as f:
            targets = [w.lower() for w in json.load(f)]
        with open('dictionary_5_letter.json', 'r') as f:
            guesses = [w.lower() for w in json.load(f)]
        return targets, guesses
    except FileNotFoundError:
        print("Error: JSON files not found. Ensure they are in the same directory.")
        return [], []

# 2. Color Scorer (Implementing the Duplicate-letter rule)
# 0 = gray (r), 1 = yellow (y), 2 = green (g)
def get_color_feedback(guess, secret):
    result = [0] * 5
    secret_list = list(secret)
    guess_list = list(guess)

    # First pass: Mark all greens (exact matches)
    for i in range(5):
        if guess_list[i] == secret_list[i]:
            result[i] = 2
            secret_list[i] = None 
            guess_list[i] = None

    # Second pass: Mark yellows if the letter exists elsewhere in the target
    for i in range(5):
        if guess_list[i] is not None:
            if guess_list[i] in secret_list:
                result[i] = 1
                # Remove the letter from secret_list so it's not reused for another yellow
                secret_list[secret_list.index(guess_list[i])] = None
    return tuple(result)

# 3. Filtering Logic (Resolving Uncertainty)
# Removes words that don't match the feedback pattern received.
def filter_list(current_list, guess, colors):
    new_list = []
    for word in current_list:
        if get_color_feedback(guess, word) == colors:
            new_list.append(word)
    return new_list

# 4. Entropy Calculator (Information Gain calculation)
# H(Y) = sum p(y) * log2(1/p(y))
def calculate_entropy(guess, current_targets):
    patterns = {}
    total_words = len(current_targets)
    
    for secret in current_targets:
        feedback = get_color_feedback(guess, secret)
        patterns[feedback] = patterns.get(feedback, 0) + 1
        
    entropy = 0
    for count in patterns.values():
        p = count / total_words
        entropy += p * math.log2(1/p)
    return entropy

# 5. Main Game Loop (Optimized for Autograding)
def solve_wordle():
    target_list, guess_list = load_data()
    if not target_list: return
    
    current_targets = target_list
    color_map = {'r': 0, 'y': 1, 'g': 2}
    
    while len(current_targets) > 1:
        # H(W) = log2 of the size of the current search space
        prior_entropy = math.log2(len(current_targets))
        
        # Heuristic: Start with 'soare' to avoid heavy first-round computation
        if len(current_targets) == len(target_list):
            best_guess = "soare"
        else:
            # Search dictionary for the word that maximizes Information Gain
            # Optimization: If the target list is small, search only within it
            search_list = guess_list if len(current_targets) < 250 else current_targets
            best_guess = max(search_list, key=lambda w: calculate_entropy(w, current_targets))
        
        # Analysis calculations as required by the assignment
        expected_inf_gain = calculate_entropy(best_guess, current_targets)
        posterior_entropy = prior_entropy - expected_inf_gain
        
        # Print analysis for transparency
        print(f"Prior Entropy H(W): {prior_entropy:.4f} bits")
        print(f"Expected Information Gain I(W;Y): {expected_inf_gain:.4f} bits")
        print(f"Expected Posterior Entropy H(W|Y): {posterior_entropy:.4f} bits")
        
        # MANDATORY: The final recommendation line for the Autograder
        print(f"BEST={best_guess}")
        
        # Read user input: Guess word followed by the pattern (e.g., rgyrr)
        try:
            actual_word = input().lower().strip()
            pattern_str = input().lower().strip()
            if len(actual_word) != 5 or len(pattern_str) != 5:
                raise ValueError
            
            actual_colors = tuple(color_map[c] for c in pattern_str)
            # Update the candidate list based on the information gained
            current_targets = filter_list(current_targets, actual_word, actual_colors)
        except (ValueError, KeyError):
            print("Invalid input format. Use 5 letters for word and r/g/y for colors.")
            continue

    if len(current_targets) == 1:
        print(f"BEST={current_targets[0]}")

if __name__ == "__main__":
    solve_wordle()