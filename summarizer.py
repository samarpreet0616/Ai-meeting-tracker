from google import genai
import os
from dotenv import load_dotenv


load_dotenv()

key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=key)

def summarize_meeting(transcript_text):


    prompt = f"You are an AI meeting tracker.\n Read the following transcript: \n {transcript_text} \n Generate:   \n 1. Short summary\n 2. Key discussion points\n 3. Action items\n 4. Decisions made"



    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text











