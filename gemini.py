import google.generativeai as genai
import json
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
# Make sure GEMINI_API_KEY is in your .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def extract_cheque_data(image):
    """Uses Gemini 1.5 Flash to extract all cheque fields accurately."""
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = """
    Analyze this cheque image and extract the following details in JSON format:
    payeeName, chequeNumber, amountInNumbers, amountInWords, accountNumber, 
    bankName, branch, micrCode, ifscCode, date, signatureName.
    If a field is not found, return null. Return ONLY the JSON.
    """
    
    # Generate content using the image and the prompt
    response = model.generate_content([prompt, image])
    
    # Clean up the AI response to get pure JSON
    clean_json = response.text.replace('```json', '').replace('```', '').strip()
    return json.loads(clean_json)