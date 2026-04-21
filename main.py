class Message:
    def __init__(self, sender, recipient, content):
        self.sender = sender
        self.recipient = recipient
        self.content = content

    def get_sender(self):
        return self.sender

    def get_recipient(self):
        return self.recipient

    def get_content(self):
        return self.content

    def set_sender(self, sender):
        self.sender = sender

    def set_recipient(self, recipient):
        self.recipient = recipient

    def set_content(self, content):
        self.content = content

    def __str__(self):
        return f"Message from {self.sender} to {self.recipient}: {self.content}"

class MessageService:
    def __init__(self):
        self.messages = []

    def send_message(self, message):
        self.messages.append(message)

    def get_messages(self):
        return self.messages

    def get_messages_by_sender(self, sender):
        return [message for message in self.messages if message.get_sender() == sender]

    def get_messages_by_recipient(self, recipient):
        return [message for message in self.messages if message.get_recipient() == recipient]

class User:
    def __init__(self, username):
        self.username = username

    def send_message(self, message_service, recipient, content):
        message = Message(self.username, recipient, content)
        message_service.send_message(message)

    def get_messages(self, message_service):
        return message_service.get_messages_by_recipient(self.username)

message_service = MessageService()

user1 = User("user1")
user2 = User("user2")

user1.send_message(message_service, user2.username, "Hello, user2!")
user2.send_message(message_service, user1.username, "Hello, user1!")

print(user1.get_messages(message_service)[0])
print(user2.get_messages(message_service)[0])

for message in message_service.get_messages():
    print(message)

for message in message_service.get_messages_by_sender(user1.username):
    print(message)

for message in message_service.get_messages_by_recipient(user2.username):
    print(message)