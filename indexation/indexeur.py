from sklearn.feature_extraction.text import TfidfVectorizer


class Indexeur:

    def __init__(self):

        self.vectorizer = TfidfVectorizer()

        self.tfidf_matrix = None

        self.documents = []

        self.file_names = []

    def build_index(self, docs, names):

        self.documents = docs

        self.file_names = names

        self.tfidf_matrix = self.vectorizer.fit_transform(docs)

    def transform_query(self, query):

        return self.vectorizer.transform([query])

    def get_matrix(self):

        return self.tfidf_matrix