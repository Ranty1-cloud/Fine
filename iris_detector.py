"""
Visionary Access Control - Iris Detection Module
Handles iris detection, extraction, and recognition using OpenCV and Mediapipe
"""

import cv2
import numpy as np
import mediapipe as mp
from skimage.metrics import structural_similarity as ssim
from skimage.filters import gabor
import config


class IrisDetector:
    """
    Iris detection and recognition system using Mediapipe Face Mesh
    """
    
    def __init__(self):
        """Initialize the iris detector with Mediapipe Face Mesh"""
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=config.MEDIAPIPE_MAX_FACES,
            refine_landmarks=True,
            min_detection_confidence=config.MEDIAPIPE_MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MEDIAPIPE_MIN_TRACKING_CONFIDENCE
        )
        
        # Load registered iris if exists
        self.registered_iris = None
        self.registered_features = None
        self.load_registered_iris()
        
        # Eye landmark indices for Mediapipe Face Mesh
        # Left eye iris landmarks: 468, 469, 470, 471, 472
        # Right eye iris landmarks: 473, 474, 475, 476, 477
        self.LEFT_IRIS = [469, 470, 471, 472]
        self.RIGHT_IRIS = [474, 475, 476, 477]
        
        # Eye contour landmarks
        self.LEFT_EYE = [33, 160, 158, 133, 153, 144]
        self.RIGHT_EYE = [362, 385, 387, 263, 373, 380]
    
    def load_registered_iris(self):
        """Load the registered iris image from disk"""
        try:
            self.registered_iris = cv2.imread(config.REGISTERED_IRIS_PATH, cv2.IMREAD_GRAYSCALE)
            if self.registered_iris is not None:
                # Resize to standard size
                self.registered_iris = cv2.resize(
                    self.registered_iris, 
                    (config.IRIS_REGION_SIZE, config.IRIS_REGION_SIZE)
                )
                # Extract features
                self.registered_features = self.extract_iris_features(self.registered_iris)
                print(f"✓ Registered iris loaded from {config.REGISTERED_IRIS_PATH}")
            else:
                print(f"⚠ No registered iris found at {config.REGISTERED_IRIS_PATH}")
        except Exception as e:
            print(f"⚠ Error loading registered iris: {e}")
    
    def detect_face_landmarks(self, frame):
        """
        Detect facial landmarks using Mediapipe Face Mesh
        
        Args:
            frame: Input BGR image
            
        Returns:
            landmarks: Detected facial landmarks or None
        """
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        results = self.face_mesh.process(rgb_frame)
        
        if results.multi_face_landmarks:
            return results.multi_face_landmarks[0]
        return None
    
    def extract_iris_region(self, frame, landmarks, eye='right'):
        """
        Extract iris region from the frame
        
        Args:
            frame: Input BGR image
            landmarks: Mediapipe face landmarks
            eye: 'left' or 'right'
            
        Returns:
            iris_region: Extracted iris image
            center: Center coordinates of iris
            radius: Radius of iris
        """
        h, w = frame.shape[:2]
        
        # Select iris landmarks
        iris_landmarks = self.RIGHT_IRIS if eye == 'right' else self.LEFT_IRIS
        
        # Get iris center
        iris_points = []
        for idx in iris_landmarks:
            landmark = landmarks.landmark[idx]
            x = int(landmark.x * w)
            y = int(landmark.y * h)
            iris_points.append((x, y))
        
        # Calculate center and radius
        iris_points = np.array(iris_points)
        center_x = int(np.mean(iris_points[:, 0]))
        center_y = int(np.mean(iris_points[:, 1]))
        center = (center_x, center_y)
        
        # Calculate radius (distance from center to iris points)
        distances = np.sqrt((iris_points[:, 0] - center_x)**2 + 
                          (iris_points[:, 1] - center_y)**2)
        radius = int(np.mean(distances) * 2.5)  # Scale up for better iris capture
        
        # Extract region around iris
        x1 = max(0, center_x - radius)
        y1 = max(0, center_y - radius)
        x2 = min(w, center_x + radius)
        y2 = min(h, center_y + radius)
        
        iris_region = frame[y1:y2, x1:x2]
        
        # Resize to standard size
        if iris_region.size > 0:
            iris_region = cv2.resize(
                iris_region, 
                (config.IRIS_REGION_SIZE, config.IRIS_REGION_SIZE)
            )
        
        return iris_region, center, radius
    
    def extract_iris_features(self, iris_image):
        """
        Extract iris features using Gabor filters
        
        Args:
            iris_image: Grayscale iris image
            
        Returns:
            features: Feature vector
        """
        if iris_image is None or iris_image.size == 0:
            return None
        
        # Ensure grayscale
        if len(iris_image.shape) == 3:
            iris_image = cv2.cvtColor(iris_image, cv2.COLOR_BGR2GRAY)
        
        # Normalize
        iris_image = iris_image.astype(np.float64) / 255.0
        
        # Apply Gabor filters at different frequencies and orientations
        features = []
        frequencies = [0.1, 0.2, 0.3]
        orientations = [0, np.pi/4, np.pi/2, 3*np.pi/4]
        
        for freq in frequencies:
            for theta in orientations:
                filt_real, filt_imag = gabor(iris_image, frequency=freq, theta=theta)
                features.append(np.mean(filt_real))
                features.append(np.std(filt_real))
                features.append(np.mean(filt_imag))
                features.append(np.std(filt_imag))
        
        return np.array(features)
    
    def compare_iris(self, captured_iris):
        """
        Compare captured iris with registered iris
        
        Args:
            captured_iris: Captured iris image
            
        Returns:
            similarity: Similarity score (0.0 to 1.0)
            is_match: Boolean indicating if iris matches
        """
        if self.registered_iris is None or captured_iris is None:
            return 0.0, False
        
        if captured_iris.size == 0:
            return 0.0, False
        
        # Convert to grayscale if needed
        if len(captured_iris.shape) == 3:
            captured_gray = cv2.cvtColor(captured_iris, cv2.COLOR_BGR2GRAY)
        else:
            captured_gray = captured_iris
        
        # Resize to match registered iris
        captured_gray = cv2.resize(
            captured_gray, 
            (config.IRIS_REGION_SIZE, config.IRIS_REGION_SIZE)
        )
        
        # Method 1: Structural Similarity Index (SSIM)
        similarity_ssim = ssim(self.registered_iris, captured_gray)
        
        # Method 2: Feature-based comparison
        captured_features = self.extract_iris_features(captured_gray)
        
        if self.registered_features is not None and captured_features is not None:
            # Normalize features
            reg_norm = self.registered_features / (np.linalg.norm(self.registered_features) + 1e-7)
            cap_norm = captured_features / (np.linalg.norm(captured_features) + 1e-7)
            
            # Cosine similarity
            similarity_features = np.dot(reg_norm, cap_norm)
            
            # Combine both similarities
            similarity = (similarity_ssim * 0.6 + similarity_features * 0.4)
        else:
            similarity = similarity_ssim
        
        # Check if similarity exceeds threshold
        is_match = similarity >= config.IRIS_SIMILARITY_THRESHOLD
        
        return similarity, is_match
    
    def draw_iris_overlay(self, frame, landmarks):
        """
        Draw futuristic iris detection overlay on frame
        
        Args:
            frame: Input BGR image
            landmarks: Mediapipe face landmarks
            
        Returns:
            frame: Frame with overlay
        """
        h, w = frame.shape[:2]
        
        # Draw both eyes
        for eye, iris_landmarks in [('right', self.RIGHT_IRIS), ('left', self.LEFT_IRIS)]:
            # Get iris points
            iris_points = []
            for idx in iris_landmarks:
                landmark = landmarks.landmark[idx]
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                iris_points.append((x, y))
            
            # Calculate center and radius
            iris_points = np.array(iris_points)
            center_x = int(np.mean(iris_points[:, 0]))
            center_y = int(np.mean(iris_points[:, 1]))
            center = (center_x, center_y)
            
            distances = np.sqrt((iris_points[:, 0] - center_x)**2 + 
                              (iris_points[:, 1] - center_y)**2)
            radius = int(np.mean(distances) * 2.5)
            
            # Draw glowing circles
            for i in range(3):
                thickness = 2 - i
                color_intensity = 255 - (i * 60)
                cv2.circle(
                    frame, 
                    center, 
                    radius + (i * 5), 
                    (color_intensity, 255, 255),  # Cyan
                    thickness
                )
            
            # Draw crosshair
            cv2.line(frame, (center[0] - 10, center[1]), (center[0] + 10, center[1]), 
                    (0, 255, 255), 1)
            cv2.line(frame, (center[0], center[1] - 10), (center[0], center[1] + 10), 
                    (0, 255, 255), 1)
        
        return frame
    
    def process_frame(self, frame):
        """
        Process a single frame for iris detection and recognition
        
        Args:
            frame: Input BGR image
            
        Returns:
            processed_frame: Frame with overlays
            iris_detected: Boolean indicating if iris was detected
            iris_match: Similarity score if comparison was performed
            is_verified: Boolean indicating if iris is verified
        """
        iris_detected = False
        iris_match = 0.0
        is_verified = False
        
        # Detect face landmarks
        landmarks = self.detect_face_landmarks(frame)
        
        if landmarks:
            iris_detected = True
            
            # Draw overlay
            frame = self.draw_iris_overlay(frame, landmarks)
            
            # Extract iris region (using right eye)
            iris_region, center, radius = self.extract_iris_region(frame, landmarks, 'right')
            
            # Compare with registered iris
            if self.registered_iris is not None and iris_region.size > 0:
                iris_match, is_verified = self.compare_iris(iris_region)
        
        return frame, iris_detected, iris_match, is_verified
    
    def save_iris_sample(self, frame, output_path):
        """
        Save captured iris sample to disk
        
        Args:
            frame: Input BGR image
            output_path: Path to save the iris image
            
        Returns:
            success: Boolean indicating if save was successful
        """
        landmarks = self.detect_face_landmarks(frame)
        
        if landmarks:
            iris_region, _, _ = self.extract_iris_region(frame, landmarks, 'right')
            
            if iris_region.size > 0:
                # Convert to grayscale
                if len(iris_region.shape) == 3:
                    iris_gray = cv2.cvtColor(iris_region, cv2.COLOR_BGR2GRAY)
                else:
                    iris_gray = iris_region
                
                cv2.imwrite(output_path, iris_gray)
                print(f"✓ Iris sample saved to {output_path}")
                return True
        
        return False
    
    def __del__(self):
        """Cleanup resources"""
        if hasattr(self, 'face_mesh'):
            self.face_mesh.close()
