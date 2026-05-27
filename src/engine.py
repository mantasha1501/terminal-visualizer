import os
import time

def clear_screen():
    # Clears the terminal screen for Windows, Mac, or Linux cleanly
    os.system('cls' if os.name == 'nt' else 'clear')

def render_frame(array, highlights=None, delay=0.1):
    """
    Draws the array in the terminal as horizontal bars.
    highlights: A dictionary of indices to color, e.g., {3: 'compare', 4: 'swap'}
    """
    if highlights is None:
        highlights = {}

    clear_screen()
    print("==========================")
    print("    Sorting Visualizer    ")
    print("==========================\n")

    # Standard ANSI escape codes for terminal coloring
    BLUE = '\033[94m'
    RED = '\033[91m'    # Indicates elements being swapped
    YELLOW = '\033[93m' # Indicates elements being compared
    RESET = '\033[0m'

    for index, value in enumerate(array):
        # Represent the numeric value as a row of block characters
        bar = "■" * value
        
        # Determine the color based on the algorithm's state
        if index in highlights:
            if highlights[index] == 'swap':
                color = RED
            elif highlights[index] == 'compare':
                color = YELLOW
        else:
            color = BLUE

        # Print the bar format padded to keep alignment steady
        print(f"{color}{bar:<20} [{value}]{RESET}")

    print("\n==========================")
    time.sleep(delay)