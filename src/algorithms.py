from src.engine import render_frame

def bubble_sort(array, delay=0.15):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Highlight the two items being compared in Yellow
            render_frame(array, highlights={j: 'compare', j+1: 'compare'}, delay=delay)
            
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                
                # Highlight the successful swap in Red
                render_frame(array, highlights={j: 'swap', j+1: 'swap'}, delay=delay)
    return array

def selection_sort(array, delay=0.15):
    n = len(array)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            # Highlight the current minimum tracking point and the active scan position
            render_frame(array, highlights={min_idx: 'compare', j: 'compare'}, delay=delay)
            if array[j] < array[min_idx]:
                min_idx = j
                
        array[i], array[min_idx] = array[min_idx], array[i]
        # Show the final index swap for this pass
        render_frame(array, highlights={i: 'swap', min_idx: 'swap'}, delay=delay)
    return array