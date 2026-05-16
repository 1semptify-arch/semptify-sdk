"""
Semptify SDK - Timeline Client

Handles timeline events and deadline tracking.
"""

from typing import Optional, List, Dict, Any
from datetime import date, datetime
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import TimelineEvent, Deadline, StatuteInfo, TimelineSummary


class TimelineClient(BaseClient):
    """Client for timeline operations."""
    
    def add_event(
        self,
        event_type: str,
        title: str,
        event_date: date,
        description: Optional[str] = None,
        importance: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
        tags: Optional[List[str]] = None,
    ) -> TimelineEvent:
        """
        Add a new timeline event.
        
        Args:
            event_type: Type of event
            title: Event title
            event_date: Date of the event
            description: Optional event description
            importance: Optional importance level
            document_ids: Optional related document IDs
            tags: Optional event tags
            
        Returns:
            Created timeline event
        """
        data = {
            "event_type": event_type,
            "title": title,
            "event_date": event_date.isoformat(),
        }
        if description:
            data["description"] = description
        if importance:
            data["importance"] = importance
        if document_ids:
            data["document_ids"] = document_ids
        if tags:
            data["tags"] = tags
        
        response = self.post("/api/timeline/events", json=data)
        return TimelineEvent(**response)
    
    def get_event(self, event_id: str) -> TimelineEvent:
        """
        Get a timeline event by ID.
        
        Args:
            event_id: Event ID
            
        Returns:
            Timeline event
        """
        response = self.get(f"/api/timeline/events/{event_id}")
        return TimelineEvent(**response)
    
    def get_events(
        self,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        event_type: Optional[str] = None,
        importance: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> List[TimelineEvent]:
        """
        Get timeline events with optional filtering.
        
        Args:
            start_date: Optional start date filter
            end_date: Optional end date filter
            event_type: Optional event type filter
            importance: Optional importance filter
            page: Page number
            per_page: Items per page
            
        Returns:
            List of timeline events
        """
        params = {"page": page, "per_page": per_page}
        if start_date:
            params["start_date"] = start_date.isoformat()
        if end_date:
            params["end_date"] = end_date.isoformat()
        if event_type:
            params["event_type"] = event_type
        if importance:
            params["importance"] = importance
        
        response = self.get("/api/timeline/events", params=params)
        return [TimelineEvent(**event) for event in response.get("events", [])]
    
    def update_event(
        self,
        event_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        importance: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> TimelineEvent:
        """
        Update a timeline event.
        
        Args:
            event_id: Event ID
            title: Optional new title
            description: Optional new description
            importance: Optional new importance
            tags: Optional new tags
            
        Returns:
            Updated timeline event
        """
        data = {}
        if title:
            data["title"] = title
        if description:
            data["description"] = description
        if importance:
            data["importance"] = importance
        if tags is not None:
            data["tags"] = tags
        
        response = self.patch(f"/api/timeline/events/{event_id}", json=data)
        return TimelineEvent(**response)
    
    def delete_event(self, event_id: str) -> bool:
        """
        Delete a timeline event.
        
        Args:
            event_id: Event ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/timeline/events/{event_id}")
            return True
        except NotFoundError:
            return False
    
    def get_deadlines(
        self,
        days_ahead: int = 30,
        urgency: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Deadline]:
        """
        Get upcoming deadlines.
        
        Args:
            days_ahead: Number of days ahead to look
            urgency: Optional urgency filter
            status: Optional status filter
            
        Returns:
            List of deadlines
        """
        params = {"days_ahead": days_ahead}
        if urgency:
            params["urgency"] = urgency
        if status:
            params["status"] = status
        
        response = self.get("/api/timeline/deadlines", params=params)
        return [Deadline(**deadline) for deadline in response.get("deadlines", [])]
    
    def add_deadline(
        self,
        title: str,
        description: str,
        due_date: date,
        urgency: str,
        action_required: str,
        consequences: Optional[str] = None,
        event_id: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
    ) -> Deadline:
        """
        Add a new deadline.
        
        Args:
            title: Deadline title
            description: Deadline description
            due_date: Due date
            urgency: Urgency level
            action_required: Required action
            consequences: Optional consequences
            event_id: Optional related event ID
            document_ids: Optional related document IDs
            
        Returns:
            Created deadline
        """
        data = {
            "title": title,
            "description": description,
            "due_date": due_date.isoformat(),
            "urgency": urgency,
            "action_required": action_required,
        }
        if consequences:
            data["consequences"] = consequences
        if event_id:
            data["event_id"] = event_id
        if document_ids:
            data["document_ids"] = document_ids
        
        response = self.post("/api/timeline/deadlines", json=data)
        return Deadline(**response)
    
    def complete_deadline(self, deadline_id: str) -> Deadline:
        """
        Mark a deadline as completed.
        
        Args:
            deadline_id: Deadline ID
            
        Returns:
            Updated deadline
        """
        response = self.patch(f"/api/timeline/deadlines/{deadline_id}/complete")
        return Deadline(**response)
    
    def calculate_statute(
        self,
        violation_type: str,
        jurisdiction: str,
        incident_date: date,
    ) -> StatuteInfo:
        """
        Calculate statute of limitations for a violation.
        
        Args:
            violation_type: Type of violation
            jurisdiction: Jurisdiction
            incident_date: Date of incident
            
        Returns:
            Statute information
        """
        params = {
            "violation_type": violation_type,
            "jurisdiction": jurisdiction,
            "incident_date": incident_date.isoformat(),
        }
        
        response = self.get("/api/timeline/statute", params=params)
        return StatuteInfo(**response)
    
    def get_timeline_summary(
        self,
        period_start: Optional[date] = None,
        period_end: Optional[date] = None,
    ) -> TimelineSummary:
        """
        Get a summary of timeline events and deadlines.
        
        Args:
            period_start: Optional start of period
            period_end: Optional end of period
            
        Returns:
            Timeline summary
        """
        params = {}
        if period_start:
            params["period_start"] = period_start.isoformat()
        if period_end:
            params["period_end"] = period_end.isoformat()
        
        response = self.get("/api/timeline/summary", params=params)
        return TimelineSummary(**response)
    
    # Async methods
    async def aadd_event(
        self,
        event_type: str,
        title: str,
        event_date: date,
        description: Optional[str] = None,
        importance: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
        tags: Optional[List[str]] = None,
    ) -> TimelineEvent:
        """Async version of add_event."""
        data = {
            "event_type": event_type,
            "title": title,
            "event_date": event_date.isoformat(),
        }
        if description:
            data["description"] = description
        if importance:
            data["importance"] = importance
        if document_ids:
            data["document_ids"] = document_ids
        if tags:
            data["tags"] = tags
        
        response = await self.apost("/api/timeline/events", json=data)
        return TimelineEvent(**response)
    
    async def aget_event(self, event_id: str) -> TimelineEvent:
        """Async version of get_event."""
        response = await self.aget(f"/api/timeline/events/{event_id}")
        return TimelineEvent(**response)
    
    async def aget_events(
        self,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        event_type: Optional[str] = None,
        importance: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> List[TimelineEvent]:
        """Async version of get_events."""
        params = {"page": page, "per_page": per_page}
        if start_date:
            params["start_date"] = start_date.isoformat()
        if end_date:
            params["end_date"] = end_date.isoformat()
        if event_type:
            params["event_type"] = event_type
        if importance:
            params["importance"] = importance
        
        response = await self.aget("/api/timeline/events", params=params)
        return [TimelineEvent(**event) for event in response.get("events", [])]
    
    async def aget_deadlines(
        self,
        days_ahead: int = 30,
        urgency: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Deadline]:
        """Async version of get_deadlines."""
        params = {"days_ahead": days_ahead}
        if urgency:
            params["urgency"] = urgency
        if status:
            params["status"] = status
        
        response = await self.aget("/api/timeline/deadlines", params=params)
        return [Deadline(**deadline) for deadline in response.get("deadlines", [])]
    
    async def acalculate_statute(
        self,
        violation_type: str,
        jurisdiction: str,
        incident_date: date,
    ) -> StatuteInfo:
        """Async version of calculate_statute."""
        params = {
            "violation_type": violation_type,
            "jurisdiction": jurisdiction,
            "incident_date": incident_date.isoformat(),
        }
        
        response = await self.aget("/api/timeline/statute", params=params)
        return StatuteInfo(**response)
    
    async def aget_timeline_summary(
        self,
        period_start: Optional[date] = None,
        period_end: Optional[date] = None,
    ) -> TimelineSummary:
        """Async version of get_timeline_summary."""
        params = {}
        if period_start:
            params["period_start"] = period_start.isoformat()
        if period_end:
            params["period_end"] = period_end.isoformat()
        
        response = await self.aget("/api/timeline/summary", params=params)
        return TimelineSummary(**response)
