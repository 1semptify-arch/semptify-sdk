"""
Semptify SDK - Briefcase Models

Data models for briefcases and their contents.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime, date
from pydantic import BaseModel, Field


class Briefcase(BaseModel):
    """Briefcase for organizing case documents and notes."""
    
    id: str = Field(..., description="Briefcase ID")
    name: str = Field(..., description="Briefcase name")
    case_type: Optional[str] = Field(None, description="Type of case")
    description: Optional[str] = Field(None, description="Briefcase description")
    
    # Status and timeline
    status: str = Field(default="active", description="Briefcase status")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    # Organization
    tags: List[str] = Field(default_factory=list, description="Briefcase tags")
    category: Optional[str] = Field(None, description="Briefcase category")
    
    # Sharing and collaboration
    is_shared: bool = Field(default=False, description="Whether briefcase is shared")
    shared_with: List[str] = Field(default_factory=list, description="Email addresses shared with")
    share_link: Optional[str] = Field(None, description="Share link")
    
    # Statistics
    document_count: int = Field(default=0, description="Number of documents")
    note_count: int = Field(default=0, description="Number of notes")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class BriefcaseItem(BaseModel):
    """Item in a briefcase (document, note, etc.)."""
    
    id: str = Field(..., description="Item ID")
    briefcase_id: str = Field(..., description="Briefcase ID")
    item_type: str = Field(..., description="Type of item")
    
    # Content
    title: str = Field(..., description="Item title")
    content: Optional[str] = Field(None, description="Item content")
    
    # References
    document_id: Optional[str] = Field(None, description="Document ID if item is a document")
    note_id: Optional[str] = Field(None, description="Note ID if item is a note")
    
    # Organization
    tags: List[str] = Field(default_factory=list, description="Item tags")
    order: Optional[int] = Field(None, description="Display order")
    
    # Metadata
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class BriefcaseNote(BaseModel):
    """Note within a briefcase."""
    
    id: str = Field(..., description="Note ID")
    briefcase_id: str = Field(..., description="Briefcase ID")
    
    # Content
    title: str = Field(..., description="Note title")
    content: str = Field(..., description="Note content")
    
    # Organization
    tags: List[str] = Field(default_factory=list, description="Note tags")
    category: Optional[str] = Field(None, description="Note category")
    
    # References
    related_documents: List[str] = Field(default_factory=list, description="Related document IDs")
    related_events: List[str] = Field(default_factory=list, description="Related event IDs")
    
    # Metadata
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class BriefcaseExport(BaseModel):
    """Exported briefcase information."""
    
    briefcase_id: str = Field(..., description="Briefcase ID")
    export_format: str = Field(..., description="Export format")
    
    # Export details
    file_url: str = Field(..., description="Download URL")
    file_size: int = Field(..., description="File size in bytes")
    expires_at: datetime = Field(..., description="When download link expires")
    
    # Contents
    items_included: List[str] = Field(..., description="Items included in export")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class BriefcaseShare(BaseModel):
    """Briefcase sharing information."""
    
    briefcase_id: str = Field(..., description="Briefcase ID")
    share_id: str = Field(..., description="Share ID")
    
    # Sharing details
    share_url: str = Field(..., description="Share URL")
    permissions: str = Field(..., description="Permissions granted")
    
    # Access control
    access_code: Optional[str] = Field(None, description="Optional access code")
    expires_at: Optional[datetime] = Field(None, description="When share expires")
    
    # Statistics
    views: int = Field(default=0, description="Number of views")
    downloads: int = Field(default=0, description="Number of downloads")
    
    # Created
    created_at: datetime = Field(..., description="Share creation timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }
