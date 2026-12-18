from app.config import settings

print("Grok API key loaded:", bool(settings.xai_api_key.get_secret_value()))
