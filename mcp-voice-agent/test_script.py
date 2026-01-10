import os
from dotenv import load_dotenv
import assemblyai as aai

load_dotenv()
aai.settings.api_key = os.getenv("ASSEMBLYAI_API_KEY")

# Quick test
try:
    transcriber = aai.Transcriber()
    print("✅ AssemblyAI API key is valid!")
except Exception as e:
    print(f"❌ Error: {e}")