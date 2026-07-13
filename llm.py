from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

from schema import Prescription
from prompt import get_prompt
import os
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = ChatMistralAI(
    model="mistral-large-latest"
)

structured_llm = llm.with_structured_output(Prescription)


def analyze_prescription(text):

    prompt = get_prompt(text)

    result = structured_llm.invoke(prompt)

    return result