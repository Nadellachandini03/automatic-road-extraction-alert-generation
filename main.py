Automatic Road Extraction and Real-Time Alert Generation Pipeline
import time
from datetime import datetime

class RoadAlertSystem:
    def __init__(self, confidence_threshold=0.75):
        self.confidence_threshold = confidence_threshold
        self.alert_logs = []

    def extract_road_features(self, frame_id):
        """
        Simulates road surface extraction and damage detection 
        using YOLOv9 & DETR object detection models.
        """
         Simulated detection output: (label, confidence_score, location)
        detections = [
            ("Road_Surface", 0.96, "Sector-1"),
            ("Pothole_Damage", 0.88, "Sector-1_KM_4"),
            ("Road_Crack", 0.62, "Sector-2_KM_1")
        ]
        return detections

    def generate_alert(self, frame_id, label, confidence, location):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        alert_msg = (
            f"[ALERT | {timestamp}] Frame #{frame_id}: "
            f"Critical '{label}' detected at {location} (Confidence: {confidence:.2f})"
        )
        self.alert_logs.append(alert_msg)
        print(alert_msg)

    def run_pipeline(self, total_frames=3):
        print("=== Starting Road Extraction & Alert Pipeline (YOLOv9 + DETR) ===")
        for frame_id in range(1, total_frames + 1):
            detections = self.extract_road_features(frame_id)
            for label, confidence, location in detections:
                if label != "Road_Surface" and confidence >= self.confidence_threshold:
                    self.generate_alert(frame_id, label, confidence, location)
            time.sleep(0.5)
        print(f"=== Pipeline Completed | Total Alerts Triggered: {len(self.alert_logs)} ===")

if __name__ == "__main__":
    system = RoadAlertSystem(confidence_threshold=0.75)
    system.run_pipeline(total_frames=2)
