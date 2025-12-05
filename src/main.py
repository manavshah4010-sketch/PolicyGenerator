from src.extractors.name_extractor import NameExtractor
from src.extractors.email_extractor import EmailExtractor
from src.extractors.skills_extractor_gemini import SkillsExtractorGemini
from src.framework.resume_parser_framework import ResumeParserFramework

def run():
    extractors = {
        "name": NameExtractor(),
        "email": EmailExtractor(),
        "skills": SkillsExtractorGemini()
    }

    framework = ResumeParserFramework(extractors)
    result = framework.parse_resume("resume-sample.pdf")

    print(result)

if __name__ == "__main__":
    run()
