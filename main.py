from PyQt6.QtWidgets import QApplication, QMainWindow, QTextEdit, QLineEdit, QPushButton, QVBoxLayout
import sys
from backend2 import ChatBot
import threading


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.chatbot = ChatBot()
        self.setWindowTitle("ChatGPT")
        self.setMinimumSize(600, 500)

        # Add chat area widget
        self.chat_area = QTextEdit(self)
        self.chat_area.setGeometry(10, 10, 410, 380)
        self.chat_area.setReadOnly(True)

        # Add the input field area
        self.input_area = QLineEdit(self)
        self.input_area.setGeometry(10, 400, 410, 40)
        self.input_area.returnPressed.connect(self.send_message)

        # Add the button
        self.button = QPushButton("Send", self)
        self.button.setGeometry(430, 400, 70, 40)
        self.button.clicked.connect(self.send_message)


        self.show()

    def send_message(self):
        user_input = self.input_area.text().strip()
        self.chat_area.append(f"Me: {user_input}")
        self.input_area.clear()

        thread = threading.Thread(target=self.get_bot_response, args=(user_input,))
        thread.start()

    def get_bot_response(self, user_input):

        response = self.chatbot.get_response(user_input)
        self.chat_area.append(f"Bot: {response}")


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())