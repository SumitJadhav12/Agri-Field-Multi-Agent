from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from typing import List
from config import GROQ_API_KEY

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3,
    api_key=GROQ_API_KEY,
    max_tokens=2048
)

def planner_agent(crop: str, location: str) -> List[str]:
    prompt = ChatPromptTemplate.from_template(
        """Break this farm monitoring request into 4 sub-tasks.

Crop: {crop}
Location: {location}

Return only a Python list of strings."""
    )
    response = llm.invoke(prompt.format(crop=crop, location=location))
    try:
        return eval(response.content.strip())
    except:
        return ["Crop Health Analysis", "Water Stress Detection", "Nutrient Deficiency", "Intervention Plan"]

def analysis_agent(field_data: str, history: str) -> str:
    # Strong compression to stay under token limit
    field_data = field_data[:400]
    history = history[:300] if history else "No previous history."

    prompt = ChatPromptTemplate.from_template(
        """Analyze the current crop health.

Crop & Location: {field_data}

Past History: {history}

Give short, clear analysis with confidence scores and key problems detected."""
    )
    response = llm.invoke(prompt.format(field_data=field_data, history=history))
    return response.content

def planner_agent_action(analysis: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """Create a practical farmer-friendly intervention plan.

Analysis: {analysis}

Suggest irrigation, fertilizer, pesticide and drone schedule in simple points."""
    )
    response = llm.invoke(prompt.format(analysis=analysis[:800]))
    return response.content