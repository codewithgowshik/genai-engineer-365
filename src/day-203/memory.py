class ShortTermMemory:

    def __init__(self, max_messages=10):
        self.messages = []
        self.max_messages = max_messages

    def add_message(self, role, content):

        message = {
            "role": role,
            "content": content
        }

        self.messages.append(message)

        # Keep only the most recent messages
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)

    def get_memory(self):

        return self.messages

    def clear_memory(self):

        self.messages.clear()

    def show_memory(self):

        for message in self.messages:
            print(f"{message['role']}: {message['content']}")