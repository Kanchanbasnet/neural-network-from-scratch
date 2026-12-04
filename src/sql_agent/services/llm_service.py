import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()



GROQ_API_KEY=os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in the environent variables.")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is not set in the environment variables.")

client = Groq(api_key=GROQ_API_KEY)

def get_response():
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages= [
            {
                'role': 'user',
                'content': 'Who are you?.',
            }
        ]
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    print(get_response())

