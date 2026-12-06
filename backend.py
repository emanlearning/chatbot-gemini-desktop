import openai


class ChatBot():
    def __init__(self):
        openai.api_key = ("xxxxxxxxxxxxxxxxxxxxxxxxx")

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
