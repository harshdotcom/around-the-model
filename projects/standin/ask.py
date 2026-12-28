"""Ask any server that speaks the /v1/chat/completions format. Needs nothing but Python."""
import json, os, urllib.request

URL = os.environ.get("MODEL_URL", "http://127.0.0.1:8000/v1")
MODEL = os.environ.get("MODEL_NAME", "standin")
KEY = os.environ.get("MODEL_KEY", "not-needed")


def ask(messages, **options):
    body = json.dumps({"model": MODEL, "messages": messages, **options}).encode()
    request = urllib.request.Request(URL + "/chat/completions", body, {
        "Content-Type": "application/json", "Authorization": f"Bearer {KEY}"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return json.load(answer)


if __name__ == "__main__":
    shop = "Kaveri Books opens at 9 and closes at 20. Orders leave the warehouse within two days."
    result = ask([{"role": "system", "content": shop},
                  {"role": "user", "content": "When does an order leave?"}])
    print(result["choices"][0]["message"]["content"])
    print(result["usage"])
