"""
Visionary Access Control - Fingerprint Matching Module
Handles fingerprint feature detection and matching using OpenCV
"""

import cv2
import numpy as np
import config


class FingerprintMatcher:
    """
    Fingerprint authentication system using ORB/SIFT feature matching
    """
    
    def __init__(self):
        """Initialize the fingerprint matcher"""
        self.registered_fingerprint = None
        self.registered_keypoints = None
        self.registered_descriptors = None
        
        # Initialize feature detector based on config
        if config.FINGERPRINT_ALGORITHM == 'SIFT':
            try:
                self.detector = cv2.SIFT_create()
                print("✓ Using SIFT for fingerprint detection")
            except:
                # SIFT might not be available in some OpenCV builds
                print("⚠ SIFT not available, falling back to ORB")
                self.detector = cv2.ORB_create(
                    nfeatures=config.ORB_NUM_FEATURES,
                    scaleFactor=config.ORB_SCALE_FACTOR,
                    nlevels=config.ORB_NUM_LEVELS
                )
        else:
            self.detector = cv2.ORB_create(
                nfeatures=config.ORB_NUM_FEATURES,
                scaleFactor=config.ORB_SCALE_FACTOR,
                nlevels=config.ORB_NUM_LEVELS
            )
            print("✓ Using ORB for fingerprint detection")
        
        # Initialize matcher
        if config.FINGERPRINT_ALGORITHM == 'SIFT':
            # FLANN matcher for SIFT
            FLANN_INDEX_KDTREE = 1
            index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
            search_params = dict(checks=50)
            self.matcher = cv2.FlannBasedMatcher(index_params, search_params)
        else:
            # BFMatcher for ORB
            self.matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)
        
        # Load registered fingerprint
        self.load_registered_fingerprint()
    
    def load_registered_fingerprint(self):
        """Load and process the registered fingerprint image"""
        try:
            self.registered_fingerprint = cv2.imread(
                config.REGISTERED_FINGERPRINT_PATH, 
                cv2.IMREAD_GRAYSCALE
            )
            
            if self.registered_fingerprint is not None:
                # Preprocess the fingerprint
                self.registered_fingerprint = self.preprocess_fingerprint(
                    self.registered_fingerprint
                )
                
                # Detect keypoints and compute descriptors
                self.registered_keypoints, self.registered_descriptors = \
                    self.detector.detectAndCompute(self.registered_fingerprint, None)
                
                if self.registered_keypoints:
                    print(f"✓ Registered fingerprint loaded with {len(self.registered_keypoints)} keypoints")
                else:
                    print("⚠ No keypoints detected in registered fingerprint")
            else:
                print(f"⚠ No registered fingerprint found at {config.REGISTERED_FINGERPRINT_PATH}")
        except Exception as e:
            print(f"⚠ Error loading registered fingerprint: {e}")
    
    def preprocess_fingerprint(self, image):
        """
        Preprocess fingerprint image for better feature detection
        
        Args:
            image: Input grayscale fingerprint image
            
        Returns:
            processed: Preprocessed image
        """
        # Ensure grayscale
        if len(image.shape) == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Resize to standard size for consistency
        image = cv2.resize(image, (400, 400))
        
        # Apply histogram equalization for better contrast
        image = cv2.equalizeHist(image)
        
        # Apply Gaussian blur to reduce noise
        image = cv2.GaussianBlur(image, (5, 5), 0)
        
        # Enhance edges using adaptive thresholding
        # This helps in fingerprint ridge detection
        enhanced = cv2.adaptiveThreshold(
            image, 255, 
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
            cv2.THRESH_BINARY, 11, 2
        )
        
        return enhanced
    
    def detect_features(self, fingerprint_image):
        """
        Detect keypoints and compute descriptors for a fingerprint
        
        Args:
            fingerprint_image: Input fingerprint image
            
        Returns:
            keypoints: Detected keypoints
            descriptors: Computed descriptors
        """
        # Preprocess
        processed = self.preprocess_fingerprint(fingerprint_image)
        
        # Detect and compute
        keypoints, descriptors = self.detector.detectAndCompute(processed, None)
        
        return keypoints, descriptors, processed
    
    def match_fingerprints(self, captured_image):
        """
        Match captured fingerprint with registered fingerprint
        
        Args:
            captured_image: Captured fingerprint image
            
        Returns:
            match_percentage: Percentage of matching features (0.0 to 1.0)
            is_match: Boolean indicating if fingerprint matches
            num_good_matches: Number of good matches found
        """
        if self.registered_descriptors is None:
            return 0.0, False, 0
        
        # Detect features in captured image
        captured_kp, captured_desc, processed_captured = self.detect_features(captured_image)
        
        if captured_desc is None or len(captured_kp) == 0:
            return 0.0, False, 0
        
        # Match descriptors
        try:
            if config.FINGERPRINT_ALGORITHM == 'SIFT':
                # KNN matching for SIFT
                matches = self.matcher.knnMatch(
                    self.registered_descriptors, 
                    captured_desc, 
                    k=2
                )
                
                # Apply Lowe's ratio test
                good_matches = []
                for match_pair in matches:
                    if len(match_pair) == 2:
                        m, n = match_pair
                        if m.distance < config.MATCH_RATIO_THRESHOLD * n.distance:
                            good_matches.append(m)
            else:
                # KNN matching for ORB
                matches = self.matcher.knnMatch(
                    self.registered_descriptors, 
                    captured_desc, 
                    k=2
                )
                
                # Apply ratio test
                good_matches = []
                for match_pair in matches:
                    if len(match_pair) == 2:
                        m, n = match_pair
                        if m.distance < config.MATCH_RATIO_THRESHOLD * n.distance:
                            good_matches.append(m)
            
            num_good_matches = len(good_matches)
            
            # Calculate match percentage
            total_keypoints = min(len(self.registered_keypoints), len(captured_kp))
            match_percentage = num_good_matches / total_keypoints if total_keypoints > 0 else 0.0
            
            # Check if match is successful
            is_match = (num_good_matches >= config.FINGERPRINT_MIN_MATCHES and 
                       match_percentage >= config.FINGERPRINT_MATCH_THRESHOLD)
            
            return match_percentage, is_match, num_good_matches
            
        except Exception as e:
            print(f"⚠ Error matching fingerprints: {e}")
            return 0.0, False, 0
    
    def draw_fingerprint_overlay(self, image, keypoints=None):
        """
        Draw futuristic overlay on fingerprint image
        
        Args:
            image: Input fingerprint image
            keypoints: Detected keypoints (optional)
            
        Returns:
            overlay: Image with overlay
        """
        # Convert to BGR if grayscale
        if len(image.shape) == 2:
            overlay = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        else:
            overlay = image.copy()
        
        # Draw keypoints if provided
        if keypoints:
            for kp in keypoints[:50]:  # Draw first 50 keypoints
                x, y = int(kp.pt[0]), int(kp.pt[1])
                
                # Draw glowing point
                cv2.circle(overlay, (x, y), 3, (0, 255, 255), -1)  # Cyan
                cv2.circle(overlay, (x, y), 5, (0, 255, 255), 1)
        
        # Add holographic grid effect
        h, w = overlay.shape[:2]
        
        # Horizontal lines
        for i in range(0, h, 30):
            cv2.line(overlay, (0, i), (w, i), (0, 100, 100), 1)
        
        # Vertical lines
        for i in range(0, w, 30):
            cv2.line(overlay, (i, 0), (i, h), (0, 100, 100), 1)
        
        # Add corner brackets
        bracket_size = 30
        bracket_color = (0, 255, 255)
        bracket_thickness = 2
        
        # Top-left
        cv2.line(overlay, (10, 10), (10 + bracket_size, 10), bracket_color, bracket_thickness)
        cv2.line(overlay, (10, 10), (10, 10 + bracket_size), bracket_color, bracket_thickness)
        
        # Top-right
        cv2.line(overlay, (w - 10, 10), (w - 10 - bracket_size, 10), bracket_color, bracket_thickness)
        cv2.line(overlay, (w - 10, 10), (w - 10, 10 + bracket_size), bracket_color, bracket_thickness)
        
        # Bottom-left
        cv2.line(overlay, (10, h - 10), (10 + bracket_size, h - 10), bracket_color, bracket_thickness)
        cv2.line(overlay, (10, h - 10), (10, h - 10 - bracket_size), bracket_color, bracket_thickness)
        
        # Bottom-right
        cv2.line(overlay, (w - 10, h - 10), (w - 10 - bracket_size, h - 10), bracket_color, bracket_thickness)
        cv2.line(overlay, (w - 10, h - 10), (w - 10, h - 10 - bracket_size), bracket_color, bracket_thickness)
        
        return overlay
    
    def visualize_matches(self, captured_image):
        """
        Create visualization of fingerprint matches
        
        Args:
            captured_image: Captured fingerprint image
            
        Returns:
            visualization: Image showing matches
            match_percentage: Match percentage
            is_match: Boolean indicating if match is successful
        """
        if self.registered_fingerprint is None:
            return None, 0.0, False
        
        # Detect features
        captured_kp, captured_desc, processed_captured = self.detect_features(captured_image)
        
        if captured_desc is None:
            return None, 0.0, False
        
        # Match fingerprints
        match_percentage, is_match, num_good_matches = self.match_fingerprints(captured_image)
        
        # Create visualization
        try:
            matches = self.matcher.knnMatch(
                self.registered_descriptors, 
                captured_desc, 
                k=2
            )
            
            # Apply ratio test
            good_matches = []
            for match_pair in matches:
                if len(match_pair) == 2:
                    m, n = match_pair
                    if m.distance < config.MATCH_RATIO_THRESHOLD * n.distance:
                        good_matches.append(m)
            
            # Draw matches
            visualization = cv2.drawMatches(
                self.registered_fingerprint, self.registered_keypoints,
                processed_captured, captured_kp,
                good_matches[:30],  # Draw first 30 matches
                None,
                matchColor=(0, 255, 255),
                singlePointColor=(255, 0, 255),
                flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
            )
            
            return visualization, match_percentage, is_match
            
        except Exception as e:
            print(f"⚠ Error visualizing matches: {e}")
            return None, match_percentage, is_match
    
    def save_fingerprint_sample(self, image, output_path):
        """
        Save fingerprint sample to disk
        
        Args:
            image: Input fingerprint image
            output_path: Path to save the image
            
        Returns:
            success: Boolean indicating if save was successful
        """
        try:
            # Preprocess before saving
            processed = self.preprocess_fingerprint(image)
            cv2.imwrite(output_path, processed)
            print(f"✓ Fingerprint sample saved to {output_path}")
            return True
        except Exception as e:
            print(f"⚠ Error saving fingerprint: {e}")
            return False
