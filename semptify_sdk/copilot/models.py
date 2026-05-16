"""
Semptify SDK - AI Copilot Models

Data models for AI analysis and responses.
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class CaseAnalysis(BaseModel):
    """AI-powered case analysis results."""
    
    id: str = Field(..., description="Analysis ID")
    case_summary: str = Field(..., description="Summary of the case")
    key_issues: List[str] = Field(..., description="Key issues identified")
    strengths: List[str] = Field(default_factory=list, description="Case strengths")
    weaknesses: List[str] = Field(default_factory=list, description="Case weaknesses")
    
    # Legal analysis
    potential_claims: List[Dict[str, Any]] = Field(default_factory=list, description="Potential legal claims")
    violations: List[str] = Field(default_factory=list, description="Potential violations")
    defenses: List[str] = Field(default_factory=list, description="Possible defenses")
    
    # Recommendations
    recommendations: List[str] = Field(..., description="Action recommendations")
    immediate_actions: List[str] = Field(default_factory=list, description="Immediate actions required")
    evidence_needed: List[str] = Field(default_factory=list, description="Evidence to gather")
    
    # Timeline and deadlines
    critical_deadlines: List[Dict[str, Any]] = Field(default_factory=list, description="Critical deadlines")
    next_steps: List[str] = Field(default_factory=list, description="Next steps in order")
    
    # Confidence scores
    overall_strength: Optional[float] = Field(None, description="Overall case strength (0-1)")
    success_probability: Optional[float] = Field(None, description="Success probability (0-1)")
    
    # Metadata
    created_at: datetime = Field(..., description="When analysis was created")
    model_version: Optional[str] = Field(None, description="AI model version used")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class DocumentAnalysis(BaseModel):
    """AI analysis of a specific document."""
    
    document_id: str = Field(..., description="Document ID")
    analysis_type: str = Field(..., description="Type of analysis performed")
    
    # Content analysis
    summary: str = Field(..., description="Document summary")
    key_points: List[str] = Field(default_factory=list, description="Key points extracted")
    entities: List[Dict[str, Any]] = Field(default_factory=list, description="Named entities found")
    
    # Legal relevance
    legal_significance: Optional[str] = Field(None, description="Legal significance")
    relevant_sections: List[str] = Field(default_factory=list, description="Legally relevant sections")
    violations: List[str] = Field(default_factory=list, description="Potential violations")
    
    # Action items
    action_required: List[str] = Field(default_factory=list, description="Actions required")
    deadlines: List[Dict[str, Any]] = Field(default_factory=list, description="Deadlines mentioned")
    
    # Confidence
    confidence_score: Optional[float] = Field(None, description="Analysis confidence (0-1)")
    
    # Metadata
    analyzed_at: datetime = Field(..., description="When analysis was performed")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class DraftResponse(BaseModel):
    """AI-generated draft response or document."""
    
    id: str = Field(..., description="Draft ID")
    draft_type: str = Field(..., description="Type of draft (letter, email, etc.)")
    recipient: str = Field(..., description="Draft recipient")
    
    # Content
    subject: Optional[str] = Field(None, description="Draft subject")
    body: str = Field(..., description="Draft body content")
    tone: str = Field(..., description="Tone of the draft")
    
    # Legal context
    legal_basis: List[str] = Field(default_factory=list, description="Legal basis for claims")
    references: List[str] = Field(default_factory=list, description="References cited")
    
    # Instructions
    next_steps: List[str] = Field(default_factory=list, description="Next steps for user")
    customization_tips: List[str] = Field(default_factory=list, description="Tips for customization")
    
    # Metadata
    created_at: datetime = Field(..., description="When draft was created")
    template_used: Optional[str] = Field(None, description="Template used if any")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class ChatMessage(BaseModel):
    """Chat message for AI conversation."""
    
    role: str = Field(..., description="Message role (user, assistant)")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(..., description="Message timestamp")
    
    # Context
    conversation_id: Optional[str] = Field(None, description="Conversation ID")
    context_documents: List[str] = Field(default_factory=list, description="Document IDs referenced")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class ChatResponse(BaseModel):
    """AI chat response."""
    
    message: str = Field(..., description="AI response message")
    conversation_id: str = Field(..., description="Conversation ID")
    
    # Additional context
    suggestions: List[str] = Field(default_factory=list, description="Follow-up suggestions")
    relevant_documents: List[str] = Field(default_factory=list, description="Relevant document IDs")
    actions: List[str] = Field(default_factory=list, description="Suggested actions")
    
    # Metadata
    response_time: Optional[float] = Field(None, description="Response time in seconds")
    model_info: Optional[Dict[str, Any]] = Field(None, description="Model information")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class Recommendation(BaseModel):
    """AI-generated recommendation."""
    
    category: str = Field(..., description="Recommendation category")
    title: str = Field(..., description="Recommendation title")
    description: str = Field(..., description="Detailed description")
    
    # Priority and urgency
    priority: str = Field(..., description="Priority level")
    urgency: str = Field(..., description="Urgency level")
    
    # Action details
    action_steps: List[str] = Field(..., description="Steps to take")
    resources: List[str] = Field(default_factory=list, description="Helpful resources")
    
    # Context
    based_on: List[str] = Field(default_factory=list, description="What this is based on")
    confidence: Optional[float] = Field(None, description="Confidence in recommendation")
    
    # Metadata
    generated_at: datetime = Field(..., description="When recommendation was generated")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }
