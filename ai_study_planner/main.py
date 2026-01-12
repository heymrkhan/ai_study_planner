"""
AI BASED STUDY PLANNER API
--------------------------------
Rule-based Artificial Intelligence system
that automatically decides:
- Study order
- Priority
- Difficulty
- Urgency
- Cognitive load
- Best study time
- Study strategy
- Allocated hours
- Detailed AI reasoning

Tech Stack:
- Python
- FastAPI
- Pydantic
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

# -------------------------------------------------
# AI KNOWLEDGE BASE (SUBJECT INTELLIGENCE)
# -------------------------------------------------

SUBJECT_AI_RULES = {
    "biology": {"difficulty": 4, "type": "theory"},
    "english": {"difficulty": 2, "type": "language"},
    "chemistry": {"difficulty": 4, "type": "conceptual"},
    "physics": {"difficulty": 5, "type": "numerical"},
    "urdu": {"difficulty": 2, "type": "language"},
    "math": {"difficulty": 5, "type": "numerical"},
    "islamiyat": {"difficulty": 2, "type": "theory"},
    "pakistan studies": {"difficulty": 3, "type": "theory"},
    "computer": {"difficulty": 4, "type": "technical"},
}

# -------------------------------------------------
# REQUEST & RESPONSE MODELS
# -------------------------------------------------

class SubjectInput(BaseModel):
    name: str
    deadline_days: int

class StudyRequest(BaseModel):
    total_hours: float
    subjects: List[SubjectInput]

class StudyResponse(BaseModel):
    order: int
    subject: str
    difficulty: str
    priority: str
    urgency: str
    cognitive_load: str
    best_time_to_study: str
    study_strategy: str
    allocated_hours: float
    ai_reason: str

# -------------------------------------------------
# AI ENGINE
# -------------------------------------------------

class AIStudyPlanner:

    # ---------- CORE ANALYSIS ----------
    def analyze_subject(self, subject: SubjectInput):
        key = subject.name.lower()

        rule = SUBJECT_AI_RULES.get(
            key,
            {"difficulty": 3, "type": "general"}
        )

        difficulty = rule["difficulty"]
        subject_type = rule["type"]

        # Priority from deadline
        if subject.deadline_days <= 3:
            priority = 5
        elif subject.deadline_days <= 5:
            priority = 4
        else:
            priority = 3

        # AI weight (decision brain)
        weight = (
            difficulty * 0.4 +
            priority * 0.4 +
            (1 / subject.deadline_days) * 10
        )

        return {
            "name": subject.name,
            "difficulty": difficulty,
            "priority": priority,
            "deadline": subject.deadline_days,
            "type": subject_type,
            "weight": weight
        }

    # ---------- MAIN PLAN GENERATION ----------
    def generate_plan(self, total_hours, subjects):
        analyzed = [self.analyze_subject(s) for s in subjects]

        # Sort by importance (study order)
        analyzed.sort(key=lambda x: x["weight"], reverse=True)

        total_weight = sum(s["weight"] for s in analyzed)
        plan = []

        for index, s in enumerate(analyzed, start=1):
            allocated_hours = (s["weight"] / total_weight) * total_hours

            difficulty_text = self.map_level(s["difficulty"])
            priority_text = self.map_level(s["priority"])
            urgency = self.get_urgency(s["deadline"])
            cognitive_load = self.get_cognitive_load(s["difficulty"])
            best_time = self.get_best_time(s["type"])
            strategy = self.get_study_strategy(s["type"])

            plan.append({
                "order": index,
                "subject": s["name"],
                "difficulty": difficulty_text,
                "priority": priority_text,
                "urgency": urgency,
                "cognitive_load": cognitive_load,
                "best_time_to_study": best_time,
                "study_strategy": strategy,
                "allocated_hours": round(allocated_hours, 2),
                "ai_reason": (
                    f"{s['name']} is placed at position {index} because it has "
                    f"{difficulty_text} difficulty and {urgency} urgency due to "
                    f"a deadline of {s['deadline']} days. "
                    f"This subject requires {cognitive_load} mental effort. "
                    f"As a {s['type']} subject, AI recommends studying it in the "
                    f"{best_time.lower()} using {strategy.lower()} for maximum efficiency."
                )
            })

        return plan

    # ---------- HELPERS ----------
    def map_level(self, value):
        if value >= 4:
            return "High"
        elif value == 3:
            return "Medium"
        else:
            return "Low"

    def get_urgency(self, deadline):
        if deadline <= 3:
            return "Very High"
        elif deadline <= 5:
            return "High"
        else:
            return "Normal"

    def get_cognitive_load(self, difficulty):
        if difficulty >= 5:
            return "Very Heavy"
        elif difficulty == 4:
            return "Heavy"
        elif difficulty == 3:
            return "Moderate"
        else:
            return "Light"

    def get_best_time(self, subject_type):
        if subject_type in ["numerical", "technical"]:
            return "Morning"
        elif subject_type == "conceptual":
            return "Afternoon"
        else:
            return "Evening"

    def get_study_strategy(self, subject_type):
        if subject_type == "numerical":
            return "Problem Solving Practice"
        elif subject_type == "technical":
            return "Hands-on Practice"
        elif subject_type == "conceptual":
            return "Concept Understanding with Examples"
        elif subject_type == "language":
            return "Reading and Writing Practice"
        else:
            return "Focused Reading"

# -------------------------------------------------
# FASTAPI APP
# -------------------------------------------------

app = FastAPI(title="AI Based Study Planner API")
planner = AIStudyPlanner()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate-plan", response_model=List[StudyResponse])
def generate_plan(request: StudyRequest):
    return planner.generate_plan(
        request.total_hours,
        request.subjects
    )

# -------------------------------------------------
# END OF FILE
# -------------------------------------------------
