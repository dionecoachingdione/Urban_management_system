# core/faq_utils.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

FAQS = []
FAQ_ANSWERS = []

def train_sklearn_model():
    global vectorizer, faq_vectors, FAQS, FAQ_ANSWERS
    # Load FAQs from database
    from .models import ChatbotFAQ
    faqs = ChatbotFAQ.objects.all()
    FAQS = [faq.question for faq in faqs]
    FAQ_ANSWERS = [faq.answer for faq in faqs]

    # Train model
    vectorizer = TfidfVectorizer()
    faq_vectors = vectorizer.fit_transform(FAQS)

    print("✅ Sklearn chatbot model trained")