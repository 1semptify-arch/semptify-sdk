"""
Semptify SDK - Authentication Models

Data models for authentication responses and OAuth state.
"""

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class UserInfo(BaseModel):
    """User information from authentication."""
    
    id: str = Field(..., description="User ID")
    provider: str = Field(..., description="OAuth provider (google, dropbox, onedrive)")
    role: Optional[str] = Field(None, description="User role")
    authenticated_at: Optional[datetime] = Field(None, description="Authentication timestamp")
    
    # Optional token for API access
    token: Optional[str] = Field(None, description="Access token for API calls")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class OAuthState(BaseModel):
    """OAuth state information for security."""
    
    state: str = Field(..., description="State token")
    provider: str = Field(..., description="OAuth provider")
    redirect_url: str = Field(..., description="Redirect URL after auth")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class OAuthUrlInfo(BaseModel):
    """OAuth URL information for initiating authentication flow."""
    
    url: str = Field(..., description="OAuth authorization URL")
    state: str = Field(..., description="State token for security")
    provider: str = Field(..., description="OAuth provider")
