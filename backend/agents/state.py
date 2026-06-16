from typing import TypedDict, List, Dict, Any, Optional

class GraphState(TypedDict):
    task_id: int
    user_request: str
    plan: Optional[List[str]]
    research_findings: Optional[List[Dict[str, Any]]]
    insights: Optional[str]
    draft_report: Optional[str]
    final_report: Optional[str]
    feedback: Optional[str]
    current_agent: str
    status: str
