print("=== NEW RUN ===")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def check_consistency(story_text, backstory_text, threshold=0.15):
    texts = [story_text, backstory_text]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform(texts)

    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    prediction = 1 if score >= threshold else 0

    return prediction, score


if __name__ == "__main__":
    story_text = load_text("story.txt")
    backstory_text = load_text("backstory.txt")

    prediction, score = check_consistency(story_text, backstory_text)

    print(f"Similarity Score: {score:.3f}")
    print("Prediction:", prediction)
