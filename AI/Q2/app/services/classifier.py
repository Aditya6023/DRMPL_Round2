from utils.logger import logger

HOT_KEYWORDS = [
    "urgent",
    "budget approved",
    "deployment",
    "enterprise",
    "production"
]

WARM_KEYWORDS = [
    "exploring",
    "considering",
    "researching"
]


def classify_lead(message: str):

    message = message.lower()

    hot_score = sum(keyword in message for keyword in HOT_KEYWORDS)
    warm_score = sum(keyword in message for keyword in WARM_KEYWORDS)

    if hot_score >= 2:
        classification = "Hot"
        confidence = 0.92
        reason = "High urgency and strong business intent detected"

    elif warm_score >= 1:
        classification = "Warm"
        confidence = 0.74
        reason = "Moderate interest with exploratory intent"

    else:
        classification = "Cold"
        confidence = 0.55
        reason = "Low business urgency detected"

    logger.info(f"Lead classified as {classification}")

    return {
        "classification": classification,
        "confidence": confidence,
        "reason": reason
    }