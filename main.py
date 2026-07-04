from flask import Flask, render_template, request
from model import train_model
from preprocess import clean_text

app = Flask(__name__)

model, vectorizer = train_model()

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = ""

    if request.method == 'POST':
        text = request.form['news']
        cleaned = clean_text(text)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]

    return render_template('index.html', prediction=prediction)


if __name__ == '__main__':
    app.run(debug=True)
