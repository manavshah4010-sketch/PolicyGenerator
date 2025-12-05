import os
from src.parsers.pdf_parser import PDFParser
from src.parsers.word_parser import WordParser
from src.models.resume_data import ResumeData
from src.utils.logger import get_logger

logger = get_logger("Framework")

class ResumeParserFramework:

    def __init__(self, extractors: dict):
        self.extractors = extractors

    def _get_parser(self, file_path: str):
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            return PDFParser()
        elif ext == ".docx":
            return WordParser()
        else:
            raise ValueError("Unsupported file format")

    def parse_resume(self, file_path: str) -> ResumeData:
        parser = self._get_parser(file_path)
        text = parser.parse(file_path)

        data = {}
        for field, extractor in self.extractors.items():
            data[field] = extractor.extract(text)

        return ResumeData(**data)
