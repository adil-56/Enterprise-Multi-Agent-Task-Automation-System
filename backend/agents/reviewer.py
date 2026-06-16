from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from backend.agents.state import GraphState
from backend.core.config import settings

class ReviewOutput(BaseModel):
    approved: bool = Field(description="Whether the report meets all quality standards.")
    feedback: str = Field(description="Constructive feedback if rejected, or 'Approved' if accepted.")
    final_report: str = Field(description="The fully polished final report if approved, otherwise empty string.")

def reviewer_node(state: GraphState):
    print(f"--- REVIEWER AGENT for Task {state['task_id']} ---")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, openai_api_key=settings.OPENAI_API_KEY)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert Editor and Reviewer. Evaluate the draft report against the original user request. If it is excellent, approve it and provide the final polished version. If it lacks detail or formatting, reject it and provide specific feedback for the Writer."),
        ("user", "User Request: {user_request}\n\nDraft Report:\n{draft_report}")
    ])
    
    reviewer = prompt | llm.with_structured_output(ReviewOutput)
    
    response = reviewer.invoke({
        "user_request": state["user_request"],
        "draft_report": state["draft_report"]
    })
    
    if response.approved:
        return {"status": "COMPLETED", "final_report": response.final_report, "current_agent": "reviewer", "feedback": "Approved"}
    else:
        return {"status": "REJECTED", "feedback": response.feedback, "current_agent": "reviewer"}

def review_router(state: GraphState):
    # Route back to writer if rejected
    if state["status"] == "REJECTED":
        return "writer"
    return "end"
