"""
Semptify Python SDK

A comprehensive Python client for the Semptify 5.0 API.
Provides typed access to all Semptify services for tenant rights protection.

Usage:
    from semptify_sdk import SemptifyClient
    
    client = SemptifyClient(base_url="http://localhost:8000")
    client.auth.login(provider="google_drive")
    
    # Upload a document
    doc = client.documents.upload("eviction_notice.pdf")
    
    # Get AI analysis
    analysis = client.copilot.analyze(doc.id)
"""

from .client import SemptifyClient
from .base import BaseClient
from .exceptions import (
    SemptifyError,
    AuthenticationError,
    NotFoundError,
    ValidationError,
    RateLimitError,
    ServerError,
    StorageRequiredError,
)

# Import individual modules for standalone usage
from . import auth
from . import documents
from . import timeline
from . import copilot
from . import complaints
from . import briefcase
from . import vault

__version__ = "5.0.0"
__all__ = [
    "SemptifyClient",
    "BaseClient",
    "SemptifyError",
    "AuthenticationError",
    "NotFoundError",
    "ValidationError",
    "RateLimitError",
    "ServerError",
    "StorageRequiredError",
    # Modules for standalone usage
    "auth",
    "documents",
    "timeline",
    "copilot",
    "complaints",
    "briefcase",
    "vault",
]
