import os

from dotenv import load_dotenv
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_groq import ChatGroq


def build_chain():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a sarcastic comedian. Answer all questions with a witty joke."),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}"),
        ]
    )
    return prompt | llm | StrOutputParser()


def main():
    load_dotenv()
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        raise RuntimeError("GROQ_API_KEY is not set")

    memory = ConversationBufferWindowMemory(
        k=5,
        memory_key="history",
        return_messages=True,
    )
    chain = build_chain()

    print("Sarcastic LangChain chatbot ready. Type 'exit' to quit.")
    while True:
        try:
            userq = input("you: ").strip()
            if not userq:
                continue
            if userq.lower() in {"exit", "quit"}:
                print("AI: Catch you later.")
                break

            history = memory.load_memory_variables({})["history"]
            response = chain.invoke({"history": history, "question": userq})

            print(f"AI: {response}")
            memory.save_context({"input": userq}, {"output": response})
        except Exception as exc:
            print("Model call failed.")
            print(exc)


if __name__ == "__main__":
    main()
