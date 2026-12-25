import torch
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def health():
    return jsonify(
        status="ok",
        torch=torch.__version__,
        cuda=torch.cuda.is_available(),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
