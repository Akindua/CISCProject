# CISC 121: Interactive Algorithm Visualizer  
Demo Video: https://drive.google.com/file/d/1oBvlxM1ifb734lE384ZkqNzoIFchCJ2O/edit 

## Project Overview 
This application is an interactive learning simulator designed to help students visualize how classic computer science algorithms operate under the hood. It provides step-by-step graphical feedback for sorting algorithms (Bubble Sort, Selection Sort) and searching algorithms (Binary Search). 
## Features
- **Interactive Algorithm Suite:** Visualize **Bubble Sort**, **Selection Sort**, and **Binary Search** step-by-step.
- **Flexible Data Inputs:** Generate random arrays of customizable sizes or test edge cases with your own comma-separated list of integers.
- **Real-Time Controls:** Adjust animation delay speed dynamically, choose a search target for Binary Search, and trigger simulations on demand.
- **Color-Coded Visual Feedback:**
  - **Sky Blue:** Active/unsorted elements in the current search or sort range
  - **Crimson / Orange / Gold:** Elements actively being compared, swapped, or tracked as the current minimum/midpoint
  - **Medium Sea Green:** Elements confirmed in their final sorted position (or the found target)
- **Built-In Learning Aids:** Side-by-side time and space complexity reference ($O(n^2)$, $O(\log n)$, $O(1)$) alongside expandable pseudocode for every algorithm.
## Reflection
### Lessons Learned
While developing this project, I gained a deeper understanding of how rendering states work dynamically inside web applications using Streamlit. Managing state for list copies  and synchronizing Matplotlib figures with loop iterations required careful thought regarding execution flow.
### Opportunities
In future iterations, I would love to add Merge Sort and Quick Sort with recursive tree visualizations, as well as an audio toggle to play sound effects on comparisons.
### Wins
I am most proud of successfully integrating real-time visual feedback and color-coded tracking into a clean, intuitive graphical interface that makes abstract algorithmic concepts easy to understand at a glance.
## Installation & Setup Instructions 
1. Ensure Python 3 is installed on your system. 
2. Clone or download this repository. 
3. Open your terminal/command prompt inside the project folder and install dependencies:
   ```bash
   pip install streamlit matplotlib
6. Run the application:
   ```bash
   streamlit run app.py
