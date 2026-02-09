import re

class DataExtractor:
    def __init__(self, text):
        self.text = text

    def extract_email(self):
        match = re.search(r'[\w\.-]+@[\w\.-]+', self.text)
        return match.group(0) if match else "Not found"

    def extract_phone(self):
        match = re.search(r'\+?\d{10,13}', self.text)
        return match.group(0) if match else "Not found"
