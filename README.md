# Terminal-Based Sorting Visualizer

An interactive, modular command-line application built in Python that animates classical sorting algorithms step-by-step using live-updating ANSI escape block text sequences.

This repository demonstrates handling interface loops, state tracing, and algorithmic implementation patterns cleanly.

## Project Features
* **Live Refresh Frames:** Uses custom-rendered padding to draw horizontal block representations of variables dynamically.
* **Color Context Toggles:** Switches display highlighting depending on algorithm operations (Yellow flags standard comparisons, Red flags execution swaps).
* **Decoupled Architecture:** Clean segregation between runtime UI rendering hooks and core algorithm loop state maps.

## Quick Start

Execute the controller runtime sequence from your favorite console window:
```bash
python main.py