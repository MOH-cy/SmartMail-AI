from email_reader import EmailReader
from classifier import EmailClassifier


def main():

    reader = EmailReader("data/emails")
    classifier = EmailClassifier()

    files = reader.get_email_files()

    print("Email Files:")

    for file in files:

        email = reader.read_email(file)

        category = classifier.classify(email)

        email.display()

        print(f"\nCategory: {category}")
        print("=" * 50)


if __name__ == "__main__":
    main()