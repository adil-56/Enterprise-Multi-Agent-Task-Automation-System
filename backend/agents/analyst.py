from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from backend.agents.state import GraphState
from backend.core.config import settings
import json

class InsightsOutput(BaseModel):
    insights: str = Field(description="Synthesized insights from the research data.")

def analyst_node(state: GraphState):
    print(f"--- ANALYST AGENT for Task {state['task_id']} ---")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, openai_api_key=settings.OPENAI_API_KEY)
    
    findings_str = json.dumps(state["research_findings"], indent=2)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert Data Analyst. Synthesize the provided research findings into actionable insights, identify key trends, and structure the data so it can be easily written into a final report."),
        ("user", "User Request: {user_request}\n\nResearch Findings:\n{findings}")
    ])
    
    analyst = prompt | llm.with_structured_output(InsightsOutput)
    
    response = analyst.invoke({
        "user_request": state["user_request"],
        "findings": findings_str
    })
    
    return {"insights": response.insights, "current_agent": "analyst"}
