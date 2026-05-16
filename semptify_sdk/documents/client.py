"""
Semptify SDK - Documents Client

Handles document upload, processing, and management.
"""

from typing import Optional, List, Dict, Any, Union
from pathlib import Path
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import (
    Document,
    IntakeDocument,
    DocumentUploadResponse,
    DocumentSearchResult,
    CriticalIssue,
    ProcessingJob,
)


class DocumentClient(BaseClient):
    """Client for document operations."""
    
    def upload(
        self,
        file: Union[str, Path, bytes],
        document_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Document:
        """
        Upload a document to the vault.
        
        Args:
            file: File path, Path object, or bytes content
            document_type: Optional document type (lease, notice, etc.)
            tags: Optional list of tags
            metadata: Optional additional metadata
            
        Returns:
            Uploaded document metadata
        """
        # Prepare file data
        if isinstance(file, (str, Path)):
            file_path = Path(file)
            if not file_path.exists():
                raise ValidationError(f"File not found: {file_path}")
            
            with open(file_path, 'rb') as f:
                file_content = f.read()
            filename = file_path.name
        else:
            file_content = file
            filename = "uploaded_file"
        
        # Prepare form data
        files = {"file": (filename, file_content)}
        data = {}
        if document_type:
            data["document_type"] = document_type
        if tags:
            data["tags"] = ",".join(tags)
        if metadata:
            data["metadata"] = str(metadata)
        
        response = self.post("/api/documents/upload", data=data, files=files)
        return Document(**response)
    
    def intake_upload(
        self,
        file: Union[str, Path, bytes],
        document_type: Optional[str] = None,
    ) -> IntakeDocument:
        """
        Upload a document through the intake engine for automatic processing.
        
        Args:
            file: File path, Path object, or bytes content
            document_type: Optional document type hint
            
        Returns:
            Processed document with intake analysis
        """
        # Prepare file data
        if isinstance(file, (str, Path)):
            file_path = Path(file)
            if not file_path.exists():
                raise ValidationError(f"File not found: {file_path}")
            
            with open(file_path, 'rb') as f:
                file_content = f.read()
            filename = file_path.name
        else:
            file_content = file
            filename = "uploaded_file"
        
        # Prepare form data
        files = {"file": (filename, file_content)}
        data = {}
        if document_type:
            data["document_type"] = document_type
        
        response = self.post("/api/documents/intake", data=data, files=files)
        return IntakeDocument(**response)
    
    def get_document(self, document_id: str) -> Document:
        """
        Get document metadata by ID.
        
        Args:
            document_id: Document ID
            
        Returns:
            Document metadata
        """
        response = self.get(f"/api/documents/{document_id}")
        return Document(**response)
    
    def list_documents(
        self,
        document_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        processed: Optional[bool] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> DocumentSearchResult:
        """
        List documents with optional filtering.
        
        Args:
            document_type: Filter by document type
            tags: Filter by tags
            processed: Filter by processing status
            page: Page number
            per_page: Items per page
            
        Returns:
            Search results with documents
        """
        params = {"page": page, "per_page": per_page}
        if document_type:
            params["document_type"] = document_type
        if tags:
            params["tags"] = ",".join(tags)
        if processed is not None:
            params["processed"] = str(processed).lower()
        
        response = self.get("/api/documents", params=params)
        return DocumentSearchResult(**response)
    
    def download(
        self,
        document_id: str,
        output_path: Optional[Union[str, Path]] = None,
    ) -> bytes:
        """
        Download a document.
        
        Args:
            document_id: Document ID
            output_path: Optional output path to save file
            
        Returns:
            File content as bytes
        """
        response = self.client.get(f"/api/documents/{document_id}/download")
        content = response.content
        
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes(content)
        
        return content
    
    def update_document(
        self,
        document_id: str,
        document_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Document:
        """
        Update document metadata.
        
        Args:
            document_id: Document ID
            document_type: Optional new document type
            tags: Optional new tags list
            metadata: Optional new metadata
            
        Returns:
            Updated document metadata
        """
        data = {}
        if document_type:
            data["document_type"] = document_type
        if tags is not None:
            data["tags"] = tags
        if metadata is not None:
            data["metadata"] = metadata
        
        response = self.patch(f"/api/documents/{document_id}", json=data)
        return Document(**response)
    
    def delete_document(self, document_id: str) -> bool:
        """
        Delete a document.
        
        Args:
            document_id: Document ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/documents/{document_id}")
            return True
        except NotFoundError:
            return False
    
    def get_critical_issues(self, document_id: Optional[str] = None) -> List[CriticalIssue]:
        """
        Get critical issues from processed documents.
        
        Args:
            document_id: Optional document ID to filter by
            
        Returns:
            List of critical issues
        """
        params = {}
        if document_id:
            params["document_id"] = document_id
        
        response = self.get("/api/documents/critical-issues", params=params)
        return [CriticalIssue(**issue) for issue in response.get("issues", [])]
    
    def get_upcoming_deadlines(self, days: int = 14) -> List[Dict[str, Any]]:
        """
        Get upcoming deadlines from processed documents.
        
        Args:
            days: Number of days ahead to look
            
        Returns:
            List of deadline information
        """
        response = self.get("/api/documents/deadlines", params={"days": days})
        return response.get("deadlines", [])
    
    def search(
        self,
        query: str,
        document_type: Optional[str] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> DocumentSearchResult:
        """
        Search documents by text content.
        
        Args:
            query: Search query
            document_type: Optional document type filter
            page: Page number
            per_page: Items per page
            
        Returns:
            Search results
        """
        params = {
            "q": query,
            "page": page,
            "per_page": per_page,
        }
        if document_type:
            params["document_type"] = document_type
        
        response = self.get("/api/documents/search", params=params)
        return DocumentSearchResult(**response)
    
    def get_processing_status(self, job_id: str) -> ProcessingJob:
        """
        Get status of a document processing job.
        
        Args:
            job_id: Processing job ID
            
        Returns:
            Processing job status
        """
        response = self.get(f"/api/documents/jobs/{job_id}")
        return ProcessingJob(**response)
    
    # Async methods
    async def aupload(
        self,
        file: Union[str, Path, bytes],
        document_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Document:
        """Async version of upload."""
        # Prepare file data
        if isinstance(file, (str, Path)):
            file_path = Path(file)
            if not file_path.exists():
                raise ValidationError(f"File not found: {file_path}")
            
            with open(file_path, 'rb') as f:
                file_content = f.read()
            filename = file_path.name
        else:
            file_content = file
            filename = "uploaded_file"
        
        # Prepare form data
        files = {"file": (filename, file_content)}
        data = {}
        if document_type:
            data["document_type"] = document_type
        if tags:
            data["tags"] = ",".join(tags)
        if metadata:
            data["metadata"] = str(metadata)
        
        response = await self.apost("/api/documents/upload", data=data, files=files)
        return Document(**response)
    
    async def aintake_upload(
        self,
        file: Union[str, Path, bytes],
        document_type: Optional[str] = None,
    ) -> IntakeDocument:
        """Async version of intake_upload."""
        # Prepare file data
        if isinstance(file, (str, Path)):
            file_path = Path(file)
            if not file_path.exists():
                raise ValidationError(f"File not found: {file_path}")
            
            with open(file_path, 'rb') as f:
                file_content = f.read()
            filename = file_path.name
        else:
            file_content = file
            filename = "uploaded_file"
        
        # Prepare form data
        files = {"file": (filename, file_content)}
        data = {}
        if document_type:
            data["document_type"] = document_type
        
        response = await self.apost("/api/documents/intake", data=data, files=files)
        return IntakeDocument(**response)
    
    async def aget_document(self, document_id: str) -> Document:
        """Async version of get_document."""
        response = await self.aget(f"/api/documents/{document_id}")
        return Document(**response)
    
    async def alist_documents(
        self,
        document_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        processed: Optional[bool] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> DocumentSearchResult:
        """Async version of list_documents."""
        params = {"page": page, "per_page": per_page}
        if document_type:
            params["document_type"] = document_type
        if tags:
            params["tags"] = ",".join(tags)
        if processed is not None:
            params["processed"] = str(processed).lower()
        
        response = await self.aget("/api/documents", params=params)
        return DocumentSearchResult(**response)
    
    async def adownload(
        self,
        document_id: str,
        output_path: Optional[Union[str, Path]] = None,
    ) -> bytes:
        """Async version of download."""
        response = await self.async_client.get(f"/api/documents/{document_id}/download")
        content = response.content
        
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes(content)
        
        return content
