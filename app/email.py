class Email:
    def __init__(self, sender, subject, body):
        self.sender = sender
        self.subject = subject
        self.body = body

    def display(self):
        print("=" * 50)
        print(f"Sender : {self.sender}")   #1
        print(f"Subject: {self.subject}")  #2
        print()
        print("Body:")
        print(self.body)