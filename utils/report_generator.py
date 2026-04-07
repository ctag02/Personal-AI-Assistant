"""Report generation feature."""
from utils.common import generate_ai_response
from templates.prompts import REPORT_PROMPTS


def generate_report(
    title: str,
    purpose: str,
    content: str,
    report_type: str = "general"
) -> str:
    """Generate structured report.
    
    Args:
        title: Report title
        purpose: Report purpose/objective
        content: Main content/information for the report
        report_type: Type of report ('business', 'academic', 'general')
        
    Returns:
        Generated report
    """
    if not title or not purpose or not content:
        raise ValueError("All fields (title, purpose, content) are required")
    
    # Get appropriate prompt template
    type_key = report_type.lower()
    if type_key not in REPORT_PROMPTS:
        type_key = 'general'
    
    prompt_config = REPORT_PROMPTS[type_key]
    prompt = prompt_config['template'].format(
        title=title,
        purpose=purpose,
        content=content
    )
    system_message = prompt_config['system']
    
    # Generate report
    try:
        report = generate_ai_response(prompt, system_message)
        return report
    except Exception as e:
        raise Exception(f"Report generation failed: {str(e)}")