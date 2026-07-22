import os

from groq import Groq
from dotenv import load_dotenv

# Load environment variables
import streamlit as st

load_dotenv()

GROQ_API_KEY = (
    st.secrets.get("GROQ_API_KEY")
    or os.getenv("GROQ_API_KEY")
)

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found.")
# Initialize client
client = Groq(api_key=GROQ_API_KEY)


def generate_health_recommendation(
    prediction,
    confidence,
    feature_importance
):
    """
    Generate AI-based health recommendation using Groq.
    """

    prompt = f"""
You are an AI Health Assistant.

Stress Level:
{prediction}

Feature Importance:
{feature_importance}

Return exactly in this format.

Stress Level: <Prediction>

Main Reason:
• First reason
• Second reason
• Third reason

Recommendations:
• First recommendation
• Second recommendation
• Third recommendation

Medical Note:
• This is an AI-generated assessment and not a medical diagnosis.

IMPORTANT:
- Put EVERY bullet on a NEW LINE.
- Do NOT write multiple bullets on one line.
- Do NOT combine sections.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content