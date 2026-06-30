class Email:
    def __init__(self, sender, subject, body):
        self.sender = sender
        self.subject = subject
        self.body = body

    def display(self):
        print("=" * 50)
        print(f"Sender : {self.sender}")
        print(f"Subject: {self.subject}")
        print()
        print("Body:")
        print(self.body)