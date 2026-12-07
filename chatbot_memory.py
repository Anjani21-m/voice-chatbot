from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client =OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
)


chat_history=[]

def chatbot(prompt):
    chat_history.append({"role":"user","content":prompt})
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=chat_history
    )
    answer=response.choices[0].message.content.strip()
    chat_history.append({"role":"assistant","content":answer})
    return answer

if __name__ == '__main__':
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit","bye","exit"]:
            break

        response = chatbot(user_input)
        print("ChatBot: ",response)