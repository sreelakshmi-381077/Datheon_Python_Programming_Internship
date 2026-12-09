"""Task 4: Rule-based interactive terminal assistant / chatbot."""

import json
import re
from pathlib import Path

FAQ_FILE = Path(__file__).with_name("faq.json")


def load_faq():
    try:
        with FAQ_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Could not load FAQ data: {error}")
        return {}


def normalize(text):
    """Lowercase text, remove punctuation, and normalize whitespace."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text)


def find_response(message, faq):
    normalized = normalize(message)

    exit_words = {"bye", "exit", "quit"}
    if normalized in exit_words:
        return "Goodbye! Thank you for chatting."

    if re.search(r"\b(hi|hello|hey)\b", normalized):
        return "Hello! Welcome to the support assistant. How can I help you?"

    for intent, details in faq.items():
        keywords = [normalize(word) for word in details.get("keywords", [])]
        if any(re.search(rf"\b{re.escape(keyword)}\b", normalized) for keyword in keywords if keyword):
            return details.get("response", "I do not have an answer for that yet.")

    return (
        "Sorry, I could not identify that question. "
        "Please ask about business hours, products, delivery, returns, or payment."
    )


def main():
    faq = load_faq()
    print("===== RULE-BASED CUSTOMER SUPPORT CHATBOT =====")
    print("Ask about business hours, products, delivery, returns, or payment.")
    print("Type 'bye', 'exit', or 'quit' to close the chatbot.")

    while True:
        try:
            user_message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        response = find_response(user_message, faq)
        print("Bot:", response)

        if normalize(user_message) in {"bye", "exit", "quit"}:
            break


if __name__ == "__main__":
    main()
