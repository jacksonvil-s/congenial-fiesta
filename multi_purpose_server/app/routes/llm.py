import requests
from flask import Blueprint, jsonify, request, render_template, Response, stream_with_context

bp = Blueprint("llm", __name__, url_prefix="/llm")

OLLAMA_URL = "http://ollama:11434/api/generate"  # inside Docker network

# GET route for HTML
@bp.route("/", methods=["GET"])
def llm_page():
    return render_template("llm.html")

# POST route for LLM
@bp.route("/generate", methods=["POST"])
def llm_generate():
    data = request.json
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({"response": "No prompt provided."}), 400

    try:
        payload = {
            "model": "llama3.2:3b",
            "prompt": prompt,
            "stream": True,
            "timeout": 300
        }

        response = requests.post(OLLAMA_URL, json=payload, stream=True, timeout=60)
        response.raise_for_status()

        import json
        def generate():
            try:
                for line in response.iter_lines(decode_unicode=True):
                    if line:
                        try:
                            data = json.loads(line)
                            if "response" in data:
                                yield data["response"]
                        except Exception:
                            continue
            except requests.RequestException:
                yield "Error during streaming."

        return Response(stream_with_context(generate()), content_type='text/plain')

    except requests.Timeout:
        return jsonify({"response": "Timeout. Try sending a shorter message or simplifying your context."}), 504
    except requests.RequestException as e:
        return jsonify({"response": f"Error contacting Ollama: {e}"}), 500