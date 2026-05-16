"""
Semptify SDK - Vault Models

Data models for vault items and access control.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime, date
from pydantic import BaseModel, Field
from enum import Enum


class VaultPermission(str, Enum):
    """Vault access permissions."""
    VIEW = "view"
    EDIT = "edit"
    DOWNLOAD = "download"
    SHARE = "share"
    ADMIN = "admin"


class VaultItem(BaseModel):
    """Item stored in the vault."""
    
    id: str = Field(..., description="Vault item ID")
    name: str = Field(..., description="Item name")
    item_type: str = Field(..., description="Type of item")
    
    # Content
    content_path: Optional[str] = Field(None, description="Path to content")
    size: Optional[int] = Field(None, description="Item size in bytes")
    mime_type: Optional[str] = Field(None, description="MIME type")
    
    # Security
    encrypted: bool = Field(default=False, description="Whether item is encrypted")
    encryption_key_id: Optional[str] = Field(None, description="Encryption key identifier")
    
    # Access control
    owner_id: str = Field(..., description="Owner user ID")
    permissions: Dict[str, VaultPermission] = Field(default_factory=dict, description="User permissions")
    
    # Metadata
    tags: List[str] = Field(default_factory=list, description="Item tags")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    
    # Timestamps
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    expires_at: Optional[datetime] = Field(None, description="Expiration timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class VaultAccess(BaseModel):
    """Access record for vault items."""
    
    id: str = Field(..., description="Access record ID")
    item_id: str = Field(..., description="Vault item ID")
    user_id: str = Field(..., description="User ID who accessed")
    
    # Access details
    permission: VaultPermission = Field(..., description="Permission used")
    action: str = Field(..., description="Action performed")
    
    # Context
    ip_address: Optional[str] = Field(None, description="IP address")
    user_agent: Optional[str] = Field(None, description="User agent")
    
    # Timestamps
    accessed_at: datetime = Field(..., description="Access timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class VaultStats(BaseModel):
    """Vault usage statistics."""
    
    total_items: int = Field(..., description="Total number of items")
    total_size: int = Field(..., description="Total storage used in bytes")
    
    # Breakdown by type
    items_by_type: Dict[str, int] = Field(default_factory=dict, description="Items by type")
    size_by_type: Dict[str, int] = Field(default_factory=dict, description="Size by type")
    
    # Access statistics
    total_accesses: int = Field(default=0, description="Total access count")
    unique_users: int = Field(default=0, description="Number of unique users")
    
    # Security
    encrypted_items: int = Field(default=0, description="Number of encrypted items")
    shared_items: int = Field(default=0, description="Number of shared items")
    
    # Timestamps
    last_updated: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class VaultShare(BaseModel):
    """Vault item share configuration."""
    
    id: str = Field(..., description="Share ID")
    item_id: str = Field(..., description="Vault item ID")
    
    # Share details
    share_url: Optional[str] = Field(None, description="Share URL")
    access_code: Optional[str] = Field(None, description="Access code if required")
    
    # Permissions and restrictions
    permission: VaultPermission = Field(..., description="Permission granted")
    download_limit: Optional[int] = Field(None, description="Download limit")
    view_limit: Optional[int] = Field(None, description="View limit")
    
    # Access control
    allowed_emails: List[str] = Field(default_factory=list, description="Allowed email addresses")
    ip_restrictions: List[str] = Field(default_factory=list, description="IP restrictions")
    
    # Timestamps and expiration
    created_at: datetime = Field(..., description="Creation timestamp")
    expires_at: Optional[datetime] = Field(None, description="Expiration timestamp")
    last_accessed: Optional[datetime] = Field(None, description="Last access timestamp")
    
    # Statistics
    access_count: int = Field(default=0, description="Number of accesses")
    download_count: int = Field(default=0, description="Number of downloads")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }
