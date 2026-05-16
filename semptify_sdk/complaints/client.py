"""
Semptify SDK - Complaints Client

Handles complaint creation and submission.
"""

from typing import Optional, List, Dict, Any
from datetime import date
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import (
    Complaint,
    ComplaintTemplate,
    Agency,
    SubmissionResult,
)


class ComplaintClient(BaseClient):
    """Client for complaint operations."""
    
    def create(
        self,
        complaint_type: str,
        title: str,
        description: str,
        violations: Optional[List[str]] = None,
        property_address: Optional[str] = None,
        landlord_name: Optional[str] = None,
        incident_dates: Optional[List[date]] = None,
        document_ids: Optional[List[str]] = None,
        relief_requested: Optional[List[str]] = None,
        damages: Optional[float] = None,
    ) -> Complaint:
        """
        Create a new complaint.
        
        Args:
            complaint_type: Type of complaint
            title: Complaint title
            description: Complaint description
            violations: List of violations
            property_address: Optional property address
            landlord_name: Optional landlord name
            incident_dates: Optional incident dates
            document_ids: Optional supporting document IDs
            relief_requested: Optional relief being requested
            damages: Optional damages amount
            
        Returns:
            Created complaint
        """
        data = {
            "complaint_type": complaint_type,
            "title": title,
            "description": description,
        }
        if violations:
            data["violations"] = violations
        if property_address:
            data["property_address"] = property_address
        if landlord_name:
            data["landlord_name"] = landlord_name
        if incident_dates:
            data["incident_dates"] = [d.isoformat() for d in incident_dates]
        if document_ids:
            data["document_ids"] = document_ids
        if relief_requested:
            data["relief_requested"] = relief_requested
        if damages is not None:
            data["damages"] = damages
        
        response = self.post("/api/complaints", json=data)
        return Complaint(**response)
    
    def get_complaint(self, complaint_id: str) -> Complaint:
        """
        Get a complaint by ID.
        
        Args:
            complaint_id: Complaint ID
            
        Returns:
            Complaint details
        """
        response = self.get(f"/api/complaints/{complaint_id}")
        return Complaint(**response)
    
    def list_complaints(
        self,
        status: Optional[str] = None,
        complaint_type: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> Dict[str, Any]:
        """
        List complaints with optional filtering.
        
        Args:
            status: Optional status filter
            complaint_type: Optional complaint type filter
            page: Page number
            per_page: Items per page
            
        Returns:
            List of complaints and pagination info
        """
        params = {"page": page, "per_page": per_page}
        if status:
            params["status"] = status
        if complaint_type:
            params["complaint_type"] = complaint_type
        
        response = self.get("/api/complaints", params=params)
        return {
            "complaints": [Complaint(**c) for c in response.get("complaints", [])],
            "total": response.get("total", 0),
            "page": response.get("page", page),
            "per_page": response.get("per_page", per_page),
        }
    
    def update_complaint(
        self,
        complaint_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        violations: Optional[List[str]] = None,
        document_ids: Optional[List[str]] = None,
        relief_requested: Optional[List[str]] = None,
    ) -> Complaint:
        """
        Update a complaint.
        
        Args:
            complaint_id: Complaint ID
            title: Optional new title
            description: Optional new description
            violations: Optional new violations list
            document_ids: Optional new document IDs
            relief_requested: Optional new relief requested
            
        Returns:
            Updated complaint
        """
        data = {}
        if title:
            data["title"] = title
        if description:
            data["description"] = description
        if violations is not None:
            data["violations"] = violations
        if document_ids is not None:
            data["document_ids"] = document_ids
        if relief_requested is not None:
            data["relief_requested"] = relief_requested
        
        response = self.patch(f"/api/complaints/{complaint_id}", json=data)
        return Complaint(**response)
    
    def delete_complaint(self, complaint_id: str) -> bool:
        """
        Delete a complaint.
        
        Args:
            complaint_id: Complaint ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/complaints/{complaint_id}")
            return True
        except NotFoundError:
            return False
    
    def submit(
        self,
        complaint_id: str,
        agency: str,
        submission_method: Optional[str] = None,
        additional_documents: Optional[List[str]] = None,
    ) -> SubmissionResult:
        """
        Submit a complaint to an agency.
        
        Args:
            complaint_id: Complaint ID
            agency: Agency ID or name
            submission_method: Optional submission method
            additional_documents: Optional additional document IDs
            
        Returns:
            Submission result
        """
        data = {"agency": agency}
        if submission_method:
            data["submission_method"] = submission_method
        if additional_documents:
            data["additional_documents"] = additional_documents
        
        response = self.post(f"/api/complaints/{complaint_id}/submit", json=data)
        return SubmissionResult(**response)
    
    def add_document(self, complaint_id: str, document_id: str) -> bool:
        """
        Add a document to a complaint.
        
        Args:
            complaint_id: Complaint ID
            document_id: Document ID
            
        Returns:
            True if document added successfully
        """
        try:
            self.post(f"/api/complaints/{complaint_id}/documents", json={"document_id": document_id})
            return True
        except Exception:
            return False
    
    def remove_document(self, complaint_id: str, document_id: str) -> bool:
        """
        Remove a document from a complaint.
        
        Args:
            complaint_id: Complaint ID
            document_id: Document ID
            
        Returns:
            True if document removed successfully
        """
        try:
            self.delete(f"/api/complaints/{complaint_id}/documents/{document_id}")
            return True
        except NotFoundError:
            return False
    
    def get_templates(self, agency_type: Optional[str] = None) -> List[ComplaintTemplate]:
        """
        Get available complaint templates.
        
        Args:
            agency_type: Optional agency type filter
            
        Returns:
            List of complaint templates
        """
        params = {}
        if agency_type:
            params["agency_type"] = agency_type
        
        response = self.get("/api/complaints/templates", params=params)
        return [ComplaintTemplate(**t) for t in response.get("templates", [])]
    
    def get_template(self, template_id: str) -> ComplaintTemplate:
        """
        Get a specific complaint template.
        
        Args:
            template_id: Template ID
            
        Returns:
            Complaint template
        """
        response = self.get(f"/api/complaints/templates/{template_id}")
        return ComplaintTemplate(**response)
    
    def create_from_template(
        self,
        template_id: str,
        title: Optional[str] = None,
        field_values: Optional[Dict[str, Any]] = None,
    ) -> Complaint:
        """
        Create a complaint from a template.
        
        Args:
            template_id: Template ID
            title: Optional custom title
            field_values: Values for template fields
            
        Returns:
            Created complaint
        """
        data = {"template_id": template_id}
        if title:
            data["title"] = title
        if field_values:
            data["field_values"] = field_values
        
        response = self.post("/api/complaints/create-from-template", json=data)
        return Complaint(**response)
    
    def get_agencies(self, jurisdiction: Optional[str] = None) -> List[Agency]:
        """
        Get regulatory agencies.
        
        Args:
            jurisdiction: Optional jurisdiction filter
            
        Returns:
            List of agencies
        """
        params = {}
        if jurisdiction:
            params["jurisdiction"] = jurisdiction
        
        response = self.get("/api/complaints/agencies", params=params)
        return [Agency(**a) for a in response.get("agencies", [])]
    
    def get_agency(self, agency_id: str) -> Agency:
        """
        Get a specific agency.
        
        Args:
            agency_id: Agency ID
            
        Returns:
            Agency information
        """
        response = self.get(f"/api/complaints/agencies/{agency_id}")
        return Agency(**response)
    
    def generate_pdf(self, complaint_id: str) -> bytes:
        """
        Generate a PDF of the complaint.
        
        Args:
            complaint_id: Complaint ID
            
        Returns:
            PDF content as bytes
        """
        response = self.client.get(f"/api/complaints/{complaint_id}/pdf")
        return response.content
    
    def track_submission(self, submission_id: str) -> Dict[str, Any]:
        """
        Track complaint submission status.
        
        Args:
            submission_id: Submission ID
            
        Returns:
            Tracking information
        """
        response = self.get(f"/api/complaints/submissions/{submission_id}/track")
        return response
    
    # Async methods
    async def acreate(
        self,
        complaint_type: str,
        title: str,
        description: str,
        violations: Optional[List[str]] = None,
        property_address: Optional[str] = None,
        landlord_name: Optional[str] = None,
        incident_dates: Optional[List[date]] = None,
        document_ids: Optional[List[str]] = None,
        relief_requested: Optional[List[str]] = None,
        damages: Optional[float] = None,
    ) -> Complaint:
        """Async version of create."""
        data = {
            "complaint_type": complaint_type,
            "title": title,
            "description": description,
        }
        if violations:
            data["violations"] = violations
        if property_address:
            data["property_address"] = property_address
        if landlord_name:
            data["landlord_name"] = landlord_name
        if incident_dates:
            data["incident_dates"] = [d.isoformat() for d in incident_dates]
        if document_ids:
            data["document_ids"] = document_ids
        if relief_requested:
            data["relief_requested"] = relief_requested
        if damages is not None:
            data["damages"] = damages
        
        response = await self.apost("/api/complaints", json=data)
        return Complaint(**response)
    
    async def aget_complaint(self, complaint_id: str) -> Complaint:
        """Async version of get_complaint."""
        response = await self.aget(f"/api/complaints/{complaint_id}")
        return Complaint(**response)
    
    async def asubmit(
        self,
        complaint_id: str,
        agency: str,
        submission_method: Optional[str] = None,
        additional_documents: Optional[List[str]] = None,
    ) -> SubmissionResult:
        """Async version of submit."""
        data = {"agency": agency}
        if submission_method:
            data["submission_method"] = submission_method
        if additional_documents:
            data["additional_documents"] = additional_documents
        
        response = await self.apost(f"/api/complaints/{complaint_id}/submit", json=data)
        return SubmissionResult(**response)
    
    async def agenerate_pdf(self, complaint_id: str) -> bytes:
        """Async version of generate_pdf."""
        response = await self.async_client.get(f"/api/complaints/{complaint_id}/pdf")
        return response.content
