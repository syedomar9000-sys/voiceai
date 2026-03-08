from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key= os.getenv("GROQ_API_KEY"))



def get_ai_response(email):
    message = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            
            "content": f"You are a professional customer support assistant. \
                Always be polite, concise and empathetic. \
                Keep responses under 3 sentences. \
                Never make up tracking or order information. \
                Reply ONLY with the email response itself. \
                Do NOT add any commentary like 'Here is a response' or 'Sure, here is'. \
                Start your reply directly with Dear or Hello.:\n\n{email}"
        }
        ]
    )

    # print(message.choices[0].message.content)
    text_response = message.choices[0].message.content

    # print(type(text_response))
    return text_response