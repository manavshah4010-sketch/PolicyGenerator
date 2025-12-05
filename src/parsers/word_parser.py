import docx
from src.parsers.base import FileParser
from src.utils.logger import get_logger

logger = get_logger("WordParser")

class WordParser(FileParser):

    def parse(self, file_path: str) -> str:
        logger.info(f"Parsing DOCX: {file_path}")
        doc = docx.Document(file_path)
        return "\n".join(p.text for p in doc.paragraphs)
