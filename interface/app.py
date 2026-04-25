import tkinter as tk
import os

from indexation.extracteur import extract_file
from indexation.preprocesseur import preprocess
from indexation.indexeur import Indexeur

from modeles.vectoriel import Vectoriel
from modeles.booleen_classique import BooleanClassique
from modeles.booleen_etendu import BooleanEtendu
from modeles.flou_lukasiewicz import Lukasiewicz
from modeles.flou_kraft import Kraft


# -------- Chargement documents --------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

folder = os.path.join(BASE_DIR, "collections")

documents = []
names = []

for file in os.listdir(folder):

    path = os.path.join(folder, file)

    text = extract_file(path)

    text = preprocess(text)

    documents.append(text)

    names.append(file)


# -------- INDEXATION --------

indexeur = Indexeur()
indexeur.build_index(documents, names)

vectoriel = Vectoriel()
booleen = BooleanClassique()
booleenE = BooleanEtendu()
flouL = Lukasiewicz()
flouK = Kraft()


# -------- Fonction update menu --------

def update_vect_menu(value=None):

    if model_var.get() == "Vectoriel":

        menu_vect.grid()

    else:

        menu_vect.grid_remove()


# -------- Fonction recherche --------

def lancer_recherche():

    query = entry.get()

    modele = model_var.get()

    type_vect = vect_var.get()

    text_result.delete(1.0, tk.END)

    query_p = preprocess(query)

    query_vec = indexeur.transform_query(query_p)

    matrix = indexeur.get_matrix()


    # -------- VECTORIEL --------

    if modele == "Vectoriel":

        if type_vect == "Cosinus":

            scores = vectoriel.cosine(
                query_vec,
                matrix
            )

        elif type_vect == "Produit Scalaire":

            scores = vectoriel.produit_scalaire(
                query_vec,
                matrix
            )

        elif type_vect == "Euclidienne":

            scores = vectoriel.euclidienne(
                query_vec,
                matrix
            )

        elif type_vect == "Jaccard":

            scores = vectoriel.jaccard(
                query_vec,
                matrix
            )

        elif type_vect == "Dice":

            scores = vectoriel.dice(
                query_vec,
                matrix
            )

        elif type_vect == "Overlap":

            scores = vectoriel.overlap(
                query_vec,
                matrix
            )

        resultats = list(zip(names, scores))

        resultats.sort(
            key=lambda x: x[1],
            reverse=True
        )

        for name, score in resultats[:5]:

            text_result.insert(
                tk.END,
                name + "  Score: "
                + str(score) + "\n"
            )


    # -------- BOOLEEN CLASSIQUE --------

    elif modele == "Booléen Classique":

        res = booleen.search(

         query_p,

          documents

)

        for i, score in res[:5]:

           text_result.insert(

              tk.END,

              names[i]

        + " Score: "

        + str(score)

        + "\n"

    )


    # -------- BOOLEEN ETENDU --------

    elif modele == "Booléen Etendu":

        res = booleenE.search(
            query_p,
            documents
        )

        for i, score in res[:5]:

            text_result.insert(
                tk.END,
                names[i]
                + " Score: "
                + str(score) + "\n"
            )


    # -------- FLOU LUKASIEWICZ --------

    elif modele == "Flou Lukasiewicz":

        res = flouL.search(
            query_p,
            documents
        )

        for i, score in res[:5]:

            text_result.insert(
                tk.END,
                names[i]
                + " Score: "
                + str(score) + "\n"
            )


    # -------- FLOU KRAFT --------

    elif modele == "Flou Kraft":

        res = flouK.search(
            query_p,
            documents
        )

        for i, score in res[:5]:

            text_result.insert(
                tk.END,
                names[i]
                + " Score: "
                + str(score) + "\n"
            )


# -------- INTERFACE --------

# -------- INTERFACE DESIGN --------

# -------- INTERFACE DESIGN AMELIORE --------

root = tk.Tk()

root.title("Mini Projet SRI")

root.geometry("850x560")

root.configure(bg="#e6f0ff")


# -------- TITRE --------

title_label = tk.Label(
    root,
    text="Système de Recherche d'Information",
    font=("Arial", 18, "bold"),
    fg="#003366",
    bg="#e6f0ff"
)

title_label.pack(pady=15)


# -------- FRAME PRINCIPAL --------

main_frame = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="groove"
)

main_frame.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)


# -------- REQUETE --------

frame_query = tk.Frame(
    main_frame,
    bg="white"
)

frame_query.pack(pady=10)


label_query = tk.Label(
    frame_query,
    text="Requête :",
    font=("Arial", 12, "bold"),
    bg="white"
)

label_query.grid(row=0, column=0, padx=5)


entry = tk.Entry(
    frame_query,
    width=50,
    font=("Arial", 12),
    bd=2,
    relief="solid"
)

entry.grid(row=0, column=1, padx=10)


# -------- MODELES --------

frame_models = tk.Frame(
    main_frame,
    bg="white"
)

frame_models.pack(pady=10)


label_model = tk.Label(
    frame_models,
    text="Modèle :",
    font=("Arial", 12, "bold"),
    bg="white"
)

label_model.grid(row=0, column=0, padx=5)


model_var = tk.StringVar()
model_var.set("Vectoriel")

menu_model = tk.OptionMenu(
    frame_models,
    model_var,
    "Vectoriel",
    "Booléen Classique",
    "Booléen Etendu",
    "Flou Lukasiewicz",
    "Flou Kraft",
    command=update_vect_menu
)

menu_model.config(width=18)

menu_model.grid(row=0, column=1, padx=10)


label_vect = tk.Label(
    frame_models,
    text="Type :",
    font=("Arial", 12, "bold"),
    bg="white"
)

label_vect.grid(row=0, column=2, padx=5)


vect_var = tk.StringVar()
vect_var.set("Cosinus")

menu_vect = tk.OptionMenu(
    frame_models,
    vect_var,
    "Cosinus",
    "Produit Scalaire",
    "Euclidienne",
    "Jaccard",
    "Dice",
    "Overlap"
)

menu_vect.config(width=18)

menu_vect.grid(row=0, column=3, padx=10)


# -------- BOUTONS --------

frame_buttons = tk.Frame(
    main_frame,
    bg="white"
)

frame_buttons.pack(pady=10)


btn_search = tk.Button(
    frame_buttons,
    text="🔍 Search",
    font=("Arial", 12, "bold"),
    bg="#0066cc",
    fg="white",
    width=15,
    command=lancer_recherche
)

btn_search.grid(row=0, column=0, padx=10)


# bouton Clear (جديد)

def clear_text():

    entry.delete(0, tk.END)

    text_result.delete(1.0, tk.END)


btn_clear = tk.Button(
    frame_buttons,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="#999999",
    fg="white",
    width=15,
    command=clear_text
)

btn_clear.grid(row=0, column=1, padx=10)


# -------- RESULTATS --------

frame_results = tk.Frame(
    main_frame,
    bg="white",
    bd=2,
    relief="sunken"
)

frame_results.pack(
    pady=10,
    padx=10,
    fill="both",
    expand=True
)


label_results = tk.Label(
    frame_results,
    text="Résultats",
    font=("Arial", 13, "bold"),
    fg="#003366",
    bg="white"
)

label_results.pack(pady=5)


text_result = tk.Text(
    frame_results,
    height=18,
    width=95,
    font=("Consolas", 11),
    bd=2,
    relief="flat"
)

text_result.pack(
    pady=5,
    padx=5,
    fill="both",
    expand=True
)


root.mainloop()