
# Python Assignment: Image Processing and Array Sorting

This repository contains two Python programs demonstrating different computational techniques: image processing with noise manipulation and hybrid sorting algorithms.

## Files Overview

### 1. `noisyPattern.py`
A comprehensive image processing program that demonstrates:
- **Pattern Generation**: Creates vertical line patterns on an 80x80 pixel image
- **Noise Addition**: Applies random noise (5% probability) to simulate real-world image corruption
- **Noise Removal**: Implements a neighborhood-based denoising algorithm
- **Image Filtering**: Applies averaging filter for smoothing

#### Key Features:
- Uses NumPy for efficient array operations
- Matplotlib for image saving and visualization
- Saves output images: `lines.png`, `noisy_pattern.png`, `noise_removed.png`, `pattern_filt.png`

#### Algorithm Details:
- **Noise Detection**: Examines 8-pixel neighborhood around each pixel
- **Denoising Logic**: Sets pixel to white if >4 neighboring pixels are white, black otherwise
- **Averaging Filter**: Smooths image by averaging surrounding pixel values

### 2. `processArray.py`
Demonstrates a hybrid sorting algorithm combining bubble sort and selection sort techniques.

#### Key Features:
- **Random Array Generation**: Creates arrays with random numbers (0-100)
- **Hybrid Sorting**: Intelligently switches between sorting algorithms
- **Real-time Visualization**: Shows sorting progress with print statements

#### Algorithm Details:
- Uses **Selection Sort** to find minimum elements
- Uses **Bubble Sort** when elements are out of order
- Combines both techniques for potentially improved performance

## Dependencies

The project uses the following Python packages (defined in `pyproject.toml`):
- `numpy ^1.22.2` - Numerical computing
- `matplotlib ^3.5.1` - Plotting and image handling

## Running the Programs

### Image Processing Demo:
```bash
python noisyPattern.py
```
This will generate and save four images showing the progression from clean pattern to noisy to filtered.

### Array Sorting Demo:
```bash
python processArray.py
```
This will demonstrate the hybrid sorting algorithm on a predefined array.

## Output Files

### Generated Images:
- `lines.png` - Original vertical line pattern
- `noisy_pattern.png` - Pattern with added noise
- `noise_removed.png` - Denoised image
- `pattern_filt.png` - Final filtered/smoothed image

## Technical Implementation

### Image Processing Pipeline:
1. **Initialize**: Create 80x80 white canvas
2. **Pattern**: Add black vertical stripes at columns 0-16, 32-48, 64-80
3. **Noise**: Randomly flip 5% of pixels to white
4. **Denoise**: Apply neighborhood-based filtering
5. **Smooth**: Apply averaging filter

### Sorting Algorithm:
1. **Selection Phase**: Find minimum element in unsorted portion
2. **Bubble Phase**: Swap adjacent out-of-order elements
3. **Hybrid Logic**: Combine both approaches for efficiency
4. **Termination**: Continue until no swaps needed

## Project Structure
```
├── noisyPattern.py     # Image processing implementation
├── processArray.py     # Hybrid sorting algorithm
├── pyproject.toml      # Project dependencies
├── *.png              # Generated image outputs
└── README.md          # This documentation
```

## Educational Goals

This assignment demonstrates:
- **Algorithm Design**: Multiple approaches to solving computational problems
- **Data Structures**: Working with 2D arrays (images) and 1D arrays (sorting)
- **Optimization**: Hybrid approaches combining different techniques
- **Visualization**: Converting algorithmic results to visual outputs
- **Scientific Computing**: Using NumPy and Matplotlib for data processing

## Notes

- The image processing uses grayscale values (0=black, 255=white)
- The sorting algorithm provides step-by-step output for educational purposes
- Both programs demonstrate practical applications of computational thinking
