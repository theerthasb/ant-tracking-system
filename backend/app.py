from flask import Flask, render_template, Response
import cv2

app = Flask(__name__)
cap = cv2.VideoCapture(r'C:/Users/theer/ant_app/ant-tracking-system/backend/ant_video.mp4')  # replace with your own video

def generate_frames():
    while True:
        success, frame = cap.read()
        if not success:
            break
        else:
            # You can draw tracking lines or bounding boxes here
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video')
def video():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
