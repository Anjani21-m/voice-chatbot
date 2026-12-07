from chatbot_memory import chatbot
from speech import voice

if __name__=='__main__':
    while True:
        user_input=input("You:")
        if user_input.lower() in ['exit','bye','quit']:
            break
        reply = chatbot(user_input)
        print("Chatbot: ",reply)
        voice(reply)
