import os

from indexation.extracteur import extract_file
from indexation.preprocesseur import preprocess
from indexation.indexeur import Indexeur

from modeles.vectoriel import Vectoriel
folder = "collections"
documents = []

names = []


# LECTURE DOCUMENTS

for file in os.listdir(folder):

    path = os.path.join(folder, file)

    text = extract_file(path)

    text = preprocess(text)

    documents.append(text)

    names.append(file)


# INDEXATION

indexeur = Indexeur()

indexeur.build_index(documents, names)

# REQUETE
query = input("Tapez votre requête: ")
query = preprocess(query)
query_vec = indexeur.transform_query(query)

# VECTORIEL

vectoriel = Vectoriel()

scores = vectoriel.cosine_search(
    query_vec,
    indexeur.get_matrix()
)


# RESULTATS

resultats = list(
    zip(names, scores)
)

resultats.sort(
    key=lambda x: x[1],
    reverse=True
)
print("\nRésultats:\n")

for name, score in resultats[:5]:

    print(name, "Score:", score)