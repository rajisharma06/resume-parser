from parser.pdf_reader import PDFReader
from parser.extractor import DataExtractor

class ResumeParser:
    def __init__(self, file_path):
        self.file_path = file_path

    def parse(self):
        reader = PDFReader(self.file_path)
        text = reader.extract_text()

        extractor = DataExtractor(text)

        return {
            "email": extractor.extract_email(),
            "phone": extractor.extract_phone()
        }
