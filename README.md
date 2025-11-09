# Real-Time Photo Filter Application

A real-time webcam filter application built with Python and OpenCV that allows users to apply various image processing filters with adjustable parameters through an interactive GUI.

![Photo Filter App](screenshot.png)

## Features

### Implemented Filters

1. **Normal View** - Original webcam feed without any filters
2. **Box Blur** - Averaging blur with adjustable kernel size (1-20)
3. **Gaussian Blur** - Smooth blur with adjustable kernel size (1-31) and sigma (0.1-10.0)
4. **Sharpen** - Enhances edges and details in the image
5. **Sobel Edge Detection** - Detects edges using gradient calculation with adjustable kernel size (1-7)
6. **Canny Edge Detection** - Advanced edge detection with adjustable thresholds (0-500)

### Interactive Controls

- **Real-time trackbars** for adjusting filter parameters
- **Keyboard shortcuts** for quick filter switching
- **On-screen help overlay** showing available controls
- **Live preview** of all parameter changes

## Setup/Installation Instructions

### Prerequisites

- Python 3.7 or higher
- Webcam/camera device

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd /path/to/windsurf-project-2
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```

4. **Install required dependencies**
   ```bash
   pip install opencv-python numpy
   ```

   Or if you have a requirements.txt:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Application

1. **Ensure your virtual environment is activated**
   ```bash
   source .venv/bin/activate  # macOS/Linux
   # or
   .venv\Scripts\activate  # Windows
   ```

2. **Run the application**
   ```bash
   python photo_filter_app.py
   ```

3. **Grant camera permissions** when prompted (first run only)

4. **Use the application**
   - Press number keys (1-6) to switch between filters
   - Adjust trackbars to modify filter parameters in real-time
   - Press 'H' to toggle the help overlay
   - Press 'Q' to quit the application

## Keyboard Controls

| Key | Action |
|-----|--------|
| `1` | Normal View (no filter) |
| `2` | Box Blur |
| `3` | Gaussian Blur |
| `4` | Sharpen |
| `5` | Sobel Edge Detection |
| `6` | Canny Edge Detection |
| `H` | Toggle controls help overlay |
| `Q` | Quit application |

## Filter Parameters

### Box Blur
- **Kernel Size**: Controls the blur intensity (1-20, odd numbers)

### Gaussian Blur
- **Kernel Size**: Controls the blur area (1-31, odd numbers)
- **Sigma**: Controls the blur smoothness (0.1-10.0)

### Sobel Edge Detection
- **Kernel Size**: Controls edge detection sensitivity (1-7, odd numbers)

### Canny Edge Detection
- **Threshold 1**: Lower threshold for edge detection (0-500)
- **Threshold 2**: Upper threshold for edge detection (0-500)

## Technical Details

### Architecture
- **Object-oriented design** with a `PhotoFilterApp` class
- **Modular filter functions** for easy extension
- **Efficient parameter caching** for responsive performance
- **OpenCV-optimized operations** for real-time processing

### Key Technologies
- **OpenCV (cv2)**: Computer vision and image processing
- **NumPy**: Numerical operations and array handling
- **Python 3**: Core programming language

### Performance Optimizations
- Uses OpenCV's optimized C++ implementations
- Caches filter parameters to avoid redundant trackbar queries
- Updates parameters before applying filters for immediate feedback
- Efficient gradient calculations using `cv2.magnitude()` and `cv2.normalize()`

## Project Structure

```
windsurf-project-2/
├── photo_filter_app.py    # Main application file
├── README.md              # This file
├── requirements.txt       # Python dependencies (optional)
└── .venv/                 # Virtual environment (created during setup)
```

## Troubleshooting

### Camera Not Opening
- **macOS**: Grant camera permissions in System Preferences → Security & Privacy → Camera
- **Windows**: Check camera permissions in Settings → Privacy → Camera
- **Linux**: Ensure your user is in the `video` group

### Module Not Found Error
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install opencv-python numpy`

### Slow Performance
- Close other applications using the camera
- Reduce video resolution if possible
- Use simpler filters (Normal, Sharpen) for better performance

## Future Enhancements

Potential features to add:
- [ ] Save filtered images/videos
- [ ] Load images from files
- [ ] Additional filters (sepia, vintage, cartoon effect)
- [ ] Filter presets and favorites
- [ ] Adjustable video resolution
- [ ] Multi-camera support

## Reflection on Using Windsurf/Cursor

### Development Experience

Working with Windsurf/Cursor AI assistant significantly accelerated the development process of this real-time photo filter application. Here are some key observations:

#### Strengths
- **Rapid Prototyping**: The AI helped quickly scaffold the initial application structure and implement basic filters
- **Problem Solving**: When encountering issues (like the Sobel filter parameter validation), the AI provided multiple approaches to debug and fix problems
- **Code Optimization**: Received helpful suggestions for performance improvements, such as replacing NumPy operations with optimized OpenCV functions
- **Documentation**: Generated comprehensive code comments and this README efficiently

#### Challenges
- **Iterative Debugging**: Some issues (particularly with trackbar parameter handling) required multiple iterations to resolve correctly
- **Context Management**: Occasionally needed to remind the AI about previous decisions or constraints
- **Edge Cases**: Had to manually verify that edge cases were properly handled, especially with parameter validation

#### Best Practices Learned
1. **Clear Communication**: Providing specific, detailed requirements led to better results
2. **Incremental Development**: Building features one at a time made debugging easier
3. **Code Review**: Always reviewing and testing AI-generated code before integration
4. **Iterative Refinement**: Being willing to iterate and refine solutions improved the final product

#### Overall Assessment
Windsurf/Cursor proved to be an excellent pair programming partner, especially for:
- Boilerplate code generation
- Implementing standard algorithms (filters, edge detection)
- Debugging and optimization suggestions
- Documentation and explanation

The combination of AI assistance and human oversight resulted in a functional, well-structured application developed in a fraction of the time traditional development would require.

## License

This project is open source and available for educational purposes.

## Author

Created as a learning project to explore real-time image processing with OpenCV and Python.

---

**Note**: Make sure your webcam is properly connected and you have granted the necessary permissions before running the application.
