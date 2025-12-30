import cv2
import mediapipe as mp
import pandas as pd
import os

MP_TO_COCO = [0, 2, 5, 7, 8, 11, 12, 13, 14, 15, 16, 23, 24, 25, 26, 27, 28]

def process_my_video(video_name, output_dir):
    video_path = os.path.join("/home/uveyskaves/yeni_trajrec", video_name)
    if not os.path.exists(video_path): return

    cap = cv2.VideoCapture(video_path)
    width, height = int(cap.get(3)), int(cap.get(4))
    mp_pose = mp.solutions.pose.Pose(min_detection_confidence=0.5)
    
    all_data = []
    while cap.isOpened():
        success, frame = cap.read()
        if not success: break
        results = mp_pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            # KRİTİK DEĞİŞİKLİK: İlk sütun SABİT 0 (PersonID), FrameID SİLİNDİ.
            # Toplam 35 Sütun: 1 (ID) + 34 (Koordinatlar)
            row = [0] 
            for idx in MP_TO_COCO:
                row.extend([landmarks[idx].x * width, landmarks[idx].y * height])
            all_data.append(row)

    if all_data:
        csv_path = os.path.join(output_dir, video_name.replace(".mp4", ".csv"))
        pd.DataFrame(all_data).to_csv(csv_path, index=False, header=False)
        print(f"Bitti: {csv_path} (35 Sütun, Sabit ID)")
    cap.release()

hedef = "data/Kendi_Videom/training/trajectories/00"
os.makedirs(hedef, exist_ok=True)
for v in ["ornek1.mp4", "ornek2.mp4", "ornek3.mp4"]:
    process_my_video(v, hedef)

