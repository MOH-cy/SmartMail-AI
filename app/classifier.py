class EmailClassifier:

    def classify(self, email):

        subject = email.subject.lower()

        if "interview" in subject:
            return "Job Opportunity"

        elif "meeting" in subject:
            return "Meeting"

        elif "invoice" in subject:
            return "Finance"

        elif "offer" in subject:
            return "Marketing"

        elif "security" in subject:
            return "Security Alert"

        else:
            return "General"