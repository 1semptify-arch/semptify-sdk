"""
Semptify SDK - Complaint Models

Data models for complaints, templates, and agencies.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime, date
from pydantic import BaseModel, Field


class Complaint(BaseModel):
    """Complaint details."""
    
    id: str = Field(..., description="Complaint ID")
    complaint_type: str = Field(..., description="Type of complaint")
    title: str = Field(..., description="Complaint title")
    description: str = Field(..., description="Complaint description")
    
    # Status tracking
    status: str = Field(default="draft", description="Complaint status")
    submitted_at: Optional[datetime] = Field(None, description="Submission timestamp")
    submitted_to: Optional[List[str]] = Field(None, description="Agencies submitted to")
    
    # Property and parties
    property_address: Optional[str] = Field(None, description="Property address")
    landlord_name: Optional[str] = Field(None, description="Landlord name")
    landlord_contact: Optional[str] = Field(None, description="Landlord contact")
    
    # Violations and issues
    violations: List[str] = Field(default_factory=list, description="Violations identified")
    issues: List[str] = Field(default_factory=list, description="Specific issues")
    
    # Timeline
    incident_dates: List[date] = Field(default_factory=list, description="Incident dates")
    notice_given: Optional[bool] = Field(None, description="Whether notice was given")
    notice_date: Optional[date] = Field(None, description="Date notice was given")
    
    # Supporting evidence
    document_ids: List[str] = Field(default_factory=list, description="Supporting documents")
    photos: List[str] = Field(default_factory=list, description="Photo evidence")
    witnesses: List[Dict[str, Any]] = Field(default_factory=list, description="Witness information")
    
    # Relief sought
    relief_requested: List[str] = Field(default_factory=list, description="Relief being requested")
    damages: Optional[float] = Field(None, description="Damages amount")
    
    # Metadata
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
            date: lambda v: v.isoformat() if v else None,
        }


class ComplaintTemplate(BaseModel):
    """Template for creating complaints."""
    
    id: str = Field(..., description="Template ID")
    name: str = Field(..., description="Template name")
    complaint_type: str = Field(..., description="Complaint type")
    agency_type: str = Field(..., description="Target agency type")
    
    # Template content
    sections: List[Dict[str, Any]] = Field(..., description="Template sections")
    required_fields: List[str] = Field(..., description="Required fields")
    optional_fields: List[str] = Field(default_factory=list, description="Optional fields")
    
    # Legal references
    statutes: List[Dict[str, Any]] = Field(default_factory=list, description="Relevant statutes")
    precedents: List[str] = Field(default_factory=list, description="Relevant precedents")
    
    # Instructions
    instructions: Optional[str] = Field(None, description="Filing instructions")
    tips: List[str] = Field(default_factory=list, description="Helpful tips")
    
    # Metadata
    jurisdiction: Optional[str] = Field(None, description="Jurisdiction")
    last_updated: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class Agency(BaseModel):
    """Regulatory agency information."""
    
    id: str = Field(..., description="Agency ID")
    name: str = Field(..., description="Agency name")
    agency_type: str = Field(..., description="Agency type")
    
    # Contact information
    website: Optional[str] = Field(None, description="Agency website")
    phone: Optional[str] = Field(None, description="Phone number")
    email: Optional[str] = Field(None, description="Email address")
    
    # Address
    address: Optional[str] = Field(None, description="Physical address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State")
    zip_code: Optional[str] = Field(None, description="ZIP code")
    
    # Jurisdiction and scope
    jurisdiction: str = Field(..., description="Jurisdiction covered")
    complaint_types: List[str] = Field(..., description="Types of complaints handled")
    
    # Filing information
    filing_methods: List[str] = Field(..., description="Methods for filing")
    online_portal: Optional[str] = Field(None, description="Online filing portal URL")
    form_required: Optional[bool] = Field(None, description="Whether specific form is required")
    
    # Processing information
    average_processing_time: Optional[str] = Field(None, description="Average processing time")
    response_time: Optional[str] = Field(None, description="Expected response time")
    
    # Additional information
    description: Optional[str] = Field(None, description="Agency description")
    tips: List[str] = Field(default_factory=list, description="Filing tips")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }


class SubmissionResult(BaseModel):
    """Result of complaint submission."""
    
    success: bool = Field(..., description="Whether submission was successful")
    submission_id: Optional[str] = Field(None, description="Submission ID")
    confirmation_number: Optional[str] = Field(None, description="Confirmation number")
    
    # Response information
    message: str = Field(..., description="Response message")
    next_steps: List[str] = Field(default_factory=list, description="Next steps")
    
    # Timeline
    expected_response: Optional[str] = Field(None, description="Expected response timeline")
    follow_up_required: Optional[bool] = Field(None, description="Whether follow-up is required")
    
    # Contact information
    contact_person: Optional[str] = Field(None, description="Contact person")
    contact_info: Optional[Dict[str, str]] = Field(None, description="Contact information")
    
    # Documents submitted
    documents_submitted: List[str] = Field(default_factory=list, description="Documents that were submitted")
    
    # Metadata
    submitted_at: datetime = Field(..., description="Submission timestamp")
    agency_id: str = Field(..., description="Agency ID submitted to")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
        }
