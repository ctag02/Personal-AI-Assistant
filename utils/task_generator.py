"""Task list generation feature."""
from utils.common import generate_ai_response
from templates.prompts import TASK_PROMPTS


def generate_tasks(
    goal: str,
    context: str = "",
    timeframe: str = "Not specified"
) -> str:
    """Generate organized task list.
    
    Args:
        goal: Main project/goal description
        context: Additional context or requirements
        timeframe: Time constraints or deadline
        
    Returns:
        Generated task list
    """
    if not goal or not goal.strip():
        raise ValueError("Goal/project description is required")
    
    # Prepare context
    if not context:
        context = "No additional context provided"
    
    prompt = TASK_PROMPTS['template'].format(
        goal=goal,
        context=context,
        timeframe=timeframe
    )
    system_message = TASK_PROMPTS['system']
    
    # Generate task list
    try:
        tasks = generate_ai_response(prompt, system_message)
        return tasks
    except Exception as e:
        raise Exception(f"Task generation failed: {str(e)}")