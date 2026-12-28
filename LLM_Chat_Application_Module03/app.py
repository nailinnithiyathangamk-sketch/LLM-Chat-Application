import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI, APIError, RateLimitError, AuthenticationError

app = Flask(__name__)

SYSTEM_DEFAULT = "You are a helpful AI assistant. Answer clearly and simply."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])
    instruction = (data.get("instruction") or SYSTEM_DEFAULT).strip()
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return jsonify({"error": "API key is not configured. Add OPENAI_API_KEY in the hosting environment."}), 503
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "Please enter a message."}), 400

    # Keep only valid user/assistant messages and limit history to control token usage.
    clean_messages = []
    for item in messages[-12:]:
        if isinstance(item, dict) and item.get("role") in ("user", "assistant"):
            content = str(item.get("content", ""))[:6000]
            if content.strip():
                clean_messages.append({"role": item["role"], "content": content})

    if not clean_messages or clean_messages[-1]["role"] != "user":
        return jsonify({"error": "The latest message must be from the user."}), 400

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": instruction[:2000]}] + clean_messages,
            temperature=0.7,
            max_tokens=500,
            response_format={"type": "json_object"} if data.get("json_mode") else {"type": "text"}
        )
        answer = response.choices[0].message.content or ""
        usage = response.usage
        return jsonify({
            "answer": answer,
            "usage": {
                "prompt_tokens": usage.prompt_tokens if usage else 0,
                "completion_tokens": usage.completion_tokens if usage else 0,
                "total_tokens": usage.total_tokens if usage else 0
            }
        })
    except AuthenticationError:
        return jsonify({"error": "Authentication failed. Check the API key configured on the server."}), 401
    except RateLimitError:
        return jsonify({"error": "Rate limit or billing limit reached. Check your API account and try again later."}), 429
    except APIError as exc:
        return jsonify({"error": f"LLM API error: {str(exc)[:250]}"}), 502
    except Exception:
        app.logger.exception("Unexpected chat error")
        return jsonify({"error": "Something went wrong. Please try again."}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
