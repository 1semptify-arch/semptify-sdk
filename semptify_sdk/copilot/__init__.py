"""
Semptify SDK - AI Copilot Module

Provides AI-powered case analysis and assistance for the Semptify API.
"""

from .client import CopilotClient
from .models import CaseAnalysis, DocumentAnalysis, DraftResponse

__all__ = [
    "CopilotClient",
    "CaseAnalysis",
    "DocumentAnalysis",
    "DraftResponse",
]
