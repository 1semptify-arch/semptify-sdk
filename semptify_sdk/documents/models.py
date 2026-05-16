"""
Semptify SDK - Document Models

Data models for document metadata and processing results.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class Document(BaseModel):
    """Document metadata."""
    
    id: str = Field(..., description="Document ID")
    filename: Optional[str] = Field(None, description="Original filename")
    document_type: Optional[str] = Field(None, description="Document type (lease, notice, etc.)")
    size: Optional[int] = Field(None, description="File size in bytes")
    mime_type: Optional[str] = Field(None, description="MIME type")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    # Processing status
    processed: bool = Field(default=False, description="Whether document has been processed")
    processing_status: Optional[str] = Field(None, description="Processing status")
    
    # Tags and metadata
    tags: List[str] = Field(default_factory=list, description="Document tags")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    
    # Content preview
    preview_text: Optional[str] = Field(None, description="Text preview of content")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class IntakeDocument(Document):
    """Document processed through the intake engine with additional analysis."""
    
    # Intake processing results
    critical_issues: List[Dict[str, Any]] = Field(default_factory=list, description="Critical issues found")
    deadlines: List[Dict[str, Any]] = Field(default_factory=list, description="Upcoming deadlines")
    violations: List[str] = Field(default_factory=list, description="Potential violations identified")
    
    # Extracted information
    parties: List[Dict[str, Any]] = Field(default_factory=list, description="Parties mentioned")
    dates: List[Dict[str, Any]] = Field(default_factory=list, description="Important dates")
    amounts: List[Dict[str, Any]] = Field(default_factory=list, description="Monetary amounts")
    
    # Classification
    urgency: Optional[str] = Field(None, description="Urgency level")
    category: Optional[str] = Field(None, description="Document category")
    
    # Recommendations
    recommendations: List[str] = Field(default_factory=list, description="Action recommendations")


class DocumentUploadResponse(BaseModel):
    """Response from document upload."""
    
    document: Document = Field(..., description="Uploaded document metadata")
    upload_url: Optional[str] = Field(None, description="Upload URL for direct uploads")
    processing_id: Optional[str] = Field(None, description="Processing job ID")


class DocumentSearchResult(BaseModel):
    """Document search result."""
    
    documents: List[Document] = Field(..., description="Matching documents")
    total: int = Field(..., description="Total number of matches")
    page: int = Field(default=1, description="Current page")
    per_page: int = Field(default=20, description="Items per page")


class CriticalIssue(BaseModel):
    """Critical issue identified in document processing."""
    
    type: str = Field(..., description="Issue type")
    severity: str = Field(..., description="Severity level")
    description: str = Field(..., description="Issue description")
    location: Optional[str] = Field(None, description="Location in document")
    deadline: Optional[datetime] = Field(None, description="Related deadline")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class ProcessingJob(BaseModel):
    """Document processing job status."""
    
    id: str = Field(..., description="Job ID")
    document_id: str = Field(..., description="Document ID being processed")
    status: str = Field(..., description="Job status")
    progress: Optional[float] = Field(None, description="Progress percentage")
    started_at: datetime = Field(..., description="Job start time")
    completed_at: Optional[datetime] = Field(None, description="Job completion time")
    error: Optional[str] = Field(None, description="Error message if failed")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }
