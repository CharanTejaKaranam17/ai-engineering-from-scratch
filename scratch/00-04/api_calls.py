import json
import os
import urllib.error
import urllib.request
from dotenv import load_dotenv
import anthropic

load_dotenv()  # loads repo-root .env if present; shell env vars still take precedence

MODEL = os.environ.get("LLM_MODEL", "claude-sonnet-5")
PROMPT = "What is a neural network in one sentence?"


def call_with_sdk():
    try:
        client = anthropic.Anthropic()
        response = client.messages.create(
            model=MODEL,
            max_tokens=256,
            messages=[{"role": "user", "content": PROMPT}],
        )
        print("SDK text   :", response.content[0].text)
        print("SDK usage  :", f"{response.usage.input_tokens} in, {response.usage.output_tokens} out")
        print("SDK stop   :", response.stop_reason)
        print("SDK full   :", response.model_dump())
    except anthropic.APIStatusError as e:
        print(f"SDK error  : HTTP {e.status_code} ({type(e).__name__})")
        print("SDK body   :", e.body)
    except Exception as e:
        print(f"SDK error  : {type(e).__name__}: {e}")


def call_raw_http():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Raw HTTP   : ANTHROPIC_API_KEY is unset")
        return

    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
    }
    body = json.dumps({
        "model": MODEL,
        "max_tokens": 256,
        "messages": [{"role": "user", "content": PROMPT}],
    }).encode()

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode())
            print("Raw text   :", result["content"][0]["text"])
            print("Raw usage  :", f"{result['usage']['input_tokens']} in, {result['usage']['output_tokens']} out")
            print("Raw stop   :", result.get("stop_reason"))
            print("Raw full   :", result)
    except urllib.error.HTTPError as e:
        err_body = e.read().decode(errors="replace")
        print(f"Raw error  : HTTP {e.code} {e.reason}")
        print("Raw body   :", err_body)


if __name__ == "__main__":
    print(f"=== Lesson 04 API Comparison (model={MODEL}) ===\n")
    print("1. Anthropic Python SDK:")
    call_with_sdk()
    print("\n2. Raw HTTP (urllib.request):")
    call_raw_http()
