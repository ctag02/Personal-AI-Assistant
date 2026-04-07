"""Research assistant feature."""
from utils.common import generate_ai_response
from templates.prompts import RESEARCH_PROMPTS


def conduct_research(
    topic: str,
    focus: str = "",
    questions: str = "",
    depth: str = "basic"
) -> str:
    """Conduct research on given topic.
    
    Args:
        topic: Main research topic
        focus: Specific area of focus
        questions: Specific research questions
        depth: Research depth ('basic' or 'deep')
        
    Returns:
        Research report
    """
    if not topic or not topic.strip():
        raise ValueError("Research topic is required")
    
    # Prepare inputs
    if not focus:
        focus = "General overview"
    if not questions:
        questions = "No specific questions provided"
    
    # Get appropriate prompt template
    depth_key = depth.lower()
    if depth_key not in RESEARCH_PROMPTS:
        depth_key = 'basic'
    
    prompt_config = RESEARCH_PROMPTS[depth_key]
    
    if depth_key == 'deep':
        prompt = prompt_config['template'].format(
            topic=topic,
            focus=focus,
            questions=questions
        )
    else:
        prompt = prompt_config['template'].format(
            topic=topic,
            focus=focus
        )
    
    system_message = prompt_config['system']
    
    # Generate research
    try:
        research = generate_ai_response(prompt, system_message)
        return research
    except Exception as e:
        raise Exception(f"Research failed: {str(e)}")