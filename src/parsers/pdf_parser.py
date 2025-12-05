import pdfplumber
from src.parsers.base import FileParser
from src.utils.logger import get_logger

logger = get_logger("PDFParser")

class PDFParser(FileParser):

    def parse(self, file_path: str) -> str:
        logger.info(f"Parsing PDF: {file_path}")
        text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                content = page.extract_text() or ""
                text += content + "\n"

        return text.strip()
