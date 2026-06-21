from flask import Flask, render_template, request, jsonify

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

import torch
import re

app = Flask(__name__)

MODEL_PATH = "model_indobert"

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_PATH
)

model.eval()

label_map = {
    0: "Bahagia 😊",
    1: "Sedih 😢",
    2: "Marah 😡",
    3: "Netral 😐"
}

engagement_data = {
    "Bahagia 😊": 74286,
    "Sedih 😢": 79453,
    "Marah 😡": 63844,
    "Netral 😐": 77599
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    caption = data["caption"]

    inputs = tokenizer(
        caption,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.softmax(
        outputs.logits,
        dim=1
    )[0]

    pred = torch.argmax(
        probs
    ).item()

    print("="*50)
    print("Caption:", caption)
    print("Logits :", outputs.logits)
    print("Probs  :", probs)
    print("Pred   :", pred)
    print("="*50)


    emotion = label_map[pred]

    confidence = round(
        probs[pred].item() * 100,
        2
    )

    word_count = len(
        caption.split()
    )

    hashtag_count = len(
        re.findall(r"#\w+", caption)
    )

    mention_count = len(
        re.findall(r"@\w+", caption)
    )

    return jsonify({

        "emotion": emotion,

        "confidence": confidence,

        "engagement":
        engagement_data[emotion],

        "word_count":
        word_count,

        "caption_length":
        len(caption),

        "hashtag_count":
        hashtag_count,

        "mention_count":
        mention_count,

        "scores": {

            "Bahagia":
            round(probs[0].item()*100,2),

            "Sedih":
            round(probs[1].item()*100,2),

            "Marah":
            round(probs[2].item()*100,2),

            "Netral":
            round(probs[3].item()*100,2)
        }
    })


if __name__ == "__main__":
    app.run(debug=True)