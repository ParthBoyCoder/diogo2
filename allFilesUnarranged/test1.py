import requests
import base64

API_KEY = 'KEY'
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

ESP_IP = "http://192.168.0.200"   # your ESP32-CAM local IP
CAPTURE_URL = f"{ESP_IP}/capture"

def get_frame():
    r = requests.get(CAPTURE_URL, timeout=5)
    if r.status_code == 200:
        # JPEG bytes → base64
        b64 = base64.b64encode(r.content).decode("utf-8")
        return b64
    else:
        raise Exception("Failed to capture image")
    
def gem(prm, img):
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prm
                    },
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg",
                            "data": img
                        }
                    }
                ]
            }
        ]
    }

    headers = {"Content-Type": "application/json"}
    response = requests.post(URL, headers=headers, json=payload)
    data=response.json()
    return (data['candidates'][0]['content']['parts'][0]['text'])

print(gem("Describe", get_frame()))