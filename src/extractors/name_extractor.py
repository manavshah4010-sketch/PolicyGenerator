import re
from src.extractors.base import FieldExtractor
from src.utils.logger import get_logger

logger = get_logger("NameExtractor")

class NameExtractor(FieldExtractor):

    def extract(self, text: str):
        logger.info("Extracting name...")

        pattern = r"\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)?)\b"
        match = re.search(pattern, text)

        return match.group(0) if match else None
