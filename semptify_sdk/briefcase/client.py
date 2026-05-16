"""
Semptify SDK - Briefcase Client

Handles case organization and document briefcases.
"""

from typing import Optional, List, Dict, Any
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import (
    Briefcase,
    BriefcaseItem,
    BriefcaseNote,
    BriefcaseExport,
    BriefcaseShare,
)


class BriefcaseClient(BaseClient):
    """Client for briefcase operations."""
    
    def create(
        self,
        name: str,
        case_type: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Briefcase:
        """
        Create a new briefcase.
        
        Args:
            name: Briefcase name
            case_type: Optional case type
            description: Optional description
            tags: Optional tags
            
        Returns:
            Created briefcase
        """
        data = {"name": name}
        if case_type:
            data["case_type"] = case_type
        if description:
            data["description"] = description
        if tags:
            data["tags"] = tags
        
        response = self.post("/api/briefcases", json=data)
        return Briefcase(**response)
    
    def get_briefcase(self, briefcase_id: str) -> Briefcase:
        """
        Get a briefcase by ID.
        
        Args:
            briefcase_id: Briefcase ID
            
        Returns:
            Briefcase details
        """
        response = self.get(f"/api/briefcases/{briefcase_id}")
        return Briefcase(**response)
    
    def list_briefcases(
        self,
        case_type: Optional[str] = None,
        status: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> Dict[str, Any]:
        """
        List briefcases with optional filtering.
        
        Args:
            case_type: Optional case type filter
            status: Optional status filter
            page: Page number
            per_page: Items per page
            
        Returns:
            List of briefcases and pagination info
        """
        params = {"page": page, "per_page": per_page}
        if case_type:
            params["case_type"] = case_type
        if status:
            params["status"] = status
        
        response = self.get("/api/briefcases", params=params)
        return {
            "briefcases": [Briefcase(**b) for b in response.get("briefcases", [])],
            "total": response.get("total", 0),
            "page": response.get("page", page),
            "per_page": response.get("per_page", per_page),
        }
    
    def update_briefcase(
        self,
        briefcase_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        status: Optional[str] = None,
    ) -> Briefcase:
        """
        Update a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            name: Optional new name
            description: Optional new description
            tags: Optional new tags
            status: Optional new status
            
        Returns:
            Updated briefcase
        """
        data = {}
        if name:
            data["name"] = name
        if description:
            data["description"] = description
        if tags is not None:
            data["tags"] = tags
        if status:
            data["status"] = status
        
        response = self.patch(f"/api/briefcases/{briefcase_id}", json=data)
        return Briefcase(**response)
    
    def delete_briefcase(self, briefcase_id: str) -> bool:
        """
        Delete a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/briefcases/{briefcase_id}")
            return True
        except NotFoundError:
            return False
    
    def add_document(
        self,
        briefcase_id: str,
        document_id: str,
        title: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> BriefcaseItem:
        """
        Add a document to a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            document_id: Document ID
            title: Optional custom title
            tags: Optional tags
            
        Returns:
            Briefcase item
        """
        data = {"document_id": document_id}
        if title:
            data["title"] = title
        if tags:
            data["tags"] = tags
        
        response = self.post(f"/api/briefcases/{briefcase_id}/documents", json=data)
        return BriefcaseItem(**response)
    
    def add_note(
        self,
        briefcase_id: str,
        title: str,
        content: str,
        tags: Optional[List[str]] = None,
        category: Optional[str] = None,
    ) -> BriefcaseNote:
        """
        Add a note to a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            title: Note title
            content: Note content
            tags: Optional tags
            category: Optional category
            
        Returns:
            Briefcase note
        """
        data = {
            "title": title,
            "content": content,
        }
        if tags:
            data["tags"] = tags
        if category:
            data["category"] = category
        
        response = self.post(f"/api/briefcases/{briefcase_id}/notes", json=data)
        return BriefcaseNote(**response)
    
    def get_items(
        self,
        briefcase_id: str,
        item_type: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> Dict[str, Any]:
        """
        Get items in a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            item_type: Optional item type filter
            page: Page number
            per_page: Items per page
            
        Returns:
            List of briefcase items and pagination info
        """
        params = {"page": page, "per_page": per_page}
        if item_type:
            params["item_type"] = item_type
        
        response = self.get(f"/api/briefcases/{briefcase_id}/items", params=params)
        return {
            "items": [BriefcaseItem(**i) for i in response.get("items", [])],
            "total": response.get("total", 0),
            "page": response.get("page", page),
            "per_page": response.get("per_page", per_page),
        }
    
    def get_note(self, briefcase_id: str, note_id: str) -> BriefcaseNote:
        """
        Get a specific note.
        
        Args:
            briefcase_id: Briefcase ID
            note_id: Note ID
            
        Returns:
            Briefcase note
        """
        response = self.get(f"/api/briefcases/{briefcase_id}/notes/{note_id}")
        return BriefcaseNote(**response)
    
    def update_note(
        self,
        briefcase_id: str,
        note_id: str,
        title: Optional[str] = None,
        content: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> BriefcaseNote:
        """
        Update a note.
        
        Args:
            briefcase_id: Briefcase ID
            note_id: Note ID
            title: Optional new title
            content: Optional new content
            tags: Optional new tags
            
        Returns:
            Updated note
        """
        data = {}
        if title:
            data["title"] = title
        if content:
            data["content"] = content
        if tags is not None:
            data["tags"] = tags
        
        response = self.patch(f"/api/briefcases/{briefcase_id}/notes/{note_id}", json=data)
        return BriefcaseNote(**response)
    
    def delete_note(self, briefcase_id: str, note_id: str) -> bool:
        """
        Delete a note.
        
        Args:
            briefcase_id: Briefcase ID
            note_id: Note ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/briefcases/{briefcase_id}/notes/{note_id}")
            return True
        except NotFoundError:
            return False
    
    def remove_item(self, briefcase_id: str, item_id: str) -> bool:
        """
        Remove an item from a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            item_id: Item ID
            
        Returns:
            True if removal successful
        """
        try:
            self.delete(f"/api/briefcases/{briefcase_id}/items/{item_id}")
            return True
        except NotFoundError:
            return False
    
    def export(
        self,
        briefcase_id: str,
        format: str = "pdf",
        include_notes: bool = True,
        include_documents: bool = True,
    ) -> BriefcaseExport:
        """
        Export a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            format: Export format (pdf, docx, zip)
            include_notes: Whether to include notes
            include_documents: Whether to include documents
            
        Returns:
            Export information
        """
        data = {
            "format": format,
            "include_notes": include_notes,
            "include_documents": include_documents,
        }
        
        response = self.post(f"/api/briefcases/{briefcase_id}/export", json=data)
        return BriefcaseExport(**response)
    
    def share(
        self,
        briefcase_id: str,
        email: Optional[str] = None,
        permissions: str = "view",
        expires_in_days: Optional[int] = None,
        access_code: Optional[str] = None,
    ) -> BriefcaseShare:
        """
        Share a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            email: Optional email to share with
            permissions: Permissions level (view, edit)
            expires_in_days: Optional expiration in days
            access_code: Optional access code
            
        Returns:
            Share information
        """
        data = {"permissions": permissions}
        if email:
            data["email"] = email
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        if access_code:
            data["access_code"] = access_code
        
        response = self.post(f"/api/briefcases/{briefcase_id}/share", json=data)
        return BriefcaseShare(**response)
    
    def get_shares(self, briefcase_id: str) -> List[BriefcaseShare]:
        """
        Get shares for a briefcase.
        
        Args:
            briefcase_id: Briefcase ID
            
        Returns:
            List of shares
        """
        response = self.get(f"/api/briefcases/{briefcase_id}/shares")
        return [BriefcaseShare(**s) for s in response.get("shares", [])]
    
    def revoke_share(self, briefcase_id: str, share_id: str) -> bool:
        """
        Revoke a briefcase share.
        
        Args:
            briefcase_id: Briefcase ID
            share_id: Share ID
            
        Returns:
            True if revocation successful
        """
        try:
            self.delete(f"/api/briefcases/{briefcase_id}/shares/{share_id}")
            return True
        except NotFoundError:
            return False
    
    # Async methods
    async def acreate(
        self,
        name: str,
        case_type: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Briefcase:
        """Async version of create."""
        data = {"name": name}
        if case_type:
            data["case_type"] = case_type
        if description:
            data["description"] = description
        if tags:
            data["tags"] = tags
        
        response = await self.apost("/api/briefcases", json=data)
        return Briefcase(**response)
    
    async def aget_briefcase(self, briefcase_id: str) -> Briefcase:
        """Async version of get_briefcase."""
        response = await self.aget(f"/api/briefcases/{briefcase_id}")
        return Briefcase(**response)
    
    async def aadd_document(
        self,
        briefcase_id: str,
        document_id: str,
        title: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> BriefcaseItem:
        """Async version of add_document."""
        data = {"document_id": document_id}
        if title:
            data["title"] = title
        if tags:
            data["tags"] = tags
        
        response = await self.apost(f"/api/briefcases/{briefcase_id}/documents", json=data)
        return BriefcaseItem(**response)
    
    async def aadd_note(
        self,
        briefcase_id: str,
        title: str,
        content: str,
        tags: Optional[List[str]] = None,
        category: Optional[str] = None,
    ) -> BriefcaseNote:
        """Async version of add_note."""
        data = {
            "title": title,
            "content": content,
        }
        if tags:
            data["tags"] = tags
        if category:
            data["category"] = category
        
        response = await self.apost(f"/api/briefcases/{briefcase_id}/notes", json=data)
        return BriefcaseNote(**response)
    
    async def aexport(
        self,
        briefcase_id: str,
        format: str = "pdf",
        include_notes: bool = True,
        include_documents: bool = True,
    ) -> BriefcaseExport:
        """Async version of export."""
        data = {
            "format": format,
            "include_notes": include_notes,
            "include_documents": include_documents,
        }
        
        response = await self.apost(f"/api/briefcases/{briefcase_id}/export", json=data)
        return BriefcaseExport(**response)
    
    async def ashare(
        self,
        briefcase_id: str,
        email: Optional[str] = None,
        permissions: str = "view",
        expires_in_days: Optional[int] = None,
        access_code: Optional[str] = None,
    ) -> BriefcaseShare:
        """Async version of share."""
        data = {"permissions": permissions}
        if email:
            data["email"] = email
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        if access_code:
            data["access_code"] = access_code
        
        response = await self.apost(f"/api/briefcases/{briefcase_id}/share", json=data)
        return BriefcaseShare(**response)
