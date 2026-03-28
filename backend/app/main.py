from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import time

from app.schemas import QueryRequest
from app.services.classifier import classify_query
from app.services.router import choose_model
from app.services.llm import call_model
from app.services.metrics import calculate_cost, efficiency_score
from app.schemas import FeedbackRequest
from app.services.feedback import log_feedback
from app.services.learning import update_prompt_from_feedback

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "AI Router Backend Running 🚀"}


@app.post("/ask")
def ask_ai(req: QueryRequest):
    start = time.time()
    query = req.query

    try:
        # 🔥 1. MODEL SELECTION (Manual vs Auto)
        if req.model != "auto":
            model = req.model
            complexity = "manual"
        else:
            complexity = classify_query(query)
            model = choose_model(complexity)

        # 🔥 2. CALL MODEL WITH CONTROLLED RESPONSE STYLE
        answer = call_model(model, query, complexity)

        # 🔥 3. ADD SMART UX PREFIX (VERY IMPORTANT FOR DEMO)
        prefix = ""

        if complexity == "simple":
            prefix = "⚡ Fast response (simple query)\n\n"

        elif complexity == "moderate":
            prefix = "📘 Balanced explanation\n\n"

        elif complexity == "advanced":
            prefix = "🧠 Advanced reasoning applied\n\n"

        elif complexity == "complex":
            prefix = "🚀 Deep analysis using powerful model\n\n"

        elif complexity == "manual":
            prefix = f"🎯 Using user-selected model ({model})\n\n"

        final_answer = prefix + answer

        # 🔥 4. METRICS
        latency = int((time.time() - start) * 1000)
        cost = calculate_cost(model)
        efficiency = efficiency_score(complexity, model)

        return {
            "answer": final_answer,
            "model": model,
            "complexity": complexity,
            "latency": latency,
            "cost": cost,
            "efficiency": efficiency
        }

    except Exception as e:
        print("❌ ERROR:", e)

        return {
            "answer": "Something went wrong while processing your request.",
            "model": "error",
            "complexity": "error",
            "latency": 0,
            "cost": 0,
            "efficiency": 0
        }
    
@app.post("/feedback")
def feedback(req: FeedbackRequest):
    try:
        data = req.dict()

        # log feedback
        log_feedback(data)

        # 🔥 LEARNING STEP
        update_prompt_from_feedback(data)

        return {
            "status": "success",
            "message": "Feedback recorded & learning applied"
        }

    except Exception as e:
        print("❌ Feedback error:", e)

        return {
            "status": "error",
            "message": "Failed"
        }