import os

from dotenv import load_dotenv

load_dotenv()

COGNODB_URI = os.getenv("COGNODB_URI")
COGNODB_USERNAME = os.getenv("COGNODB_USERNAME")
COGNODB_PASSWORD = os.getenv("COGNODB_PASSWORD")

print("COGNODB_URI:", COGNODB_URI)
print("COGNODB_USERNAME:", COGNODB_USERNAME)
print(
    "COGNODB_PASSWORD:",
    "SET" if COGNODB_PASSWORD else "NOT SET"
)