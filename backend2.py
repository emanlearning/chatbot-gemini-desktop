from google import genai


class ChatBot():
    def __init__(self):
        self.client = genai.Client(api_key="AQ.Ab8RN6Jh3j0lisfgDrSLQ7WjjQKm8QhWqdYdaYVwRkW8FNG3yw")


    def get_response(self, user_input):
        interaction = self.client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=user_input
        )
        interaction = interaction.output_text
        return interaction


if __name__ == "__main__":
    chatbot = ChatBot()
    response = chatbot.get_response("tell me joke")
    print(response)
