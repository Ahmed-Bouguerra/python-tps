from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate


# LangChain Example using Ollama (local LLM)
# Make sure Ollama is installed: https://ollama.com
# Then run: ollama pull llama3.2



# Initialize the local LLM via Ollama
llm = OllamaLLM(model="llama3.2")

# Create a prompt template
prompt = ChatPromptTemplate.from_template(
    "Answer the following question clearly and concisely: {question}"
)

# Chain: prompt -> llm
chain = prompt | llm


def ask(question: str):
    print(f"\nQuestion: {question}")
    print("Answer:", end=" ")
    result = chain.invoke({"question": question})
    print(result)


if __name__ == "__main__":
    ask("What is Python?")
    ask("What is LangChain used for?")
    ask("Explain what a Large Language Model is in simple terms.")
