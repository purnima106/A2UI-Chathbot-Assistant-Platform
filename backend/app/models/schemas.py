from pydantic import BaseModel
from typing import List, Literal, Optional

class SummaryComponent(BaseModel):
    id: str
    type: Literal["summary"]
    title: str
    content: str

class CalendarItem(BaseModel):
    id: str
    title: str
    start: str
    end: str
    datetime: str  # ISO format
    description: Optional[str]

class CalendarComponent(BaseModel):
    id: str
    type: Literal["calendar"]
    title: str
    items: List[CalendarItem]

class TaskItem(BaseModel):
    id: str
    title: str
    status: Literal["todo", "done"]
    due_date: Optional[str]

class TaskListComponent(BaseModel):
    id: str
    type: Literal["task_list"]
    title: str
    items: List[TaskItem]


# ---------- Union ----------
A2UIComponent = SummaryComponent | CalendarComponent | TaskListComponent

#so guardrails will recognize this as a valid response type and allow it and reject rabdom UI making it strict and Enterprise ready


# ---------- Response ----------
class A2UIResponse(BaseModel):
    version: str
    components: List[A2UIComponent]