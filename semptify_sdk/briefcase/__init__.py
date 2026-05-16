"""
Semptify SDK - Briefcase Module

Provides case organization and document briefcases for the Semptify API.
"""

from .client import BriefcaseClient
from .models import Briefcase, BriefcaseItem, BriefcaseNote

__all__ = [
    "BriefcaseClient",
    "Briefcase",
    "BriefcaseItem",
    "BriefcaseNote",
]
