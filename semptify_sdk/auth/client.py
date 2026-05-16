"""
Semptify SDK - Authentication Client

Handles OAuth authentication and user management.
"""

from typing import Optional, Dict, Any, List
from ..base import BaseClient
from ..exceptions import AuthenticationError, StorageRequiredError
from .models import UserInfo, OAuthState, OAuthUrlInfo


class AuthClient(BaseClient):
    """Client for authentication operations."""
    
    def get_providers(self) -> List[Dict[str, Any]]:
        """
        Get available OAuth providers.
        
        Returns:
            List of available providers with their configuration
        """
        response = self.get("/api/auth/providers")
        return response.get("providers", [])
    
    def get_auth_url(
        self,
        provider: str,
        redirect_uri: Optional[str] = None,
        state: Optional[str] = None,
    ) -> OAuthUrlInfo:
        """
        Get OAuth authorization URL for a provider.
        
        Args:
            provider: OAuth provider (google, dropbox, onedrive)
            redirect_uri: Optional custom redirect URI
            state: Optional custom state token
            
        Returns:
            OAuth URL information including the authorization URL and state
        """
        data = {}
        if redirect_uri:
            data["redirect_uri"] = redirect_uri
        if state:
            data["state"] = state
        
        response = self.post(f"/api/auth/{provider}/auth", json=data)
        return OAuthUrlInfo(**response)
    
    def complete_oauth(
        self,
        provider: str,
        code: str,
        state: Optional[str] = None,
    ) -> UserInfo:
        """
        Complete OAuth flow with authorization code.
        
        Args:
            provider: OAuth provider (google, dropbox, onedrive)
            code: Authorization code from OAuth callback
            state: Optional state token for verification
            
        Returns:
            Authenticated user information
        """
        data = {"code": code}
        if state:
            data["state"] = state
        
        try:
            response = self.post(f"/api/auth/{provider}/callback", json=data)
            return UserInfo(**response)
        except AuthenticationError as e:
            if e.response_data and e.response_data.get("error") == "storage_required":
                raise StorageRequiredError(
                    message=e.message,
                    redirect_url=e.response_data.get("redirect_url", "/storage/providers"),
                    response_data=e.response_data,
                    request_id=e.request_id,
                )
            raise
    
    def get_current_user(self) -> Optional[UserInfo]:
        """
        Get the current authenticated user.
        
        Returns:
            Current user information or None if not authenticated
        """
        try:
            response = self.get("/api/auth/me")
            return UserInfo(**response)
        except AuthenticationError:
            return None
    
    def validate_session(self) -> bool:
        """
        Validate the current authentication session.
        
        Returns:
            True if session is valid, False otherwise
        """
        try:
            self.get("/api/auth/me")
            return True
        except AuthenticationError:
            return False
    
    def logout(self) -> bool:
        """
        Logout the current user.
        
        Returns:
            True if logout successful
        """
        try:
            self.post("/api/auth/logout")
            return True
        except Exception:
            return False
    
    def refresh_token(self, refresh_token: str) -> UserInfo:
        """
        Refresh an access token using a refresh token.
        
        Args:
            refresh_token: Refresh token from OAuth flow
            
        Returns:
            Updated user information with new token
        """
        response = self.post("/api/auth/refresh", json={"refresh_token": refresh_token})
        return UserInfo(**response)
    
    def revoke_token(self, token: str) -> bool:
        """
        Revoke an access token.
        
        Args:
            token: Access token to revoke
            
        Returns:
            True if revocation successful
        """
        try:
            self.post("/api/auth/revoke", json={"token": token})
            return True
        except Exception:
            return False
    
    # Async methods
    async def aget_providers(self) -> List[Dict[str, Any]]:
        """Async version of get_providers."""
        response = await self.aget("/api/auth/providers")
        return response.get("providers", [])
    
    async def aget_auth_url(
        self,
        provider: str,
        redirect_uri: Optional[str] = None,
        state: Optional[str] = None,
    ) -> OAuthUrlInfo:
        """Async version of get_auth_url."""
        data = {}
        if redirect_uri:
            data["redirect_uri"] = redirect_uri
        if state:
            data["state"] = state
        
        response = await self.apost(f"/api/auth/{provider}/auth", json=data)
        return OAuthUrlInfo(**response)
    
    async def acomplete_oauth(
        self,
        provider: str,
        code: str,
        state: Optional[str] = None,
    ) -> UserInfo:
        """Async version of complete_oauth."""
        data = {"code": code}
        if state:
            data["state"] = state
        
        try:
            response = await self.apost(f"/api/auth/{provider}/callback", json=data)
            return UserInfo(**response)
        except AuthenticationError as e:
            if e.response_data and e.response_data.get("error") == "storage_required":
                raise StorageRequiredError(
                    message=e.message,
                    redirect_url=e.response_data.get("redirect_url", "/storage/providers"),
                    response_data=e.response_data,
                    request_id=e.request_id,
                )
            raise
    
    async def aget_current_user(self) -> Optional[UserInfo]:
        """Async version of get_current_user."""
        try:
            response = await self.aget("/api/auth/me")
            return UserInfo(**response)
        except AuthenticationError:
            return None
    
    async def avalidate_session(self) -> bool:
        """Async version of validate_session."""
        try:
            await self.aget("/api/auth/me")
            return True
        except AuthenticationError:
            return False
    
    async def alogout(self) -> bool:
        """Async version of logout."""
        try:
            await self.apost("/api/auth/logout")
            return True
        except Exception:
            return False
    
    async def arefresh_token(self, refresh_token: str) -> UserInfo:
        """Async version of refresh_token."""
        response = await self.apost("/api/auth/refresh", json={"refresh_token": refresh_token})
        return UserInfo(**response)
    
    async def arevoke_token(self, token: str) -> bool:
        """Async version of revoke_token."""
        try:
            await self.apost("/api/auth/revoke", json={"token": token})
            return True
        except Exception:
            return False
