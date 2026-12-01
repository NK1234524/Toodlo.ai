from sentence_transformers import SentenceTransformer
import numpy as np
model = SentenceTransformer("BAAI/bge-small-en-v1.5")

def generate_embedding(text:str):
    embedding = model.encode(text)
    return embedding

def cosine_Similarity(embedding1 , embedding2):
    dot_product = np.dot(embedding1,embedding2)
    magnitude1 = np.linalg.norm(embedding1)
    magnitude2 = np.linalg.norm(embedding2)
    similarity = dot_product/(magnitude1*magnitude2)
    return similarity

def prepare_todo_text(title:str,description:str)->str:
    return f"{title}. {description}"


if __name__=="main":
    text1 = "Complete my DBMS assignment"
    text2 = "Finish my database coursework"
    text3 = "Buy Groceries for this week."

    embedding1 = generate_embedding(text1)
    embedding2 = generate_embedding(text2)
    embedding3 = generate_embedding(text3)

    Similarity = cosine_Similarity(embedding1,embedding2)
    Similarity2 = cosine_Similarity(embedding1,embedding3)
    Similarity3 = cosine_Similarity(embedding2,embedding3)

    print(Similarity)
    print(Similarity2)
    print(Similarity3)
