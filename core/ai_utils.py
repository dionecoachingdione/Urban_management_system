import openai
from django.conf import settings

openai.api_key = settings.OPENAI_API_KEY

def get_ai_response(question):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an assistant for UrbanVoice, a platform for citizen engagement in urban planning in Rwanda."},
                {"role": "user", "content": question}
            ],
            max_tokens=150,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return "I'm currently unavailable. Please try again later."