import nltk
import string
from nltk.corpus import stopwords

nltk.download('stopwords')


def clean_text(text):
    text = text.lower()
    text = "".join([char for char in text if char not in string.punctuation])

    stop_words = stopwords.words('english')
    words = text.split()

    words = [word for word in words if word not in stop_words]

    return " ".join(words)