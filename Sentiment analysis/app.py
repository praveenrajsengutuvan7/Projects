from flask import Flask, render_template, request
from textblob import TextBlob
import nltk

# Ensure these resources are downloaded the first time the app runs
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('punkt')
    nltk.download('averaged_perceptron_tagger')

app = Flask(__name__)

def get_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity, subjectivity

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    entered_text = ""
    if request.method == "POST":
        entered_text = request.form["user_text"]
        sentiment, polarity, subjectivity = get_sentiment(entered_text)
        result = {
            "sentiment": sentiment,
            "polarity": f"{polarity:.3f}",
            "subjectivity": f"{subjectivity:.3f}"
        }
    return render_template("index.html", result=result, entered_text=entered_text)

if __name__ == "__main__":
    app.run(debug=True)
