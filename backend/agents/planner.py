from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from typing import List
from backend.agents.state import GraphState
from backend.core.config import settings

class PlanOutput(BaseModel):
    steps: List[str] = Field(description="List of steps to accomplish the user request.")

def planner_node(state: GraphState):
    print(f"--- PLANNER AGENT for Task {state['task_id']} ---")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, openai_api_key=settings.OPENAI_API_KEY)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert AI Planner. Your job is to break down the user's request into a logical, sequential plan. Keep the steps high-level and focus on research, analysis, writing, and reviewing."),
        ("user", "User Request: {user_request}")
    ])
    
    planner = prompt | llm.with_structured_output(PlanOutput)
    
    response = planner.invoke({"user_request": state["user_request"]})
    
    return {"plan": response.steps, "current_agent": "planner", "status": "IN_PROGRESS"}
