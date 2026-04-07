"""Common utilities for AI operations using Anthropic API."""
import anthropic

ANTHROPIC_API_KEY = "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"


def generate_ai_response(
    prompt: str,
    system_message: str = "You are a helpful AI assistant."
) -> str:
    """Generate AI response using Anthropic Claude."""
    try:
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

        message = client.messages.create(
            model='claude-haiku-4-5',
            max_tokens=4000,
            system=system_message,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return message.content[0].text

    except Exception as e:
        raise Exception(f"AI generation failed: {str(e)}")