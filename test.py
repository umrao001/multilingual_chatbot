from services.language_service import LanguageService

service = LanguageService()

print(service.detect_language("Hello"))
print(service.detect_language("नमस्ते"))
print(service.detect_language("Bonjour"))
print(service.detect_language("Hola"))