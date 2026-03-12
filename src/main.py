import cv2
import time
import csv
import os
from collections import Counter
import detect
import align
import ocr
import validate

# Settings
BUFFER_SIZE = 5
COOLDOWN = 10  # Seconds between logging the same plate
CSV_FILE = "data/plates_log.csv"

# Initialize CSV
if not os.path.exists("data"): os.makedirs("data")
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Plate Number", "Timestamp"])

def main():
    cap = cv2.VideoCapture(0)
    plate_buffer = []
    last_saved_plate = None
    last_saved_time = 0

    while True:
        ok, frame = cap.read()
        if not ok: break
        vis = frame.copy()
        
        candidates = detect.find_plate_candidates(frame)
        confirmed_plate = None

        if candidates:
            # Focus on the largest detected candidate
            rect = max(candidates, key=lambda r: r[1][0] * r[1][1])
            box = cv2.boxPoints(rect).astype(int)
            cv2.polylines(vis, [box], True, (0, 255, 0), 2)

            # Align and OCR
            plate_img = align.warp_plate(frame, rect)
            raw_text, _ = ocr.read_plate_text(plate_img)
            valid_plate = validate.extract_valid_plate(raw_text)

            if valid_plate:
                plate_buffer.append(valid_plate)
                if len(plate_buffer) > BUFFER_SIZE:
                    plate_buffer.pop(0)
                
                # Majority Vote for Temporal Confirmation
                if len(plate_buffer) == BUFFER_SIZE:
                    most_common = Counter(plate_buffer).most_common(1)[0]
                    if most_common[1] >= 3: # Need at least 3/5 matches
                        confirmed_plate = most_common[0]

            # Visual Feedback
            if confirmed_plate:
                x, y = int(np.max(box[:,0])), int(np.max(box[:,1])) + 25
                cv2.putText(vis, f"CONFIRMED: {confirmed_plate}", (x, y), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

                # Logging to CSV
                now = time.time()
                if confirmed_plate != last_saved_plate or (now - last_saved_time) > COOLDOWN:
                    with open(CSV_FILE, "a", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow([confirmed_plate, time.strftime("%Y-%m-%d %H:%M:%S")])
                    last_saved_plate = confirmed_plate
                    last_saved_time = now

        cv2.imshow("ANPR Live System", vis)
        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()