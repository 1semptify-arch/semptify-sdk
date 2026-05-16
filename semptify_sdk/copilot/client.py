"""
Semptify SDK - AI Copilot Client

Handles AI-powered case analysis and assistance.
"""

from typing import Optional, List, Dict, Any
from ..base import BaseClient
from ..exceptions import ValidationError, NotFoundError
from .models import (
    CaseAnalysis,
    DocumentAnalysis,
    DraftResponse,
    ChatMessage,
    ChatResponse,
    Recommendation,
)


class CopilotClient(BaseClient):
    """Client for AI copilot operations."""
    
    def chat(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        conversation_type: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
    ) -> ChatResponse:
        """
        Send a message to the AI copilot.
        
        Args:
            message: Message to send
            conversation_id: Optional existing conversation ID
            conversation_type: Type of conversation (case_strategy, legal_advice, etc.)
            document_ids: Optional document IDs for context
            
        Returns:
            AI response
        """
        data = {"message": message}
        if conversation_id:
            data["conversation_id"] = conversation_id
        if conversation_type:
            data["conversation_type"] = conversation_type
        if document_ids:
            data["document_ids"] = document_ids
        
        response = self.post("/api/copilot/chat", json=data)
        return ChatResponse(**response)
    
    def analyze_case(
        self,
        include_documents: bool = True,
        include_timeline: bool = True,
        focus_areas: Optional[List[str]] = None,
    ) -> CaseAnalysis:
        """
        Get comprehensive case analysis.
        
        Args:
            include_documents: Whether to include document analysis
            include_timeline: Whether to include timeline analysis
            focus_areas: Optional areas to focus on
            
        Returns:
            Case analysis results
        """
        data = {
            "include_documents": include_documents,
            "include_timeline": include_timeline,
        }
        if focus_areas:
            data["focus_areas"] = focus_areas
        
        response = self.post("/api/copilot/analyze-case", json=data)
        return CaseAnalysis(**response)
    
    def analyze_document(
        self,
        document_id: str,
        analysis_type: str = "comprehensive",
        focus_areas: Optional[List[str]] = None,
    ) -> DocumentAnalysis:
        """
        Analyze a specific document.
        
        Args:
            document_id: Document ID to analyze
            analysis_type: Type of analysis (comprehensive, legal, quick)
            focus_areas: Optional areas to focus on
            
        Returns:
            Document analysis results
        """
        data = {"analysis_type": analysis_type}
        if focus_areas:
            data["focus_areas"] = focus_areas
        
        response = self.post(f"/api/copilot/analyze-document/{document_id}", json=data)
        return DocumentAnalysis(**response)
    
    def draft_letter(
        self,
        letter_type: str,
        recipient: str,
        key_points: List[str],
        tone: str = "professional",
        context: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
    ) -> DraftResponse:
        """
        Draft a letter or communication.
        
        Args:
            letter_type: Type of letter (demand, notice, inquiry, etc.)
            recipient: Letter recipient
            key_points: Key points to include
            tone: Tone of the letter
            context: Optional additional context
            document_ids: Optional document IDs for reference
            
        Returns:
            Drafted letter
        """
        data = {
            "letter_type": letter_type,
            "recipient": recipient,
            "key_points": key_points,
            "tone": tone,
        }
        if context:
            data["context"] = context
        if document_ids:
            data["document_ids"] = document_ids
        
        response = self.post("/api/copilot/draft-letter", json=data)
        return DraftResponse(**response)
    
    def get_recommendations(
        self,
        urgency: Optional[str] = None,
        category: Optional[str] = None,
        limit: int = 10,
    ) -> List[Recommendation]:
        """
        Get AI-generated recommendations.
        
        Args:
            urgency: Optional urgency filter
            category: Optional category filter
            limit: Maximum number of recommendations
            
        Returns:
            List of recommendations
        """
        params = {"limit": limit}
        if urgency:
            params["urgency"] = urgency
        if category:
            params["category"] = category
        
        response = self.get("/api/copilot/recommendations", params=params)
        return [Recommendation(**rec) for rec in response.get("recommendations", [])]
    
    def get_conversation_history(
        self,
        conversation_id: str,
        limit: int = 50,
    ) -> List[ChatMessage]:
        """
        Get conversation history.
        
        Args:
            conversation_id: Conversation ID
            limit: Maximum number of messages to retrieve
            
        Returns:
            List of chat messages
        """
        params = {"limit": limit}
        response = self.get(f"/api/copilot/conversations/{conversation_id}", params=params)
        return [ChatMessage(**msg) for msg in response.get("messages", [])]
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """
        Delete a conversation.
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            True if deletion successful
        """
        try:
            self.delete(f"/api/copilot/conversations/{conversation_id}")
            return True
        except NotFoundError:
            return False
    
    def summarize_case(
        self,
        document_ids: Optional[List[str]] = None,
        event_ids: Optional[List[str]] = None,
        focus: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Generate a case summary.
        
        Args:
            document_ids: Optional document IDs to include
            event_ids: Optional event IDs to include
            focus: Optional focus area
            
        Returns:
            Case summary
        """
        data = {}
        if document_ids:
            data["document_ids"] = document_ids
        if event_ids:
            data["event_ids"] = event_ids
        if focus:
            data["focus"] = focus
        
        response = self.post("/api/copilot/summarize", json=data)
        return response
    
    def extract_key_information(
        self,
        document_ids: List[str],
        information_types: List[str],
    ) -> Dict[str, Any]:
        """
        Extract specific types of information from documents.
        
        Args:
            document_ids: Document IDs to analyze
            information_types: Types of information to extract (dates, amounts, parties, etc.)
            
        Returns:
            Extracted information
        """
        data = {
            "document_ids": document_ids,
            "information_types": information_types,
        }
        
        response = self.post("/api/copilot/extract", json=data)
        return response
    
    # Async methods
    async def achat(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        conversation_type: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
    ) -> ChatResponse:
        """Async version of chat."""
        data = {"message": message}
        if conversation_id:
            data["conversation_id"] = conversation_id
        if conversation_type:
            data["conversation_type"] = conversation_type
        if document_ids:
            data["document_ids"] = document_ids
        
        response = await self.apost("/api/copilot/chat", json=data)
        return ChatResponse(**response)
    
    async def aanalyze_case(
        self,
        include_documents: bool = True,
        include_timeline: bool = True,
        focus_areas: Optional[List[str]] = None,
    ) -> CaseAnalysis:
        """Async version of analyze_case."""
        data = {
            "include_documents": include_documents,
            "include_timeline": include_timeline,
        }
        if focus_areas:
            data["focus_areas"] = focus_areas
        
        response = await self.apost("/api/copilot/analyze-case", json=data)
        return CaseAnalysis(**response)
    
    async def aanalyze_document(
        self,
        document_id: str,
        analysis_type: str = "comprehensive",
        focus_areas: Optional[List[str]] = None,
    ) -> DocumentAnalysis:
        """Async version of analyze_document."""
        data = {"analysis_type": analysis_type}
        if focus_areas:
            data["focus_areas"] = focus_areas
        
        response = await self.apost(f"/api/copilot/analyze-document/{document_id}", json=data)
        return DocumentAnalysis(**response)
    
    async def adraft_letter(
        self,
        letter_type: str,
        recipient: str,
        key_points: List[str],
        tone: str = "professional",
        context: Optional[str] = None,
        document_ids: Optional[List[str]] = None,
    ) -> DraftResponse:
        """Async version of draft_letter."""
        data = {
            "letter_type": letter_type,
            "recipient": recipient,
            "key_points": key_points,
            "tone": tone,
        }
        if context:
            data["context"] = context
        if document_ids:
            data["document_ids"] = document_ids
        
        response = await self.apost("/api/copilot/draft-letter", json=data)
        return DraftResponse(**response)
    
    async def aget_recommendations(
        self,
        urgency: Optional[str] = None,
        category: Optional[str] = None,
        limit: int = 10,
    ) -> List[Recommendation]:
        """Async version of get_recommendations."""
        params = {"limit": limit}
        if urgency:
            params["urgency"] = urgency
        if category:
            params["category"] = category
        
        response = await self.aget("/api/copilot/recommendations", params=params)
        return [Recommendation(**rec) for rec in response.get("recommendations", [])]
