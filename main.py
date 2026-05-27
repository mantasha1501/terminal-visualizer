import random
import time
from src.algorithms import bubble_sort, selection_sort
from src.engine import render_frame

def run_visualizer():
    # Create a list of 12 unsorted random integers ranging from 1 to 15
    sample_size = 12
    unsorted_list = [random.randint(1, 15) for _ in range(sample_size)]

    print("=========================================")
    print("    Terminal Sorting Visualizer Menu     ")
    print("=========================================\n")
    print("Choose an algorithm to watch:")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice not in ['1', '2']:
        print("Invalid option. Exiting application.")
        return

    print("\nPreparing terminal window... Animation starts in 2 seconds.")
    time.sleep(2)

    if choice == '1':
        bubble_sort(unsorted_list, delay=0.15)
    elif choice == '2':
        selection_sort(unsorted_list, delay=0.15)

    # Clear highlights and run a final complete render static frame
    render_frame(unsorted_list, highlights=None, delay=0)
    print("\nProcess finished! Array sorted successfully.")

if __name__ == "__main__":
    run_visualizer()