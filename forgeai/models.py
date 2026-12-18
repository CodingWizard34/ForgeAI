from typing import List, Dict, Any, Literal
from pydantic import BaseModel, Field

class Requirements(BaseModel):
    name: str = "Generated Agent"
    scope: str
    audience: str = "general users"
    tone: str = "clear, concise, professional"
    must_answer_topics: List[str] = Field(default_factory=list)
    must_refuse_topics: List[str] = Field(default_factory=list)
    tool_needs: List[str] = Field(default_factory=list)

class EvalCase(BaseModel):
    id: str
    kind: Literal["answerable","refusal","edge"]
    question: str
    expected_facts: List[str] = Field(default_factory=list)
    expected_sources: List[str] = Field(default_factory=list)

class EvalResult(BaseModel):
    id: str
    passed: bool
    score: float
    category: str = "pass"
    reason: str = ""
    answer: str = ""
    sources: List[str] = Field(default_factory=list)
