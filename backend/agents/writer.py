from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from backend.agents.state import GraphState
from backend.core.config import settings

class ReportOutput(BaseModel):
    report: str = Field(description="The final drafted report formatted in Markdown.")

def writer_node(state: GraphState):
    print(f"--- WRITER AGENT for Task {state['task_id']} ---")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5, openai_api_key=settings.OPENAI_API_KEY)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert Content Writer. Your job is to take the insights provided by the Analyst and draft a highly professional, well-structured, and comprehensive report in Markdown format."),
        ("user", "User Request: {user_request}\n\nInsights:\n{insights}\n\nReviewer Feedback (if any):\n{feedback}")
    ])
    
    writer = prompt | llm.with_structured_output(ReportOutput)
    
    response = writer.invoke({
        "user_request": state["user_request"],
        "insights": state["insights"],
        "feedback": state.get("feedback", "None")
    })
    
    return {"draft_report": response.report, "current_agent": "writer"}
