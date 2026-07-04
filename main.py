from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


prompt = PromptTemplate.from_template(
    "You are a helpful tutor. Answer simply:\n\nQuestion: {question}"
)



llm = ChatOllama(model="llama3.2")

chain = prompt | llm

response = chain.invoke({"question": "What is a vector database?"})

print(response.content)


