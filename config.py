import google.generativeai as genai

# Warning: Never commit your API key to source control.
# For local development, using a hardcoded key as requested.
API_KEY = "AIzaSyBrv5tV3grZLNao58LmjPVZ3HvU4m3peWE"
genai.configure(api_key=API_KEY)

# Using gemini-flash-latest as the default model
MODEL_NAME = "gemini-flash-latest"
model = genai.GenerativeModel(MODEL_NAME)
