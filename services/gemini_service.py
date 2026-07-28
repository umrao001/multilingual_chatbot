import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


class GeminiService:
    """
    Handles all interactions with Google's Gemini models.
    """

    def __init__(self):
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate_text(self, prompt: str):
        """
        Generate a text response.
        """

        try:
            response = self.model.generate_content(prompt)

            if hasattr(response, "text"):
                return response.text

            return "Sorry, I couldn't generate a response."

        except Exception as e:
            return f"Error: {e}"

    def generate_from_image(self, prompt: str, image):
        """
        Generate a response using both text and image.
        """

        try:
            response = self.model.generate_content(
                [prompt, image]
            )

            if hasattr(response, "text"):
                return response.text

            return "Sorry, I couldn't analyse the image."

        except Exception as e:
            return f"Error: {e}"

    def generate_multimodal(self, prompt: str, files: list):
        """
        Supports future multimodal extensions
        (images + documents + more).
        """

        try:
            contents = [prompt]

            for file in files:
                contents.append(file)

            response = self.model.generate_content(contents)

            if hasattr(response, "text"):
                return response.text

            return "No response generated."

        except Exception as e:
            return f"Error: {e}"