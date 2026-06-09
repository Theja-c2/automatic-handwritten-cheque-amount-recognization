from google import genai
import PIL.Image
import os
import time

# 1. Setup the 2026 Client with your key
client = genai.Client(api_key="AIzaSyDiwZ3MqJ5T3N2qKhOEv9iP2qlEC_W1JTw")

def scan_cheque(image_path):
    # Double-check the file exists to avoid crashes
    if not os.path.exists(image_path):
        print(f"❌ Error: {image_path} not found in this folder!")
        return

    print(f"🔍 Analyzing {image_path}...")
    img = PIL.Image.open(image_path)
    
    # Using Gemini 1.5 Flash - Best balance of speed and quota in 2026
    # Using the 2.5 Flash model - the stable 2026 version with high free quota
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=[
            "Extract the Date, Payee, and Amount from this cheque. List them clearly.", 
            img
        ]
    )
    
    print("\n--- EXTRACTION RESULTS ---")
    print(response.text)

# --- RUN THE PROJECT ---
# 1. Run the scanning function once
scan_cheque("cheque.jpg")

# 2. Wait 5 seconds to let the API quota 'cool down'
print("\n💤 Resting for 5 seconds to protect your free quota...")
time.sleep(5)