from utils.loggers import logger


def generate_response(name: str, classification: str):

    if classification == "Hot":

        response = f"""
Hi {name},

Thank you for reaching out regarding your AI requirements.

Our engineering team would be happy to schedule a short consultation to discuss implementation opportunities.

Would sometime this week work for a quick discussion?

Best Regards,
AI Solutions Team
"""

    elif classification == "Warm":

        response = f"""
Hi {name},

Thank you for your interest in AI solutions.

We would be happy to understand your requirements better and share possible approaches.

Best Regards,
AI Solutions Team
"""

    else:

        response = f"""
Hi {name},

Thank you for reaching out.

Our team will review your inquiry and get back to you shortly.

Best Regards,
AI Solutions Team
"""

    logger.info("Response generated")

    return response.strip()