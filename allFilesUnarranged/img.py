import requests
import base64

ESP_IP = "http://192.168.0.200"   # your ESP32-CAM local IP
CAPTURE_URL = f"{ESP_IP}/capture"

def get_frame_base64():
    r = requests.get(CAPTURE_URL, timeout=5)
    if r.status_code == 200:
        # JPEG bytes → base64
        b64 = base64.b64encode(r.content).decode("utf-8")
        return b64
    else:
        raise Exception("Failed to capture image")

# Example usage
frame_b64 = get_frame_base64()
print(frame_b64[:200])   # print first 200 chars
