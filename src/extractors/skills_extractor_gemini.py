import os
import google.generativeai as genai
from src.extractors.base import FieldExtractor
from src.utils.logger import get_logger

logger = get_logger("SkillsExtractor")

class SkillsExtractorGemini(FieldExtractor):

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY not set")

        genai.configure(api_key=api_key)

        # Correct model name for updated SDK
        self.model = genai.GenerativeModel("models/gemini-pro")

    def extract(self, text: str):
        logger.info("Extracting skills using Gemini...")

        prompt = f"""
        Extract a list of skills from the following resume text.
        Return ONLY a Python list of strings, like: ["Python", "SQL", "Django"].

        Resume:
        {text}
        """

        response = self.model.generate_content(prompt)
        raw = response.text.strip()

        try:
            return eval(raw)
        except:
            return [s.strip() for s in raw.split(",")]
