import anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

documents = [
    "Our return window is 30 days from the date of delivery. Items must be unused.",
    "Standard shipping takes 5-7 business days. Express shipping takes 1-2 business days.",
    "We offer a price match guarantee. If you find a lower price within 14 days, we refund the difference.",
    "Our customer support hours are Monday to Friday, 9am to 6pm IST."
]

def retrieve(question, documents):
    # score each document by how many question-words it contains
    question_words = set(question.lower().split())
    best_doc = ""
    best_score = 0
    for doc in documents:
        doc_words = set(doc.lower().split())
        overlap = len(question_words & doc_words)  # shared words
        if overlap > best_score:
            best_score = overlap
            best_doc = doc
    return best_doc

def answer_question(question):
    relevant_doc = retrieve(question, documents)

    prompt = f"""Answer the customer's question using ONLY the information below.
If the information doesn't contain the answer, say you don't know.

Information: {relevant_doc}

Question: {question}"""

    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

# test it
print(answer_question("How long do I have to return an item?"))

q = "What are your support hours?"
print("RETRIEVED:", retrieve(q, documents))
print("ANSWER:", answer_question(q))