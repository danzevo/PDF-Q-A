from openai import OpenAI
from database.chroma_db import query_db

# Connect to LM Studio's Local Server instead of actual OpenAI
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio" # LM Studio still requires this fake key parameter to work
)

def answer_question(question: str, namespace: str) -> str:
    # 1. Search the database for the best chunks
    print(f"🔎 Searching context for user: {namespace}")
    relevant_chunks = query_db("my_pdf_collection", question, namespace)

    # 2. Mash the chunks together into one big string
    context_text = "\n\n".join(relevant_chunks)

    # 3. Create the prompt for the AI
    system_prompt = f"""
    you are a helpful assistant. use ONLY the following context to answer the user's question.
    if the context does not contain the answer, politely say "I don't know based on the document."

    context:{context_text}
    """

    # 4. Ask LM Studio!
    print("🧠 Asking LM Studio for an answer...")
    response = client.chat.completions.create(
        model="local-model",# LM Studio ignores this and uses whatever model you have loaded!
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0.3 # Keep it low so the AI doesn't hallucinate fake information!
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    try:
        # Change this question to something relevant to your specific PDF!
        my_question = "What is the main topic of the document?"
        print(f"Question: {my_question}")

        answer = answer_question(my_question)

        print("\n--- Answer ---")
        print(answer)
    except Exception as e:
        print(f"❌ Error: {e}\n(Did you remember to start the LM Studio Local Server?)")
