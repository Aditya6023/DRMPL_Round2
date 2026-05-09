from utils.logger import logger


def fallback_response():

    logger.warning("Fallback triggered")

    return {
        "status": "fallback",
        "classification": "Unknown",
        "confidence": 0.0,
        "response": "Thank you for reaching out. Our team will contact you shortly."
    }