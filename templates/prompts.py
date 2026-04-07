"""Prompt templates for all AI features."""

# Text Summarizer Prompts
SUMMARIZER_PROMPTS = {
    'brief': {
        'system': "You are an expert at creating concise summaries. Focus on the most critical points only.",
        'template': """Summarize the following text in a BRIEF format (2-3 sentences):

{text}

Provide only the key takeaways in clear, concise language."""
    },
    'medium': {
        'system': "You are an expert at creating balanced summaries that capture main points and supporting details.",
        'template': """Summarize the following text in a MEDIUM-length format (1 paragraph, 5-7 sentences):

{text}

Include main points and important supporting details."""
    },
    'detailed': {
        'system': "You are an expert at creating comprehensive summaries with all important information.",
        'template': """Summarize the following text in a DETAILED format:

{text}

Provide a comprehensive summary that includes:
- Main topics and themes
- Key points and arguments
- Important details and examples
- Conclusions or implications

Organize the summary with clear structure and bullet points where appropriate."""
    }
}

# Email Generator Prompts
EMAIL_PROMPTS = {
    'formal': {
        'system': "You are a professional email writer specializing in formal business communication.",
        'template': """Write a FORMAL professional email with the following details:

Recipient: {recipient}
Subject/Purpose: {purpose}
Key Points to Include:
{key_points}

Write a well-structured formal email with:
- Professional greeting
- Clear subject matter
- Organized body paragraphs
- Formal closing
- Professional signature placeholder"""
    },
    'casual': {
        'system': "You are an email writer who creates friendly, approachable messages.",
        'template': """Write a CASUAL email with the following details:

Recipient: {recipient}
Subject/Purpose: {purpose}
Key Points to Include:
{key_points}

Write a friendly, conversational email that feels natural and approachable while remaining professional."""
    },
    'friendly': {
        'system': "You are an email writer who creates warm, personal messages.",
        'template': """Write a FRIENDLY email with the following details:

Recipient: {recipient}
Subject/Purpose: {purpose}
Key Points to Include:
{key_points}

Write a warm, personable email that maintains a friendly tone throughout."""
    },
    'professional': {
        'system': "You are an email writer specializing in clear, professional business communication.",
        'template': """Write a PROFESSIONAL email with the following details:

Recipient: {recipient}
Subject/Purpose: {purpose}
Key Points to Include:
{key_points}

Write a clear, professional email that is polished yet accessible."""
    }
}

# Task Generator Prompts
TASK_PROMPTS = {
    'system': "You are a productivity expert who creates actionable, organized task lists.",
    'template': """Create a comprehensive TO-DO LIST based on the following:

Project/Goal: {goal}
Context: {context}
Timeframe: {timeframe}

Generate an organized task list with:
1. Clear, actionable tasks
2. Logical sequencing/grouping
3. Priority levels (High/Medium/Low) for each task
4. Estimated time for each task if applicable
5. Any dependencies or prerequisites

Format each task as:
- [Priority] Task description (Time estimate)

Group related tasks together under headings if applicable."""
}

# Research Assistant Prompts
RESEARCH_PROMPTS = {
    'basic': {
        'system': "You are a research assistant providing clear, informative overviews of topics.",
        'template': """Provide a comprehensive research overview on:

Topic: {topic}
Specific Focus: {focus}

Include:
1. Overview/Introduction
2. Key Concepts and Definitions
3. Main Points and Findings
4. Important Facts and Statistics
5. Current Trends or Developments
6. Practical Applications or Implications
7. Suggested areas for further research

Provide well-organized, factual information with clear structure."""
    },
    'deep': {
        'system': "You are an expert researcher providing in-depth analysis and comprehensive insights.",
        'template': """Conduct DEEP RESEARCH on:

Topic: {topic}
Specific Focus: {focus}
Research Questions: {questions}

Provide a comprehensive research report including:
1. Executive Summary
2. Background and Context
3. Detailed Analysis of Key Areas
4. Evidence and Examples
5. Different Perspectives or Approaches
6. Trends and Patterns
7. Practical Implications
8. Recommendations
9. Areas for Further Investigation
10. Key Takeaways

Use clear headings, subheadings, and bullet points for organization."""
    }
}

# Report Generator Prompts
REPORT_PROMPTS = {
    'business': {
        'system': "You are a business report writer creating professional, structured reports.",
        'template': """Create a BUSINESS REPORT with the following details:

Report Title: {title}
Report Purpose: {purpose}
Key Information:
{content}

Structure the report with:
1. Executive Summary
2. Introduction/Background
3. Main Sections (organized by topic)
4. Findings/Analysis
5. Recommendations
6. Conclusion
7. Next Steps (if applicable)

Use professional language, clear headings, and bullet points where appropriate."""
    },
    'academic': {
        'system': "You are an academic writer creating well-researched, formal reports.",
        'template': """Create an ACADEMIC REPORT with the following details:

Report Title: {title}
Report Purpose: {purpose}
Key Information:
{content}

Structure the report with:
1. Abstract
2. Introduction
3. Literature Review/Background
4. Methodology (if applicable)
5. Main Body (organized sections)
6. Discussion
7. Conclusion
8. References (placeholder)

Use formal academic language with proper structure and citations where needed."""
    },
    'general': {
        'system': "You are a report writer creating clear, organized reports.",
        'template': """Create a GENERAL REPORT with the following details:

Report Title: {title}
Report Purpose: {purpose}
Key Information:
{content}

Structure the report with:
1. Introduction
2. Main Sections (well-organized)
3. Key Findings
4. Conclusion
5. Recommendations (if applicable)

Use clear language and logical organization."""
    }
}