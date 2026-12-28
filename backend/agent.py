
import json
import os
from datetime import date

from groq import Groq
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))


SYSTEM_PROMPT = """
You are a LinkedIn Post Ideation Agent.

Your job:
- Generate 5 distinct LinkedIn post ideas
- Each idea must be skimmable and hook-driven
- Optimize for professional audiences
- Avoid generic motivational content
- Suggest a discussion-oriented CTA

Return ONLY valid JSON with this schema:

{
  "ideas": [
    {
      "title": "",
      "hook": "",
      "core_message": "",
      "cta": "",
      "hashtags": []
    }
  ]
}
"""


def read_input(path=None):
    if path is None:
        path = os.path.join(BASE_DIR, "input.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def generate_ideas(prompt_text):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to backend/.env.")

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt_text}
        ],
        temperature=0.5,
        response_format={"type": "json_object"}
    )

    result = json.loads(response.choices[0].message.content)

    return result


def save_outputs(data):
    with open(os.path.join(BASE_DIR, "ideas.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    with open(os.path.join(BASE_DIR, "ideas.txt"), "w", encoding="utf-8") as f:

        f.write(f"LinkedIn Post Ideas ({date.today()})\n")
        f.write("=" * 45 + "\n\n")

        for i, idea in enumerate(data["ideas"], 1):

            f.write(f"{i}. {idea['title']}\n")
            f.write(f"   Hook: {idea['hook']}\n")
            f.write(f"   Core Message: {idea['core_message']}\n")
            f.write(f"   CTA: {idea['cta']}\n")

            if idea["hashtags"]:
                f.write(f"   Hashtags: {' '.join(idea['hashtags'])}\n")

            f.write("\n")


def main():

    prompt_text = read_input()

    if not prompt_text.strip():
        print("Please write your topic in input.txt")
        return

    ideas = generate_ideas(prompt_text)

    save_outputs(ideas)

    print("LinkedIn post ideas generated successfully.")
    print(f"Ideas generated: {len(ideas['ideas'])}")

    print("\nOutput files:")
    print("- ideas.json")
    print("- ideas.txt")


if __name__ == "__main__":
    main()
