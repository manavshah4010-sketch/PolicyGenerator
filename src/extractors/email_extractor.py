import re
from src.extractors.base import FieldExtractor
from src.utils.logger import get_logger

logger = get_logger("EmailExtractor")

class EmailExtractor(FieldExtractor):

    def extract(self, text: str):
        logger.info("Extracting email...")
        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

        match = re.search(pattern, text)
        return match.group(0) if match else None
