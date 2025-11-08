import cv2
import numpy as np
from tensorflow.keras.models import load_model
from alert_system import send_alert

# Load the pre-trained machine learning model
model = load_model('model/accident_detection_model.h5')

def start_cctv_monitoring():
    cap = cv2.VideoCapture(0)  # Use your CCTV camera feed (or sample video)

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Preprocess the frame for the model
        resized_frame = cv2.resize(frame, (150, 150)) / 255.0
        resized_frame = np.expand_dims(resized_frame, axis=0)

        # Predict if an accident has occurred
        prediction = model.predict(resized_frame)

        if prediction > 0.5:
            print("Accident Detected!")
            send_alert()  # Send an alert if an accident is detected
        
        # Display the CCTV feed
        cv2.imshow("CCTV Feed", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
