from messages import Message

class ConversationHistory:
    def __init__(self):
        self.messages : list[Message] = []

    def add_message(self, message: Message) -> None:
        self.messages.append(message)

    def get_message(self) -> list[Message]:
        return self.messages.copy()

    def clear(self) -> None:
        self.messages.clear()

    def to_dicts(self):
        return [
            {
                "role" : message.role,
                "content" : message.content
            }
            for message in self.messages
        ]
