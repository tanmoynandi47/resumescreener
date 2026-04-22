import fitz
import spacy
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nlp = spacy.load("en_core_web_sm")
stop_words = set(stopwords.words('english'))


def extract_text_from_pdf(file_path):
    text = ""
    doc = fitz.open(file_path)

    for page in doc:
        text += page.get_text()

    return text
def clean_text_nltk(text):
    tokens = word_tokenize(text.lower())

    filtered = [
        word for word in tokens
        if word.isalnum() and word not in stop_words
    ]

    return " ".join(filtered)   
def process_text_spacy(text):
    doc = nlp(text)

    tokens = [
        token.lemma_.lower()
        for token in doc
        if not token.is_punct and not token.is_space
    ]

    return tokens
def extract_entities(text):
    doc = nlp(text)

    return [(ent.text, ent.label_) for ent in doc.ents]
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(text1, text2):
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([text1, text2])

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    return round(similarity * 100, 2)