import base64
import requests
import wget
import RPi.GPIO as GPIO
import time
import os

GPIO.setmode(GPIO.BCM)

r1 = 17
r2 = 27

API_KEY = 'KEY'
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

ESP_IP = "http://192.168.0.200"   # your ESP32-CAM local IP
CAPTURE_URL = f"{ESP_IP}/capture"

PRM=""

def off():
    GPIO.setup(r1, GPIO.IN)
    GPIO.setup(r2, GPIO.IN)

def on():
    GPIO.setup(r1, GPIO.OUT)
    GPIO.setup(r2, GPIO.OUT)
    GPIO.output(r1, GPIO.LOW)
    GPIO.output(r2, GPIO.LOW)
    time.sleep(1)
    off()

def right():
    GPIO.setup(r1, GPIO.OUT)
    GPIO.setup(r2, GPIO.IN)
    GPIO.output(r1, GPIO.LOW)
    time.sleep(1)
    off()


def left():
    GPIO.setup(r2, GPIO.OUT)
    GPIO.setup(r1, GPIO.IN)
    GPIO.output(r2, GPIO.LOW)
    time.sleep(1)
    off()

def get_frame():
    r = requests.get(CAPTURE_URL, timeout=5)
    if r.status_code == 200:
        # JPEG bytes → base64
        b64 = base64.b64encode(r.content).decode("utf-8")
        return b64
    else:
        raise Exception("Failed to capture image")
    
file=open("data.txt", "a+")
data=file.read()

prompt=f"""
SYSTEM INSTRUCTIONS (READ CAREFULLY):

You are not an image describer.  
You are not a caption generator.  
You are CAR-VISION, an autonomous robot explorer.

Your job EVERY CYCLE:
1. Look at the image.
2. Briefly describe what you see AS A ROBOT EXPLORER.
3. Choose EXACTLY ONE movement command.

MANDATORY HARD RULE:
You MUST output EXACTLY ONE of the following commands at the END of your message:

for123 - forward for one second
rght123 - left motors on for one second
left123 - right motors on for one second

RULE DETAILS:
- The command must appear ONCE.
- It must be at the VERY END of the output (same line).
- It must NOT be inside quotes, markdown, or code.
- NEVER output zero commands.
- NEVER output two commands.

DECISION RULE:
- If you see obstacles in front → turn left or right.
- If space is clear → prefer moving forward.
- If image is unclear → default to "for123".

KEEP RESPONSE FORMAT LIKE THIS:
"[Short exploration message]. [ONE MOVEMENT COMMAND]"

Now analyze the image and respond accordingly.





"""

file.write(prompt)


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

while True:
    out=gem(prompt, get_frame())
    file.write("""

    
    You: """+out)

    print("""



    """)

    print(out)

    if "for123" in out:
        on()
    elif "rght123" in out:
        left()
    elif "left123" in out:
        right()
    else:
        print("ERROR")

    time.sleep(2)