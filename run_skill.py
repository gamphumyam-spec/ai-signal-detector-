import argparse
import json
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai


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

    parser = argparse.ArgumentParser(description="Run AI potential usage signal detector")
    parser.add_argument("company", nargs="?", help="Company name or website")
    parser.add_argument("--model", help="Override model to use (e.g. gpt-3.5-turbo)")
    parser.add_argument("--no-fallback", action="store_true", help="Do not try fallback models on failure")
    args = parser.parse_args()

    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    # Allow CLI override of model
    if args.model:
        model = args.model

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
    if args.company:
        company = args.company
    else:
        company = input("Enter company name or website: ").strip()

    if not company:
        raise ValueError("Company name is required.")

    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": company},
    ]

    print(f"Using model: {model}")

    client = OpenAI(api_key=api_key, base_url=base_url)

    def _request_with(m):
        return client.chat.completions.create(model=m, messages=messages)

    response = None
    last_exc = None
    try:
        response = _request_with(model)
    except Exception as e:
        err_str = str(e).lower()
        # If hit quota issues, stop immediately and surface a clear message
        if "insufficient_quota" in err_str or "quota" in err_str or "429" in err_str:
            raise ValueError(
                "API request failed due to insufficient quota (429). Check your billing/plan or use a different API key."
            ) from e

        # If model not found, attempt fallbacks unless disabled
        if isinstance(e, openai.NotFoundError) and not args.no_fallback:
            fallback_models = ["gpt-4o-mini", "gpt-4o"]
            for fm in fallback_models:
                try:
                    print(f"Model '{model}' unavailable; trying fallback '{fm}'...")
                    response = _request_with(fm)
                    model = fm
                    break
                except Exception as e2:
                    last_exc = e2
                    e2_str = str(e2).lower()
                    if "insufficient_quota" in e2_str or "quota" in e2_str or "429" in e2_str:
                        raise ValueError(
                            "API request failed due to insufficient quota (429) on fallback. Check your billing/plan or use a different API key."
                        ) from e2
            if response is None:
                raise ValueError(
                    "None of the fallback models succeeded. "
                    f"Original error: {e}; last fallback error: {last_exc}"
                ) from e
        else:
            raise

    result = response.choices[0].message.content

    print("\n=== RAW RESULT ===\n")
    print(repr(result))

    cleaned_result = clean_json_text(result)
    print("\n=== CLEANED RESULT ===\n")
    print(repr(cleaned_result))

    try:
        parsed = json.loads(cleaned_result)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "Model response is not valid JSON. See RAW/CLEANED output above for debugging."
        ) from exc

    print(json.dumps(parsed, ensure_ascii=False))


if __name__ == "__main__":
    main()
