import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from preprocess import clean_text

questions = []
answers = []

with open("details.txt", "r", encoding="utf-8") as f:
    for line in f:
        q, a = line.strip().split("\t")
        questions.append(clean_text(q))
        answers.append(a)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("chatbot_model.pkl", "wb") as f:
    pickle.dump((X, answers), f)

print("✅ Training complete")
