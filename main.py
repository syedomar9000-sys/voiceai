from step2_ai.ai_work import get_ai_response
from step3_tts.text_to_speech import speak


email = """
From: customer@gmail.com
Subject: Order not received

Hi, I placed an order 5 days ago and still haven't received it.
My order number is #12345. Can you help me?
"""


print("📧 Email received...")
print("🤖 Generating AI response...")

response = get_ai_response(email)
print(f"AI Response: {response}")

print("🔊 Speaking response...")
speak(response)