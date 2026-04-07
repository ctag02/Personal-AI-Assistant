"""Email generation feature."""
from utils.common import generate_ai_response
from templates.prompts import EMAIL_PROMPTS


def generate_email(
    recipient: str,
    purpose: str,
    key_points: str,
    tone: str = "professional"
) -> str:
    """Generate professional email.
    
    Args:
        recipient: Email recipient name/title
        purpose: Email subject/purpose
        key_points: Main points to include
        tone: Email tone ('formal', 'casual', 'friendly', 'professional')
        
    Returns:
        Generated email text
    """
    if not recipient or not purpose or not key_points:
        raise ValueError("All fields (recipient, purpose, key_points) are required")
    
    # Get appropriate prompt template
    tone_key = tone.lower()
    if tone_key not in EMAIL_PROMPTS:
        tone_key = 'professional'
    
    prompt_config = EMAIL_PROMPTS[tone_key]
    prompt = prompt_config['template'].format(
        recipient=recipient,
        purpose=purpose,
        key_points=key_points
    )
    system_message = prompt_config['system']
    
    # Generate email
    try:
        email = generate_ai_response(prompt, system_message)
        return email
    except Exception as e:
        raise Exception(f"Email generation failed: {str(e)}")