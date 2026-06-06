from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-practice!")
    # print(os.getenv("OPENAI_API_KEY"))

    information = "India"
    summary_template = """Given the information {information} tell a joke about it."""

    summary_prompt_temaplate = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    # llm = ChatOpenAI(model="gpt-3.5-turbo",temperature=0)
    #Swap with ollama
    llm = ChatOllama(model="gemma3", temperature=0)
    
    chain = summary_prompt_temaplate | llm
    response = chain.invoke(input={"information": information} )
    print(response.content)

if __name__ == "__main__":
    main()
