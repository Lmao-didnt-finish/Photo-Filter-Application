import cv2
import numpy as np

class PhotoFilterApp:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise Exception("Could not open webcam")
            
        # Filter states
        self.current_filter = "normal"  # normal, box_blur, gaussian_blur, sharpen, sobel, canny
        self.show_controls = True
        
        # Filter parameters with defaults
        self.params = {
            'box_ksize': 5,
            'gaussian_ksize': 5,
            'gaussian_sigma': 1.0,
            'canny_thresh1': 80,
            'canny_thresh2': 150,
            'sobel_ksize': 3
        }
        
        # Create window and trackbars
        cv2.namedWindow('Photo Filter App')
        self.create_trackbars()
        
    def create_trackbars(self):
        # Remove existing trackbars
        cv2.destroyWindow('Photo Filter App')
        cv2.namedWindow('Photo Filter App')
        
        # Add trackbars based on current filter
        if self.current_filter == 'box_blur':
            cv2.createTrackbar('Kernel Size', 'Photo Filter App', 5, 20, lambda x: None)
            cv2.setTrackbarMin('Kernel Size', 'Photo Filter App', 1)
            cv2.setTrackbarPos('Kernel Size', 'Photo Filter App', self.params['box_ksize'])
            
        elif self.current_filter == 'gaussian_blur':
            cv2.createTrackbar('Kernel Size', 'Photo Filter App', 5, 31, lambda x: None)
            cv2.createTrackbar('Sigma', 'Photo Filter App', 10, 100, lambda x: None)
            cv2.setTrackbarMin('Kernel Size', 'Photo Filter App', 1)
            cv2.setTrackbarPos('Kernel Size', 'Photo Filter App', self.params['gaussian_ksize'])
            cv2.setTrackbarPos('Sigma', 'Photo Filter App', int(self.params['gaussian_sigma'] * 10))
            
        elif self.current_filter == 'sobel':
            cv2.createTrackbar('Kernel Size', 'Photo Filter App', 3, 7, lambda x: None)
            cv2.setTrackbarMin('Kernel Size', 'Photo Filter App', 1)
            cv2.setTrackbarPos('Kernel Size', 'Photo Filter App', self.params['sobel_ksize'])
            
        elif self.current_filter == 'canny':
            cv2.createTrackbar('Threshold 1', 'Photo Filter App', 80, 500, lambda x: None)
            cv2.createTrackbar('Threshold 2', 'Photo Filter App', 150, 500, lambda x: None)
            cv2.setTrackbarPos('Threshold 1', 'Photo Filter App', self.params['canny_thresh1'])
            cv2.setTrackbarPos('Threshold 2', 'Photo Filter App', self.params['canny_thresh2'])
            
    
    def update_params(self):
        if self.current_filter == 'box_blur':
            ksize = cv2.getTrackbarPos('Kernel Size', 'Photo Filter App')
            self.params['box_ksize'] = ksize if ksize % 2 == 1 else ksize + 1
            
        elif self.current_filter == 'gaussian_blur':
            ksize = cv2.getTrackbarPos('Kernel Size', 'Photo Filter App')
            sigma = cv2.getTrackbarPos('Sigma', 'Photo Filter App') / 10.0
            self.params['gaussian_ksize'] = ksize if ksize % 2 == 1 else ksize + 1
            self.params['gaussian_sigma'] = max(0.1, sigma)
            
        elif self.current_filter == 'sobel':
            ksize = cv2.getTrackbarPos('Kernel Size', 'Photo Filter App')
            self.params['sobel_ksize'] = ksize if ksize % 2 == 1 else ksize + 1
            
        elif self.current_filter == 'canny':
            self.params['canny_thresh1'] = cv2.getTrackbarPos('Threshold 1', 'Photo Filter App')
            self.params['canny_thresh2'] = cv2.getTrackbarPos('Threshold 2', 'Photo Filter App')
            
    
    def apply_box_blur(self, frame):
        ksize = self.params['box_ksize']
        kernel = np.ones((ksize, ksize), np.float32) / (ksize * ksize)
        return cv2.filter2D(frame, -1, kernel)
    
    def apply_gaussian_blur(self, frame):
        ksize = self.params['gaussian_ksize']
        sigma = self.params['gaussian_sigma']
        return cv2.GaussianBlur(frame, (ksize, ksize), sigma)
    
    def apply_sharpen(self, frame):
        kernel = np.array([[-1,-1,-1],
                          [-1, 9,-1],
                          [-1,-1,-1]])
        return cv2.filter2D(frame, -1, kernel)
    
    def apply_sobel(self, frame):
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        ksize = self.params['sobel_ksize']
        
        # Calculate gradients in x and y directions
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=ksize)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=ksize)
        
        # Combine the gradients using OpenCV's magnitude function (faster)
        sobel = cv2.magnitude(sobelx, sobely)
        
        # Normalize using OpenCV's normalize (much faster)
        sobel = cv2.normalize(sobel, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
        
        # Convert back to BGR for display
        return cv2.cvtColor(sobel, cv2.COLOR_GRAY2BGR)
    
    def apply_canny(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 
                         self.params['canny_thresh1'], 
                         self.params['canny_thresh2'])
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    def get_controls_text(self):
        text = [
            "CONTROLS:",
            "1 - Normal View",
            "2 - Box Blur",
            "3 - Gaussian Blur",
            "4 - Sharpen",
            "5 - Sobel Edge",
            "6 - Canny Edge",
            "H - Toggle Controls",
            "Q - Quit"
        ]
        return text
    
    def run(self):
        print("Starting Photo Filter Application...")
        print("Press 'H' to toggle controls help")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Error: Can't receive frame. Exiting...")
                break
            
            # Update parameters from trackbars BEFORE applying filters
            self.update_params()
            
            # Apply current filter
            if self.current_filter == 'box_blur':
                result = self.apply_box_blur(frame)
            elif self.current_filter == 'gaussian_blur':
                result = self.apply_gaussian_blur(frame)
            elif self.current_filter == 'sharpen':
                result = self.apply_sharpen(frame)
            elif self.current_filter == 'sobel':
                result = self.apply_sobel(frame)
            elif self.current_filter == 'canny':
                result = self.apply_canny(frame)
            else:  # normal
                result = frame.copy()
            
            # Display controls overlay
            if self.show_controls:
                y0 = 30
                for i, line in enumerate(self.get_controls_text()):
                    y = y0 + i * 25
                    cv2.putText(result, line, (10, y), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Display current filter and parameters
            cv2.putText(result, f"Filter: {self.current_filter.upper()}", 
                       (10, result.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Show the result
            cv2.imshow('Photo Filter App', result)
            
            # Handle key presses with reduced wait time for better responsiveness
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('h'):
                self.show_controls = not self.show_controls
            elif key == ord('1'):
                self.current_filter = 'normal'
                self.create_trackbars()
            elif key == ord('2'):
                self.current_filter = 'box_blur'
                self.create_trackbars()
            elif key == ord('3'):
                self.current_filter = 'gaussian_blur'
                self.create_trackbars()
            elif key == ord('4'):
                self.current_filter = 'sharpen'
                self.create_trackbars()
            elif key == ord('5'):
                self.current_filter = 'sobel'
                self.create_trackbars()
            elif key == ord('6'):
                self.current_filter = 'canny'
                self.create_trackbars()
        
        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        app = PhotoFilterApp()
        app.run()
    except Exception as e:
        print(f"Error: {e}")
        if 'app' in locals():
            app.cap.release()
        cv2.destroyAllWindows()
