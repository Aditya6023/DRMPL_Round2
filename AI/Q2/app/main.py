from fastapi import FastAPI, HTTPException

from models.lead_schema import LeadRequest
from services.preprocessing import preprocess_text, validate_input
from services.classifier import classify_lead
from services.response_generator import generate_response
from services.fallback_handler import fallback_response

from utils.logger import logger

app = FastAPI(
    title="AI Lead Qualification System",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Lead Qualification System Running"
    }


@app.post("/api/leads")
def process_lead(lead: LeadRequest):

    try:

        logger.info("Lead received")

        cleaned_message = preprocess_text(lead.message)

        if not validate_input(cleaned_message):
            raise HTTPException(
                status_code=400,
                detail="Invalid input"
            )

        classification_result = classify_lead(cleaned_message)

        generated_response = generate_response(
            name=lead.name,
            classification=classification_result["classification"]
        )

        review_required = classification_result["confidence"] < 0.6

        return {
            "status": "success",
            "classification": classification_result["classification"],
            "confidence": classification_result["confidence"],
            "reason": classification_result["reason"],
            "review_required": review_required,
            "generated_response": generated_response
        }

    except Exception as e:

        logger.error(f"Pipeline failure: {str(e)}")

        return fallback_response()
