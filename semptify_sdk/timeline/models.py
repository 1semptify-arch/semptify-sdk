"""
Semptify SDK - Timeline Models

Data models for timeline events, deadlines, and statute information.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime, date
from pydantic import BaseModel, Field


class TimelineEvent(BaseModel):
    """Timeline event representing an important date or action."""
    
    id: str = Field(..., description="Event ID")
    event_type: str = Field(..., description="Type of event")
    title: str = Field(..., description="Event title")
    description: Optional[str] = Field(None, description="Event description")
    event_date: date = Field(..., description="Date of the event")
    importance: Optional[str] = Field(None, description="Importance level (low, medium, high, critical)")
    
    # Related information
    document_ids: List[str] = Field(default_factory=list, description="Related document IDs")
    tags: List[str] = Field(default_factory=list, description="Event tags")
    
    # Metadata
    created_at: datetime = Field(..., description="When event was created")
    updated_at: Optional[datetime] = Field(None, description="When event was last updated")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
            date: lambda v: v.isoformat() if v else None,
        }


class Deadline(BaseModel):
    """Deadline information for required actions."""
    
    id: str = Field(..., description="Deadline ID")
    title: str = Field(..., description="Deadline title")
    description: str = Field(..., description="Deadline description")
    due_date: date = Field(..., description="Due date")
    days_remaining: Optional[int] = Field(None, description="Days remaining until due")
    
    # Deadline properties
    urgency: str = Field(..., description="Urgency level")
    action_required: str = Field(..., description="Action that must be taken")
    consequences: Optional[str] = Field(None, description="Consequences of missing deadline")
    
    # Related information
    event_id: Optional[str] = Field(None, description="Related timeline event ID")
    document_ids: List[str] = Field(default_factory=list, description="Related document IDs")
    
    # Status
    status: str = Field(default="pending", description="Deadline status")
    completed_at: Optional[datetime] = Field(None, description="When deadline was completed")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None,
            date: lambda v: v.isoformat() if v else None,
        }


class StatuteInfo(BaseModel):
    """Statute of limitations information."""
    
    violation_type: str = Field(..., description="Type of violation")
    jurisdiction: str = Field(..., description="Jurisdiction (state, city, etc.)")
    statute_period_days: int = Field(..., description="Statute period in days")
    
    # Calculated information
    filing_deadline: Optional[date] = Field(None, description="Deadline to file")
    days_remaining: Optional[int] = Field(None, description="Days remaining to file")
    is_expired: bool = Field(default=False, description="Whether statute has expired")
    
    # Legal references
    statute_code: Optional[str] = Field(None, description="Statute code or reference")
    description: Optional[str] = Field(None, description="Description of the statute")
    
    # Related case information
    incident_date: date = Field(..., description="Date of incident")
    case_type: Optional[str] = Field(None, description="Type of case")
    
    class Config:
        json_encoders = {
            date: lambda v: v.isoformat() if v else None,
        }


class TimelineSummary(BaseModel):
    """Summary of timeline events and deadlines."""
    
    total_events: int = Field(..., description="Total number of events")
    upcoming_deadlines: int = Field(..., description="Number of upcoming deadlines")
    overdue_deadlines: int = Field(..., description="Number of overdue deadlines")
    
    # Event breakdown by type
    events_by_type: Dict[str, int] = Field(default_factory=dict, description="Events grouped by type")
    
    # Recent activity
    recent_events: List[TimelineEvent] = Field(default_factory=list, description="Recent events")
    critical_deadlines: List[Deadline] = Field(default_factory=list, description="Critical upcoming deadlines")
    
    # Time periods
    period_start: Optional[date] = Field(None, description="Start of summary period")
    period_end: Optional[date] = Field(None, description="End of summary period")
    
    class Config:
        json_encoders = {
            date: lambda v: v.isoformat() if v else None,
        }
