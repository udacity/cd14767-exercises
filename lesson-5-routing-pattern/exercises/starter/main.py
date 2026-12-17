"""
Lesson 5: Intelligent Routing with ADK Multi-Agent Systems
===========================================================

Learning Objective:
Implement intelligent routing patterns to direct requests to
specialized agents based on content analysis and confidence scoring.

This lesson demonstrates:
1. Content classification for routing decisions
2. Agent specialization and capability matching
3. Confidence-based routing with fallbacks
4. Basic routing performance tracking
5. Complete routing workflow implementation

Time: ~80 minutes (5 TODOs x 15-20 min each)
Recording: 8-10 minutes (conceptual overview + key patterns)

Pattern: Route content to specialized agents based on type/complexity
Key Insight: Different content needs different expertise
"""

import os
import asyncio
import json
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum

# ADK Imports
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google import genai
from google.genai.types import GenerateContentConfig
from google.genai import types


# ============================================================================
# Helper Function: Run Single Agent (PROVIDED - Do not modify)
# ============================================================================

async def run_agent(agent: LlmAgent, user_message: str) -> str:
    """
    Helper to run a single LlmAgent with an InMemoryRunner and return its final text.
    This is provided for you - focus on the TODOs below.
    """
    runner = InMemoryRunner(agent=agent)
    user_id = "routing_user"
    session = await runner.session_service.create_session(
        app_name=runner.app_name, user_id=user_id
    )

    final_text = None
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=types.Content(parts=[types.Part(text=user_message)])
    ):
        if event.is_final_response() and event.content and event.content.parts:
            final_text = event.content.parts[0].text

    return final_text or "{}"


# ============================================================================
# TODO 1: Define Domain Models for Routing (~15 min)
# ============================================================================
# Goal: Create data structures for content, routing decisions, and results
# Pattern: Simple dataclasses with validation and helper methods
# Key: Keep models focused - just the essentials for routing
#
# INSTRUCTIONS:
# 1. Complete ContentItem - what we're routing
# 2. Complete RoutingDecision - where to route it
# 3. Complete ModerationResult - outcome from agent
# 4. Add ContentType enum for classification
# 5. Add basic validation and helper methods
#
# HINT: Models should be simple - no complex business logic
# ============================================================================

class ContentType(str, Enum):
    """Content types for routing classification"""
    # TODO 1.1: Define content type enum values
    # Should include: TEXT, IMAGE, VIDEO, AUDIO, UNKNOWN
    TEXT = "text"
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    UNKNOWN = "unknown"


class ConfidenceLevel(str, Enum):
    """Confidence levels for routing decisions"""
    HIGH = "high"      # > 0.8
    MEDIUM = "medium"  # 0.5 - 0.8
    LOW = "low"        # < 0.5


@dataclass
class ContentItem:
    """
    Content item to be routed and processed.

    Represents a piece of content that needs moderation/processing.
    Used to determine which specialist agent should handle it.
    """
    content_id: str
    content_type: ContentType
    content_data: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        """Validate content item after initialization"""
        # TODO 1.2: Add basic validation
        # Check: content_id is not empty
        # Check: content_type is valid enum value
        # Check: content_data exists
        pass  # TODO: Implement validation

    def get_complexity(self) -> str:
        """
        Assess content complexity for routing.

        TODO 1.3: Implement simple complexity assessment
        Returns: "high", "medium", or "low"
        """
        # TODO: Calculate complexity based on content_data length
        # Simple heuristic:
        # - high: > 1000 characters
        # - medium: 100-1000 characters
        # - low: < 100 characters
        pass  # TODO: Implement complexity assessment


@dataclass
class RoutingDecision:
    """
    Decision about where to route content.

    Contains the selected agent, confidence in that choice,
    and reasoning for the routing decision.
    """
    content_id: str
    selected_agent: str
    confidence: float
    reasoning: str
    alternative_agent: Optional[str] = None

    def __post_init__(self):
        """Validate routing decision"""
        # TODO 1.4: Add validation for routing decision
        # Check: confidence is between 0.0 and 1.0
        # Check: selected_agent is not empty
        pass  # TODO: Implement validation

    def get_confidence_level(self) -> ConfidenceLevel:
        """Get categorical confidence level"""
        # TODO 1.5: Convert numeric confidence to category
        # Map: >0.8 → HIGH, 0.5-0.8 → MEDIUM, <0.5 → LOW
        pass  # TODO: Implement confidence categorization


@dataclass
class ModerationResult:
    """
    Result from agent processing content.

    Contains the moderation decision, confidence, and any
    relevant metadata from the specialist agent.
    """
    content_id: str
    decision: str  # approve, review, reject
    confidence: float
    reasoning: str
    agent_name: str
    routing_confidence: float = 0.0

    def needs_review(self) -> bool:
        """Check if result needs human review"""
        # TODO 1.6: Implement review requirement logic
        # Should return True if:
        # - decision is "review"
        # - confidence < 0.7
        # - routing_confidence < 0.5
        pass  # TODO: Implement review check


# ============================================================================
# TODO 2: Build Specialist Agents (~15 min)
# ============================================================================
# Goal: Create specialized agents for different content types
# Pattern: Each agent is an LLM expert in one content type
# Key: Agents have focused instructions for their specialty
#
# INSTRUCTIONS:
# 1. Complete TextModerationAgent - handles text content
# 2. Complete ImageModerationAgent - handles image content
# 3. Complete GeneralModerationAgent - fallback for all types
# 4. Define clear instructions for each agent's specialty
# 5. Configure appropriate response formats (JSON)
#
# HINT: Each agent should be good at one thing, not everything
# ============================================================================

class TextModerationAgent(LlmAgent):
    """
    Specialist agent for text content moderation.

    Expert in analyzing text for policy violations, toxicity,
    spam, and other text-specific issues.
    """
    def __init__(self, model: str):
        # TODO 2.1: Define instruction for text moderation specialist
        # Should: Analyze text content, detect violations, explain reasoning
        # Focus: Text-specific issues (toxicity, spam, hate speech, etc.)
        # Output: JSON with decision, confidence, reasoning
        instruction = """TODO: Your instruction here

Your expertise:
- Detecting toxic language and hate speech
- Identifying spam and misleading content
- Analyzing text for policy violations

Output JSON format:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation"
}
"""

        super().__init__(
            name="text_moderator",
            model=model,
            instruction=instruction,
            generate_content_config=GenerateContentConfig(
                temperature=0.3,
                max_output_tokens=8192,
                response_mime_type="application/json"
            )
        )


class ImageModerationAgent(LlmAgent):
    """
    Specialist agent for image content moderation.

    Expert in analyzing images for policy violations, inappropriate
    content, and other visual safety issues.
    """
    def __init__(self, model: str):
        # TODO 2.2: Define instruction for image moderation specialist
        # Should: Analyze image descriptions, detect violations, explain reasoning
        # Focus: Image-specific issues (inappropriate content, violence, etc.)
        # Output: JSON with decision, confidence, reasoning
        instruction = """TODO: Your instruction here

Your expertise:
- Detecting inappropriate visual content
- Identifying violence or disturbing imagery
- Analyzing images for policy violations

Output JSON format:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation"
}
"""

        super().__init__(
            name="image_moderator",
            model=model,
            instruction=instruction,
            generate_content_config=GenerateContentConfig(
                temperature=0.3,
                max_output_tokens=8192,
                response_mime_type="application/json"
            )
        )


class GeneralModerationAgent(LlmAgent):
    """
    General-purpose agent for any content type.

    Fallback agent when specialist isn't available or content
    type is unknown. Jack-of-all-trades moderator.
    """
    def __init__(self, model: str):
        # TODO 2.3: Define instruction for general moderation
        # Should: Handle any content type, provide reasonable moderation
        # Focus: General safety and policy compliance
        # Output: JSON with decision, confidence, reasoning
        instruction = """TODO: Your instruction here

Your role:
- Handle any content type (text, images, video, audio, unknown)
- Provide reasonable moderation decisions
- Maintain safety and policy compliance

Output JSON format:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation"
}
"""

        super().__init__(
            name="general_moderator",
            model=model,
            instruction=instruction,
            generate_content_config=GenerateContentConfig(
                temperature=0.4,
                max_output_tokens=8192,
                response_mime_type="application/json"
            )
        )


# ============================================================================
# TODO 3: Implement Routing Logic (~20 min)
# ============================================================================
# Goal: Create intelligent routing algorithm to select best agent
# Pattern: Analyze content → match to specialist → calculate confidence
# Key: Simple rules-based routing with confidence scoring
#
# INSTRUCTIONS:
# 1. Implement content type classification
# 2. Create agent selection algorithm
# 3. Calculate routing confidence scores
# 4. Implement fallback logic for edge cases
# 5. Build routing decision with reasoning
#
# HINT: Start simple - direct content type to specialist mapping
# ============================================================================

class ContentRouter:
    """
    Intelligent router that directs content to appropriate agents.

    Analyzes content and routes to the best specialist agent based
    on content type, complexity, and agent availability.
    """

    def __init__(self, agents: Dict[str, LlmAgent]):
        """Initialize router with available agents"""
        self.agents = agents
        self.routing_stats = {
            'total_routed': 0,
            'by_agent': {name: 0 for name in agents.keys()},
            'by_type': {}
        }

    def route(self, content: ContentItem) -> RoutingDecision:
        """
        Route content to appropriate agent.

        TODO 3.1: Implement core routing logic
        Returns: RoutingDecision with selected agent and confidence
        """
        self.routing_stats['total_routed'] += 1

        # TODO 3.2: Classify content and determine best agent
        # Map content types to specialist agents:
        # - TEXT → text_moderator
        # - IMAGE → image_moderator
        # - VIDEO, AUDIO, UNKNOWN → general_moderator
        pass  # TODO: Implement routing logic

    def _select_agent(self, content: ContentItem) -> tuple[str, float]:
        """
        Select best agent for content with confidence score.

        TODO 3.3: Implement agent selection algorithm
        Returns: (agent_name, confidence_score)
        """
        # TODO: Map content type to agent
        # High confidence (0.9) for exact specialist matches
        # Medium confidence (0.7) for general agent
        # Consider content complexity in confidence calculation
        pass  # TODO: Implement agent selection

    def _get_alternative_agent(self, content: ContentItem,
                               primary_agent: str) -> Optional[str]:
        """
        Get alternative agent for fallback.

        TODO 3.4: Implement fallback agent selection
        Returns: Alternative agent name or None
        """
        # TODO: Return general_moderator as fallback if not already selected
        # Return None if general_moderator is primary (no alternative)
        pass  # TODO: Implement alternative selection

    def _build_routing_reasoning(self, content: ContentItem,
                                 agent: str, confidence: float) -> str:
        """
        Build human-readable reasoning for routing decision.

        TODO 3.5: Create clear explanation of routing choice
        Returns: Reasoning string
        """
        # TODO: Build explanation mentioning:
        # - Content type
        # - Selected specialist
        # - Confidence level
        # - Complexity if relevant
        pass  # TODO: Implement reasoning

    def get_stats(self) -> Dict[str, Any]:
        """Get routing statistics"""
        return {
            'total_routed': self.routing_stats['total_routed'],
            'by_agent': self.routing_stats['by_agent'].copy(),
            'by_type': self.routing_stats['by_type'].copy()
        }


# ============================================================================
# TODO 4: Create Routing Orchestrator (~15 min)
# ============================================================================
# Goal: Build complete workflow: route → execute → return result
# Pattern: Orchestrator coordinates router + agents + error handling
# Key: Simple workflow with clear error handling and statistics
#
# INSTRUCTIONS:
# 1. Complete ContentModerationSystem initialization
# 2. Implement route_and_moderate workflow
# 3. Add error handling and fallback logic
# 4. Implement batch processing
# 5. Add performance statistics tracking
#
# HINT: Keep workflow simple - route, execute, handle errors, return result
# ============================================================================

class ContentModerationSystem:
    """
    Complete content moderation system with intelligent routing.

    Orchestrates routing decisions and agent execution to provide
    comprehensive content moderation with specialist expertise.
    """

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """
        Initialize moderation system with routing and agents.

        TODO 4.1: Set up routing system components
        """
        # TODO: Initialize all specialist agents
        # TODO: Create router with agents
        # TODO: Initialize statistics tracking
        pass  # TODO: Implement initialization

    async def route_and_moderate(self, content: ContentItem) -> ModerationResult:
        """
        Route content to appropriate agent and execute moderation.

        TODO 4.2: Implement complete routing and moderation workflow
        Returns: ModerationResult with decision and metadata
        """
        try:
            # TODO 4.3: Use router to get routing decision
            # TODO 4.4: Get selected agent and execute moderation
            # TODO 4.5: Parse agent response and create result
            pass  # TODO: Implement workflow

        except Exception as e:
            # TODO 4.6: Handle errors and create error result
            pass  # TODO: Implement error handling

    def _parse_agent_response(self, content_id: str, response: str,
                             routing_decision: RoutingDecision) -> ModerationResult:
        """
        Parse agent JSON response into ModerationResult.

        TODO 4.7: Parse JSON response from agent
        """
        import json
        # TODO: Parse JSON response and create ModerationResult
        pass  # TODO: Implement parsing

    def _create_error_result(self, content_id: str, error: str) -> ModerationResult:
        """Create error result for failed processing"""
        return ModerationResult(
            content_id=content_id,
            decision='review',
            confidence=0.0,
            reasoning=f'Error during processing: {error}',
            agent_name='error_handler'
        )

    async def moderate_batch(self, content_items: List[ContentItem]) -> List[ModerationResult]:
        """
        Process multiple content items in batch.

        TODO 4.8: Implement batch processing with parallel execution
        """
        # TODO: Use asyncio.gather to process items in parallel
        pass  # TODO: Implement batch processing

    def get_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        # TODO: Return combined system and routing statistics
        pass  # TODO: Implement stats


# ============================================================================
# TODO 5: Build Demo & Testing (~15 min)
# ============================================================================
# Goal: Create demonstration showing routing in action
# Pattern: Sample content → route → moderate → display results
# Key: Show different content types routing to appropriate specialists
#
# INSTRUCTIONS:
# 1. Create diverse sample content (text, images, etc.)
# 2. Demonstrate single content routing
# 3. Show batch processing
# 4. Display routing statistics
# 5. Test edge cases (unknown content, errors)
#
# HINT: Good demo shows routing intelligence with varied examples
# ============================================================================

async def demo_routing_system():
    """
    Demonstrate intelligent routing system.

    TODO 5.1: Create comprehensive demo showing routing capabilities
    """
    print("=" * 70)
    print("Lesson 5: Intelligent Routing Demo")
    print("=" * 70)

    # TODO 5.2: Initialize moderation system
    # TODO 5.3: Create diverse sample content
    # TODO 5.4: Demonstrate single content routing
    # TODO 5.5: Demonstrate batch processing
    # TODO 5.6: Display routing statistics
    # TODO 5.7: Test edge cases

    print("\n" + "=" * 70)
    print("✅ Demo Complete!")
    print("=" * 70)


# ============================================================================
# Main Entry Point
# ============================================================================

def setup_vertex_ai():
    """
    Setup Vertex AI environment for ADK agents.

    Returns configuration for connecting to Vertex AI Gemini.
    """
    project_id = os.getenv('PROJECT_ID')
    location = os.getenv('LOCATION', 'global')

    if not project_id:
        print("⚠️  Error: PROJECT_ID environment variable not set")
        print("   Set it with: export PROJECT_ID='your-gcp-project-id'")
        print("   Example: export PROJECT_ID='your-gcp-project-id'")
        return None

    # ADK's runner builds its own Gemini client from these three variables; it does not read PROJECT_ID or LOCATION
    os.environ.setdefault('GOOGLE_GENAI_USE_VERTEXAI', 'TRUE')
    os.environ.setdefault('GOOGLE_CLOUD_PROJECT', project_id)
    os.environ.setdefault('GOOGLE_CLOUD_LOCATION', location)

    print(f"🔧 Vertex AI Configuration:")
    print(f"   Project: {project_id}")
    print(f"   Location: {location}")

    # Initialize Vertex AI Gemini client
    client = genai.Client(
        vertexai=True,
        project=project_id,
        location=location
    )
    print(f"✅ Initialized Vertex AI Gemini client\n")

    return {
        'project_id': project_id,
        'location': location,
        'client': client
    }


async def main():
    """Main entry point for lesson"""
    # Setup Vertex AI
    config = setup_vertex_ai()
    if not config:
        return

    # Run demo
    await demo_routing_system()


if __name__ == "__main__":
    asyncio.run(main())
