

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    text: str

@app.post("/roast")
async def roast_excuse(data: PromptRequest):

    prompt = f"""
Give ONE short funny roast for this study excuse in Tanglish.

Keep it:
- under 200 words
- sarcastic


Excuse: {data.text}
"""

    response = model.generate_content(prompt)

    return {
        "response": response.text
    }