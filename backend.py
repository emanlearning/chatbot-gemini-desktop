import openai


class ChatBot():
    def __init__(self):
        openai.api_key = ("sk-svcacct-b_bcCH7MRTViMtKwBuTpLJBa4gN0bUJCcVkFBG46AFbtgX93x5sMZZHpW5nFVKZ2vIGkHeVnlGT"
                          "3BlbkFJSfXjr76v9pZXmWRc0MMBFOoskaHDZAeGZp8K7_wY3uwr9TwiYcYTQ3dZfpMbKffbGuQWdAbewA")

    def get_response(self, user_input):
        response = openai.Completion.create(
            model="babbage-002",
            prompt=user_input,
            max_tokens=10,
            temperature=0.5
        ).choices[0].text
        return response


if __name__ == "__main__":
    chatbot = ChatBot()
    response = chatbot.get_response("tell me joke")
    print(response)
