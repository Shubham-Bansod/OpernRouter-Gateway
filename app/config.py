
import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

CLASSIFIER_MODEL = os.getenv(
    "CLASSIFIER_MODEL",
    "nvidia/nemotron-3.5-lightning:free"
)

BASIC_MODEL = os.getenv(
    "BASIC_MODEL",
    "liquid/lfm-3-1.7b:free"
)

MEDIUM_MODEL = os.getenv(
    "MEDIUM_MODEL",
    "nvidia/nemotron-3.5-lightning:free"
)

ADVANCED_MODEL = os.getenv(
    "ADVANCED_MODEL",
    "nvidia/nemotron-3-ultra-550b-a55b:free"
)
