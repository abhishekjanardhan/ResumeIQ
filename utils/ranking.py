from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_candidates(job_desc, resumes):

    docs = [job_desc]

    docs.extend(resumes)

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(docs)

    scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    return scores