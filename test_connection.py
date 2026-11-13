"""Step 2 check: can we load the key and talk to Groq?"""
import os
from dotenv import load_dotenv
from groq import Groq

# 1. Read .env and put GROQ_API_KEY into the environment
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("No GROQ_API_KEY found. Check .env is in this folder and the line has no quotes or spaces.")
    raise SystemExit(1)

print(f"Key loaded (starts with {api_key[:4]}..., length {len(api_key)})")

client = Groq(api_key=api_key)

# 2. Ask Groq which models this key can use (names change over time)
try:
    models = sorted(m.id for m in client.models.list().data)
    print("\nModels available to you:")
    for m in models:
        print("  -", m)
except Exception as e:
    print("Couldn't reach Groq:", e)
    raise SystemExit(1)

# 3. Send one tiny test message
MODEL =  "openai/gpt-oss-20b"  #reasoning model
try:
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Reply with exactly: connection works"}],
        max_tokens=300,
    )
    print(f"\n{MODEL} says:", reply.choices[0].message.content)
except Exception as e:
    print(f"\nKey works, but the test call to {MODEL} failed: {e}")
    print("Send me the model list above and we'll pick another.")
