from pathlib import Path
from email import Email


class EmailReader:

    def __init__(self, folder_path):
        self.folder_path = Path(folder_path)

    def get_email_files(self):
        return list(self.folder_path.glob("*.txt"))

    def read_email(self, file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        lines = content.splitlines()

        sender = ""
        subject = ""
        body = ""

        for index, line in enumerate(lines):

            if line.startswith("From:"):
                sender = line.replace("From:", "").strip()

            elif line.startswith("Subject:"):
                subject = line.replace("Subject:", "").strip()

            elif line.startswith("Body:"):
                body = "\n".join(lines[index + 1:])
                break

        return Email(sender, subject, body)