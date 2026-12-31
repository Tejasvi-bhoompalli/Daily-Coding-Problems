
import os
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

# API configuration
API_KEY = os.environ["GEMINI_API_KEY"]
MODEL = "gemini-3-flash-preview"

# Today's date
today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

# Create problems folder
folder = Path("problems")
folder.mkdir(exist_ok=True)

# Output filename
filename = folder / f"{today}-daily-problem.py"

# Prevent duplicate daily generation
if filename.exists():
    print("Today's problem already exists. Skipping.")
    raise SystemExit(0)

# Get previously solved problems
existing = ", ".join(
    p.stem for p in folder.glob("*.py")
) or "None"

# Determine difficulty based on number of existing problems
count = len(list(folder.glob("*.py")))

if count < 10:
    difficulty = "Easy"
elif count < 30:
    difficulty = "Medium"
else:
    difficulty = "Hard"

# Prompt for Gemini
prompt = f"""
You are my daily LeetCode coding assistant.

Today's date: {today}

Generate ONE unique LeetCode-style coding problem.

Difficulty: {difficulty}

Previously solved problems:
{existing}

Requirements:

1. Do not repeat any previously solved problem.
2. Use Python 3.
3. Include the problem title.
4. Include a clear problem description.
5. Include input and output examples.
6. Provide a complete and correct Python solution.
7. Explain the approach in simple language.
8. Include time complexity.
9. Include space complexity.
10. Include at least three test cases.
11. Include executable test code.
12. Use clean and readable Python code.

Return ONLY valid Python source code.
Do not use Markdown code fences.
"""

# Gemini API endpoint
url = (
    "https://generativelanguage.googleapis.com/"
    f"v1beta/models/{MODEL}:generateContent"
)

# Request payload
payload = {
    "contents": [
        {
            "parts": [
                {"text": prompt}
            ]
        }
    ],
    "generationConfig": {
        "temperature": 0.7,
        "maxOutputTokens": 6000
    }
}

# Send request
request = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": API_KEY
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    # Extract generated solution
    code = result["candidates"][0]["content"]["parts"][0]["text"]
    code = code.strip()

    # Remove Markdown code fences if present
    if code.startswith("```"):
        lines = code.splitlines()
        lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        code = "\n".join(lines)

    # Check generated content
    if not code.strip():
        raise ValueError("Gemini generated an empty solution.")

    # Save solution
    filename.write_text(code + "\n", encoding="utf-8")

    print("Successfully generated daily problem!")
    print("File saved:", filename)
    print("Difficulty:", difficulty)

except urllib.error.HTTPError as error:
    print("Gemini API error:", error.code)
    print(error.read().decode("utf-8"))
    raise

except Exception as error:
    print("Error generating problem:", error)
    raise
