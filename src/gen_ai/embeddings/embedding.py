# An embedding is a way of converting data (most commonly text, like words, sentences, or paragraphs) into a list of numbers (a vector) so that computers can understand its meaning and context.

# Why Embeddings Matter in GenAI (Especially LangChain & RAG)
# Normal database search (like SQL LIKE '%keyword%') only matches exact words. Embeddings enable semantic search (searching by meaning):

# You store documents as embeddings in a Vector Database (like ChromaDB, FAISS, Pinecone, or MongoDB Atlas Vector Search).

# When a user asks a question, you convert their question into an embedding too.

# You find the closest matches using math (usually cosine similarity), pull out the most relevant paragraphs, and hand them to your LLM so it can answer accurately without hallucinating.

# (This entire flow is the core of RAG — Retrieval-Augmented Generation.)

from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "Cricket is a bat-and-ball game played between two teams of eleven players on a field at the center of which is a 22-yard pitch with a wicket at each end, each comprising two bails balanced on three stumps.",
    "The batting side scores runs by striking the ball bowled at the wicket with the bat"
, "while the bowling and fielding side tries to prevent this and dismiss each player so they are out. Means of dismissal include being bowled, when the ball hits the stumps and dislodges the bails, and by the fielding side catching the ball after it is hit by the bat, but before it hits the ground.",
    "When ten batters have been dismissed, the innings ends and the teams swap roles. The game is adjudicated by two umpires, aided by a third umpire and match referee in international matches. They communicate with two off-field scorers who record the match's statistical information."]

vector = embeddings.embed_documents(texts )

# vector = embeddings.embed_query("What is cricket?")

print("Dimensions:", len(vector))   # 384
print("Sample:", vector[:5])