# 4. cluster_helper.py (유사 민원 판단 + 위치 검사)

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from models import SessionLocal, Complaint

model = SentenceTransformer("snunlp/KR-SBERT-V40K-klueNLI-augSTS")

def is_same_location(loc1: str, loc2: str) -> bool:
    return loc1.strip() == loc2.strip()

def get_similar_complaints_with_location(new_text, new_location, threshold=0.7):
    session = SessionLocal()
    complaints = session.query(Complaint).all()
    existing_texts = [c.content for c in complaints]
    existing_locations = [c.location for c in complaints]
    session.close()

    if not existing_texts:
        return []

    all_texts = [new_text] + existing_texts
    embeddings = model.encode(all_texts)

    new_embedding = embeddings[0].reshape(1, -1)
    existing_embeddings = embeddings[1:]
    similarities = cosine_similarity(new_embedding, existing_embeddings)[0]

    similar_complaints = []
    for i, score in enumerate(similarities):
        if score >= threshold and is_same_location(new_location, existing_locations[i]):
            similar_complaints.append({
                "text": existing_texts[i],
                "location": existing_locations[i],
                "score": round(float(score), 3)
            })

    return similar_complaints
