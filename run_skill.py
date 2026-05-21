import json
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI


def load_markdown_files(*paths):
    prompt_parts = []
    for path in paths:
        path = Path(path)
        if path.is_file():
            prompt_parts.append(path.read_text(encoding="utf-8"))
        elif path.is_dir():
            for file_path in sorted(path.glob("*.md")):
                prompt_parts.append(file_path.read_text(encoding="utf-8"))
    return "\n\n".join(prompt_parts).strip()


def clean_json_text(text: str) -> str:
    cleaned = text.strip()
    cleaned = cleaned.replace("```json", "")
    cleaned = cleaned.replace("```", "")
    cleaned = cleaned.replace("`json", "")
    cleaned = cleaned.replace("`", "")
    return cleaned.strip()


def main():
    load_dotenv()

    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    if not api_key or not base_url or not model:
        raise EnvironmentError(
            "Missing environment variables. Please set LLM_API_KEY, LLM_BASE_URL, and LLM_MODEL."
        )

    skill_file = Path("SKILL.md")
    references_dir = Path("references")
    skills_dir = Path("skills")

    if not skill_file.exists():
        raise FileNotFoundError("SKILL.md not found in the current directory.")

    prompt = load_markdown_files(skill_file, references_dir, skills_dir)

    company = None
    if len(os.sys.argv) > 1:
        company = " ".join(os.sys.argv[1:]).strip()
    else:
        company = input("Enter company name or website: ").strip()

    if not company:
        raise ValueError("Company name is required.")

    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": company},
    ]

    client = OpenAI(api_key=api_key, base_url=base_url)

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )

    result = response.choices[0].message.content
    cleaned_result = clean_json_text(result)

    try:
        parsed = json.loads(cleaned_result)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "Model response is not valid JSON. "
            "Check the raw response and prompt configuration."
        ) from exc

    print(json.dumps(parsed, ensure_ascii=False))


if __name__ == "__main__":
    main()
