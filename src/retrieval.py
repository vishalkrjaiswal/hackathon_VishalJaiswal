from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RetrievalEngine:

    def __init__(self):

        self.similarity_threshold = 0.20
        self.max_results = 3

    def retrieve(self, context):

        history = context["history"]
        current = context["message"]

        if history.empty:
            return []

        current_text = str(
            current.get("message_text", "")
        ).strip()

        if current_text == "":
            return []

        history_texts = (
            history["message_text"]
            .fillna("")
            .astype(str)
            .tolist()
        )

        corpus = history_texts + [current_text]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        vectors = vectorizer.fit_transform(corpus)

        similarities = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        ).flatten()

        scores = []

        for idx, (_, row) in enumerate(history.iterrows()):

            score = similarities[idx]

            # ---------------- Business Bonus ----------------

            if (
                row["business_id"] == current["business_id"]
                and str(row["business_id"]) != "nan"
            ):
                score += 0.30

            # ---------------- Sender Bonus ----------------

            if (
                row["sender_user_id"]
                == current["sender_user_id"]
                and str(row["sender_user_id"]) != "nan"
            ):
                score += 0.20

            # ---------------- Group Bonus ----------------

            if (
                row["group_id"] == current["group_id"]
                and str(row["group_id"]) != "nan"
            ):
                score += 0.20

            scores.append(
                (
                    row["message_id"],
                    score
                )
            )

        scores.sort(
            key=lambda x: x[1],
            reverse=True
        )

        evidence = []

        for msg_id, score in scores:

            if score < self.similarity_threshold:
                continue

            evidence.append(msg_id)

            if len(evidence) >= self.max_results:
                break

        return evidence