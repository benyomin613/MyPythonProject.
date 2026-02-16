import sys
import os

print(f"Current Python Path: {sys.executable}")
if ".venv" in sys.executable:
    print("✅ Success! You are running inside your local virtual environment.")
else:
    print("❌ Almost there! You are still using a different Python.")