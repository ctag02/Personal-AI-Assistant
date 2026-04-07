"""Configuration management for Personal AI Assistant."""

class Config:
    """Application configuration."""

    ANTHROPIC_API_KEY = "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"

    DEFAULT_MODEL = 'claude-haiku-4-5'
    MAX_TOKENS = 4000
    TEMPERATURE = 0.7

    APP_NAME = 'Personal AI Assistant'
    MAX_FILE_SIZE_MB = 10
    SESSION_TIMEOUT_MINUTES = 30

    SUMMARY_LENGTHS = ['Brief', 'Medium', 'Detailed']
    EMAIL_TONES = ['Formal', 'Casual', 'Friendly', 'Professional']
    TASK_PRIORITIES = ['High', 'Medium', 'Low']