"""
Semptify SDK - Vault Client

Handles secure storage and access control.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import (
    VaultItem,
    VaultAccess,
    VaultStats,
    VaultShare,
    VaultPermission,
)


class VaultClient(BaseClient):
    """Client for vault operations."""
    
    def add_item(
        self,
        name: str,
        item_type: str,
        content_path: Optional[str] = None,
        document_id: Optional[str] = None,
        encrypt: bool = False,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        expires_at: Optional[datetime] = None,
    ) -> VaultItem:
        """
        Add an item to the vault.
        
        Args:
            name: Item name
            item_type: Type of item
            content_path: Optional path to content
            document_id: Optional document ID if item is a document
            encrypt: Whether to encrypt the item
            tags: Optional tags
            metadata: Optional additional metadata
            expires_at: Optional expiration timestamp
            
        Returns:
            Created vault item
        """
        data = {
            "name": name,
            "item_type": item_type,
            "encrypt": encrypt,
        }
        if content_path:
            data["content_path"] = content_path
        if document_id:
            data["document_id"] = document_id
        if tags:
            data["tags"] = tags
        if metadata:
            data["metadata"] = metadata
        if expires_at:
            data["expires_at"] = expires_at.isoformat()
        
        response = self.post("/api/vault/items", json=data)
        return VaultItem(**response)
    
    def get_item(self, item_id: str) -> VaultItem:
        """
        Get a vault item by ID.
        
        Args:
            item_id: Vault item ID
            
        Returns:
            Vault item
        """
        response = self.get(f"/api/vault/items/{item_id}")
        return VaultItem(**response)
    
    def list_items(
        self,
        item_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
        encrypted: Optional[bool] = None,
        page: int = 1,
        per_page: int = 20,
    ) -> Dict[str, Any]:
        """
        List vault items with optional filtering.
        
        Args:
            item_type: Optional item type filter
            tags: Optional tags filter
            encrypted: Optional encryption filter
            page: Page number
            per_page: Items per page
            
        Returns:
            List of vault items and pagination info
        """
        params = {"page": page, "per_page": per_page}
        if item_type:
            params["item_type"] = item_type
        if tags:
            params["tags"] = ",".join(tags)
        if encrypted is not None:
            params["encrypted"] = str(encrypted).lower()
        
        response = self.get("/api/vault/items", params=params)
        return {
            "items": [VaultItem(**i) for i in response.get("items", [])],
            "total": response.get("total", 0),
            "page": response.get("page", page),
            "per_page": response.get("per_page", per_page),
        }
    
    def update_item(
        self,
        item_id: str,
        name: Optional[str] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        expires_at: Optional[datetime] = None,
    ) -> VaultItem:
        """
        Update a vault item.
        
        Args:
            item_id: Vault item ID
            name: Optional new name
            tags: Optional new tags
            metadata: Optional new metadata
            expires_at: Optional new expiration
            
        Returns:
            Updated vault item
        """
        data = {}
        if name:
            data["name"] = name
        if tags is not None:
            data["tags"] = tags
        if metadata is not None:
            data["metadata"] = metadata
        if expires_at is not None:
            data["expires_at"] = expires_at.isoformat() if expires_at else None
        
        response = self.patch(f"/api/vault/items/{item_id}", json=data)
        return VaultItem(**response)
    
    def delete_item(self, item_id: str) -> bool:
        """
        Delete a vault item.
        
        Args:
            item_id: Vault item ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/vault/items/{item_id}")
            return True
        except NotFoundError:
            return False
    
    def grant_access(
        self,
        item_id: str,
        email: Optional[str] = None,
        user_id: Optional[str] = None,
        permission: VaultPermission = VaultPermission.VIEW,
        expires_in_days: Optional[int] = None,
    ) -> VaultAccess:
        """
        Grant access to a vault item.
        
        Args:
            item_id: Vault item ID
            email: Optional email address
            user_id: Optional user ID
            permission: Permission to grant
            expires_in_days: Optional expiration in days
            
        Returns:
            Access record
        """
        data = {
            "permission": permission.value,
        }
        if email:
            data["email"] = email
        if user_id:
            data["user_id"] = user_id
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        
        response = self.post(f"/api/vault/items/{item_id}/access", json=data)
        return VaultAccess(**response)
    
    def revoke_access(self, item_id: str, user_id: str) -> bool:
        """
        Revoke access to a vault item.
        
        Args:
            item_id: Vault item ID
            user_id: User ID to revoke access from
            
        Returns:
            True if revocation successful
        """
        try:
            self.delete(f"/api/vault/items/{item_id}/access/{user_id}")
            return True
        except NotFoundError:
            return False
    
    def get_access_log(self, item_id: str, limit: int = 100) -> List[VaultAccess]:
        """
        Get access log for a vault item.
        
        Args:
            item_id: Vault item ID
            limit: Maximum number of records to return
            
        Returns:
            List of access records
        """
        params = {"limit": limit}
        response = self.get(f"/api/vault/items/{item_id}/access-log", params=params)
        return [VaultAccess(**a) for a in response.get("access_log", [])]
    
    def get_stats(self) -> VaultStats:
        """
        Get vault statistics.
        
        Returns:
            Vault statistics
        """
        response = self.get("/api/vault/stats")
        return VaultStats(**response)
    
    def lock(self) -> bool:
        """
        Lock the vault.
        
        Returns:
            True if lock successful
        """
        try:
            self.post("/api/vault/lock")
            return True
        except Exception:
            return False
    
    def unlock(self, password: Optional[str] = None) -> bool:
        """
        Unlock the vault.
        
        Args:
            password: Optional password if required
            
        Returns:
            True if unlock successful
        """
        data = {}
        if password:
            data["password"] = password
        
        try:
            self.post("/api/vault/unlock", json=data)
            return True
        except Exception:
            return False
    
    def is_locked(self) -> bool:
        """
        Check if vault is locked.
        
        Returns:
            True if vault is locked
        """
        response = self.get("/api/vault/status")
        return response.get("locked", False)
    
    def share_item(
        self,
        item_id: str,
        permission: VaultPermission = VaultPermission.VIEW,
        expires_in_days: Optional[int] = None,
        access_code: Optional[str] = None,
        allowed_emails: Optional[List[str]] = None,
        download_limit: Optional[int] = None,
    ) -> VaultShare:
        """
        Create a share link for a vault item.
        
        Args:
            item_id: Vault item ID
            permission: Permission to grant
            expires_in_days: Optional expiration in days
            access_code: Optional access code
            allowed_emails: Optional allowed email addresses
            download_limit: Optional download limit
            
        Returns:
            Share information
        """
        data = {
            "permission": permission.value,
        }
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        if access_code:
            data["access_code"] = access_code
        if allowed_emails:
            data["allowed_emails"] = allowed_emails
        if download_limit:
            data["download_limit"] = download_limit
        
        response = self.post(f"/api/vault/items/{item_id}/share", json=data)
        return VaultShare(**response)
    
    def get_shares(self, item_id: str) -> List[VaultShare]:
        """
        Get shares for a vault item.
        
        Args:
            item_id: Vault item ID
            
        Returns:
            List of shares
        """
        response = self.get(f"/api/vault/items/{item_id}/shares")
        return [VaultShare(**s) for s in response.get("shares", [])]
    
    def revoke_share(self, item_id: str, share_id: str) -> bool:
        """
        Revoke a vault item share.
        
        Args:
            item_id: Vault item ID
            share_id: Share ID
            
        Returns:
            True if revocation successful
        """
        try:
            self.delete(f"/api/vault/items/{item_id}/shares/{share_id}")
            return True
        except NotFoundError:
            return False
    
    def download_item(self, item_id: str) -> bytes:
        """
        Download a vault item.
        
        Args:
            item_id: Vault item ID
            
        Returns:
            Item content as bytes
        """
        response = self.client.get(f"/api/vault/items/{item_id}/download")
        return response.content
    
    # Async methods
    async def aadd_item(
        self,
        name: str,
        item_type: str,
        content_path: Optional[str] = None,
        document_id: Optional[str] = None,
        encrypt: bool = False,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        expires_at: Optional[datetime] = None,
    ) -> VaultItem:
        """Async version of add_item."""
        data = {
            "name": name,
            "item_type": item_type,
            "encrypt": encrypt,
        }
        if content_path:
            data["content_path"] = content_path
        if document_id:
            data["document_id"] = document_id
        if tags:
            data["tags"] = tags
        if metadata:
            data["metadata"] = metadata
        if expires_at:
            data["expires_at"] = expires_at.isoformat()
        
        response = await self.apost("/api/vault/items", json=data)
        return VaultItem(**response)
    
    async def aget_item(self, item_id: str) -> VaultItem:
        """Async version of get_item."""
        response = await self.aget(f"/api/vault/items/{item_id}")
        return VaultItem(**response)
    
    async def agrant_access(
        self,
        item_id: str,
        email: Optional[str] = None,
        user_id: Optional[str] = None,
        permission: VaultPermission = VaultPermission.VIEW,
        expires_in_days: Optional[int] = None,
    ) -> VaultAccess:
        """Async version of grant_access."""
        data = {
            "permission": permission.value,
        }
        if email:
            data["email"] = email
        if user_id:
            data["user_id"] = user_id
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        
        response = await self.apost(f"/api/vault/items/{item_id}/access", json=data)
        return VaultAccess(**response)
    
    async def aget_stats(self) -> VaultStats:
        """Async version of get_stats."""
        response = await self.aget("/api/vault/stats")
        return VaultStats(**response)
    
    async def ashare_item(
        self,
        item_id: str,
        permission: VaultPermission = VaultPermission.VIEW,
        expires_in_days: Optional[int] = None,
        access_code: Optional[str] = None,
        allowed_emails: Optional[List[str]] = None,
        download_limit: Optional[int] = None,
    ) -> VaultShare:
        """Async version of share_item."""
        data = {
            "permission": permission.value,
        }
        if expires_in_days:
            data["expires_in_days"] = expires_in_days
        if access_code:
            data["access_code"] = access_code
        if allowed_emails:
            data["allowed_emails"] = allowed_emails
        if download_limit:
            data["download_limit"] = download_limit
        
        response = await self.apost(f"/api/vault/items/{item_id}/share", json=data)
        return VaultShare(**response)
    
    async def adownload_item(self, item_id: str) -> bytes:
        """Async version of download_item."""
        response = await self.async_client.get(f"/api/vault/items/{item_id}/download")
        return response.content
