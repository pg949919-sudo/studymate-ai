import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
API_URL = "https://openrouter.ai/api/v1/chat/completions"


def ask_ai(prompt: str) -> str:
    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is missing. Add it to your .env file.")

    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "StudyMate AI",
        },
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are StudyMate AI, a helpful study assistant. "
                        "Use clear, student-friendly language, headings, and examples. "
                        "Do not invent facts; mention uncertainty when needed."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.5,
        },
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"].strip()


def main() -> None:
    print("\n=== StudyMate AI ===")
    print("1. Explain a topic")
    print("2. Summarize notes")
    print("3. Generate practice questions")
    print("4. Exit")

    while True:
        choice = input("\nChoose (1-4): ").strip()
        if choice == "4":
            print("Good luck with your studies!")
            return
        if choice not in {"1", "2", "3"}:
            print("Please choose 1, 2, 3, or 4.")
            continue

        subject = input("\nEnter your topic or paste your notes: ").strip()
        if not subject:
            print("Please enter some text.")
            continue

        if choice == "1":
            task = (
                "Explain this topic in simple language. Include key points and "
                "one practical example:\n\n" + subject
            )
        elif choice == "2":
            task = (
                "Summarize these notes into revision-friendly headings and bullet "
                "points. Preserve important details:\n\n" + subject
            )
        else:
            task = (
                "Create 8 practice questions from this material, followed by a "
                "separate answer key. Mix short-answer and application questions:\n\n"
                + subject
            )

        try:
            print("\nThinking...\n")
            print(ask_ai(task))
        except requests.HTTPError as exc:
            print(f"API request failed: {exc}")
            if exc.response is not None:
                print(exc.response.text[:1000])
        except (requests.RequestException, RuntimeError, KeyError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
