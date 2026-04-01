import os 
from groq import groq

from dotenv import load_dotenv

load_dotenv() 

class Chat:
    client=Groq()
    def __init__(self, message):
        self.messages = [
            
{
            "role": "user",
            "content": "Write the output in 1-2 sentences",
        }

        ]
def send_message(self, message):
    self.messages.append( 
        {
            'role': 'user',
            'content': message
        }
    )
chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Write the output in 1-2 sentences",
        }
    ],
    model="openai/gpt-oss-20b",
)
print(chat_completion.choices[0].message.content)
