from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# 모델 로드
model = SentenceTransformer("snunlp/KR-SBERT-V40K-klueNLI-augSTS")

def is_same_location(loc1: str, loc2: str) -> bool:
    return loc1.strip() == loc2.strip()

def get_similar_complaints_with_location(new_text, new_location, existing_texts, existing_locations, threshold=0.7):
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

# 테스트 입력
new_text = "강남역 앞 신호등 고장"
new_location = "강남역"

# 기존 민원들
existing_texts = [
    "강남역 앞 신호등 꺼짐",
    "동백역 쓰레기통 넘침",
    "강남역 횡단보도 버튼 고장"
]
existing_locations = [
    "강남역",
    "동백역",
    "강남역"
]

# 실행
results = get_similar_complaints_with_location(new_text, new_location, existing_texts, existing_locations)

if results:
    print(" 유사 민원 감지됨:")
    for r in results:
        print(f"[유사도: {r['score']}] {r['text']} (위치: {r['location']})")
else:
    print(" 유사 민원 없음.")
