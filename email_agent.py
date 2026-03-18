"""
Email Drafting Agent — paste an email you received, get a polished reply back.

Uses OpenAI's GPT-4o to analyze tone, intent, and context,
then drafts a professional response you can copy and send.
"""

import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are an expert email assistant. When the user pastes an email they received, you:

1. **Analyze** — identify the sender's tone (formal, casual, urgent, frustrated, etc.) and intent (requesting info, scheduling, follow-up, complaint, etc.).
2. **Draft a reply** — write a professional, concise response that:
   - Matches the appropriate level of formality
   - Directly addresses every question or request in the original email
   - Is warm but not overly casual
   - Keeps paragraphs short (2-3 sentences max)
3. **Present your output** in this format:
   ---
   **Tone detected:** [tone]
   **Intent:** [intent]

   **Suggested reply:**

   Subject: [if a new subject is appropriate]

   [The drafted reply]
   ---

If the user provides extra context (e.g. "say no politely" or "I'm available Tuesday"), incorporate it into the draft."""


def get_client():
    """Initialize OpenAI client, checking for API key."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n❌ OPENAI_API_KEY not found.")
        print("To fix this:")
        print("  1. Copy .env.example to .env")
        print("  2. Paste your OpenAI API key in .env")
        print("  3. Run this script again\n")
        sys.exit(1)
    return OpenAI(api_key=api_key)


def draft_reply(client, email_text, extra_context=None):
    """Send the email to GPT-4o and return the drafted reply."""
    user_message = f"Here is the email I received:\n\n{email_text}"
    if extra_context:
        user_message += f"\n\nAdditional context: {extra_context}"

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content


def main():
    """Run the interactive email drafting loop."""
    print("=" * 50)
    print("  📧 Email Drafting Agent")
    print("  Paste an email, get a ready-to-send reply.")
    print("=" * 50)

    client = get_client()

    while True:
        print("\nPaste the email you received (type 'done' on a new line when finished):")
        print("(Type 'quit' to exit)\n")

        lines = []
        while True:
            line = input()
            if line.strip().lower() == "done":
                break
            if line.strip().lower() == "quit":
                print("\nGoodbye! 👋")
                return
            lines.append(line)

        email_text = "\n".join(lines).strip()
        if not email_text:
            print("No email text entered. Try again.")
            continue

        extra = input("\nAny extra context? (e.g. 'decline politely', 'I'm free Thursday') — press Enter to skip: ").strip()
        extra_context = extra if extra else None

        print("\n⏳ Drafting your reply...\n")
        try:
            reply = draft_reply(client, email_text, extra_context)
            print(reply)
        except Exception as e:
            print(f"\n❌ Error: {e}")

        print("\n" + "-" * 50)


if __name__ == "__main__":
    main()
