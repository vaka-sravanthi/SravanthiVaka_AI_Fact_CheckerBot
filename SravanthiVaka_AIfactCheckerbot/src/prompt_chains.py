from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import SystemMessage, HumanMessage
MODEL_NAME = "gemini-2.5-pro"  
API_KEY = "Your_epi_key"
def make_llm():
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=API_KEY,
        convert_system_message_to_human=True
    )

def initial_response(llm, claim: str):
    sys = SystemMessage(content="You are an AI fact-checker.")
    usr = HumanMessage(content=f"Check this claim: {claim}")
    return llm([sys, usr]).content.strip()

def extract_assumptions(llm, claim: str, initial: str):
    usr = HumanMessage(content=f"From this initial response, list all assumptions: {initial}")
    response = llm([usr])
    return [a.strip() for a in response.content.split("\n") if a.strip()]

def judge_assumption(llm, assumption: str, results: list):
    content = f"Judge if this assumption is true: {assumption}\nUsing these results: {results}"
    usr = HumanMessage(content=content)
    response = llm([usr])
    return response.content.strip()

def final_synthesis(llm, claim: str, initial: str, judgments: list, results: list):
    content = (
        f"Claim: {claim}\n"
        f"Initial Response: {initial}\n"
        f"Judgments: {judgments}\n"
        f"Collected Results: {results}\n"
        "Provide a final synthesized answer."
    )
    usr = HumanMessage(content=content)
    response = llm([usr])
    return response.content.strip()
