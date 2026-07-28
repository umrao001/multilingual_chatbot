from langdetect import detect


class LanguageService:

    SUPPORTED_LANGUAGES = {
        "en": "English",
        "hi": "Hindi",
        "fr": "French",
        "es": "Spanish"
    }

    def detect_language(self, text: str):

        try:
            language = detect(text)

            if language in self.SUPPORTED_LANGUAGES:
                return language

            return "en"

        except Exception:
            return "en"