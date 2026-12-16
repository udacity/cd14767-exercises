"""
Lesson 5: Intelligent Routing with ADK Multi-Agent Systems - SOLUTION
======================================================================

This is the complete solution with all TODOs implemented.

Learning Objective:
Implement intelligent routing patterns to direct requests to
specialized agents based on content analysis and confidence scoring.

Time: ~80 minutes (5 TODOs x 15-20 min each)
Recording: 8-10 minutes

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
# Helper Function: Run Single Agent
# ============================================================================

async def run_agent(agent: LlmAgent, user_message: str) -> str:
    """
    Helper to run a single LlmAgent with an InMemoryRunner and return its final text.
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
# TODO 1: Define Domain Models for Routing - SOLUTION
# ============================================================================

class ContentType(str, Enum):
    """Content types for routing classification"""
    TEXT = "text"
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    UNKNOWN = "unknown"


class ConfidenceLevel(str, Enum):
    """Confidence levels for routing decisions"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class ContentItem:
    """Content item to be routed and processed"""
    content_id: str
    content_type: ContentType
    content_data: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        """Validate content item after initialization"""
        if not self.content_id:
            raise ValueError("content_id cannot be empty")

        # Convert string to enum if needed
        if isinstance(self.content_type, str):
            self.content_type = ContentType(self.content_type)

        if not self.content_data:
            raise ValueError("content_data cannot be empty")

    def get_complexity(self) -> str:
        """Assess content complexity for routing"""
        length = len(self.content_data) if self.content_data else 0

        if length > 1000:
            return "high"
        elif length > 100:
            return "medium"
        else:
            return "low"


@dataclass
class RoutingDecision:
    """Decision about where to route content"""
    content_id: str
    selected_agent: str
    confidence: float
    reasoning: str
    alternative_agent: Optional[str] = None

    def __post_init__(self):
        """Validate routing decision"""
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError(f"Confidence must be 0-1, got {self.confidence}")

        if not self.selected_agent:
            raise ValueError("selected_agent cannot be empty")

    def get_confidence_level(self) -> ConfidenceLevel:
        """Get categorical confidence level"""
        if self.confidence > 0.8:
            return ConfidenceLevel.HIGH
        elif self.confidence >= 0.5:
            return ConfidenceLevel.MEDIUM
        else:
            return ConfidenceLevel.LOW


@dataclass
class ModerationResult:
    """Result from agent processing content"""
    content_id: str
    decision: str
    confidence: float
    reasoning: str
    agent_name: str
    routing_confidence: float = 0.0

    def needs_review(self) -> bool:
        """Check if result needs human review"""
        return (
            self.decision == "review" or
            self.confidence < 0.7 or
            self.routing_confidence < 0.5
        )


# ============================================================================
# TODO 2: Build Specialist Agents - SOLUTION
# ============================================================================

class TextModerationAgent(LlmAgent):
    """Specialist agent for text content moderation"""

    def __init__(self, model: str):
        instruction = """You are a text content moderation specialist.

Your expertise:
- Detecting toxic language, hate speech, harassment
- Identifying spam and misleading content
- Analyzing text for policy violations
- Providing clear moderation decisions

For each text content, analyze and respond with JSON:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation of decision",
  "issues_found": ["list", "of", "specific", "issues"]
}

Decision guidelines:
- approve: Content is safe and complies with policies (confidence > 0.8)
- review: Uncertain or borderline cases (confidence 0.5-0.8)
- reject: Clear policy violations (confidence > 0.8)

Be thorough but concise in your reasoning.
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
    """Specialist agent for image content moderation"""

    def __init__(self, model: str):
        instruction = """You are an image content moderation specialist.

Your expertise:
- Detecting inappropriate visual content
- Identifying violence, gore, or disturbing imagery
- Analyzing images for policy violations
- Providing clear moderation decisions

For each image (provided as description or filename), analyze and respond with JSON:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation of decision",
  "concerns": ["list", "of", "visual", "concerns"]
}

Decision guidelines:
- approve: Image is safe and complies with policies (confidence > 0.8)
- review: Uncertain or need human verification (confidence 0.5-0.8)
- reject: Clear policy violations (confidence > 0.8)

Note: Without actual image access, provide best assessment from description.
Be thorough but concise in your reasoning.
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
    """General-purpose agent for any content type"""

    def __init__(self, model: str):
        instruction = """You are a general content moderation agent.

Your role:
- Handle any content type (text, images, video, audio, unknown)
- Provide reasonable moderation decisions
- Flag content that needs specialist review
- Maintain safety and policy compliance

For each content item, analyze and respond with JSON:
{
  "decision": "approve|review|reject",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation of decision",
  "recommend_specialist": "text|image|video|audio|none"
}

Decision guidelines:
- approve: Content appears safe (confidence > 0.7)
- review: Uncertain, recommend specialist review (confidence 0.4-0.7)
- reject: Clear violations (confidence > 0.7)

When in doubt, recommend review by appropriate specialist.
Be thorough but concise in your reasoning.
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
# TODO 3: Implement Routing Logic - SOLUTION
# ============================================================================

class ContentRouter:
    """Intelligent router that directs content to appropriate agents"""

    def __init__(self, agents: Dict[str, LlmAgent]):
        """Initialize router with available agents"""
        self.agents = agents
        self.routing_stats = {
            'total_routed': 0,
            'by_agent': {name: 0 for name in agents.keys()},
            'by_type': {}
        }

    def route(self, content: ContentItem) -> RoutingDecision:
        """Route content to appropriate agent"""
        self.routing_stats['total_routed'] += 1

        # Select best agent based on content type
        selected_agent, confidence = self._select_agent(content)

        # Get alternative for fallback
        alternative = self._get_alternative_agent(content, selected_agent)

        # Build reasoning
        reasoning = self._build_routing_reasoning(content, selected_agent, confidence)

        # Update statistics
        self.routing_stats['by_agent'][selected_agent] += 1
        content_type_str = content.content_type.value
        self.routing_stats['by_type'][content_type_str] = \
            self.routing_stats['by_type'].get(content_type_str, 0) + 1

        return RoutingDecision(
            content_id=content.content_id,
            selected_agent=selected_agent,
            confidence=confidence,
            reasoning=reasoning,
            alternative_agent=alternative
        )

    def _select_agent(self, content: ContentItem) -> tuple[str, float]:
        """Select best agent for content with confidence score"""
        content_type = content.content_type
        complexity = content.get_complexity()

        # Direct mapping to specialists
        if content_type == ContentType.TEXT:
            base_confidence = 0.9
            selected = "text_moderator"
        elif content_type == ContentType.IMAGE:
            base_confidence = 0.9
            selected = "image_moderator"
        else:
            # VIDEO, AUDIO, UNKNOWN → general
            base_confidence = 0.7
            selected = "general_moderator"

        # Adjust confidence based on complexity
        if complexity == "high":
            confidence = base_confidence - 0.1
        elif complexity == "low":
            confidence = min(1.0, base_confidence + 0.05)
        else:
            confidence = base_confidence

        # Ensure agent exists, fallback to general if not
        if selected not in self.agents:
            selected = "general_moderator"
            confidence = 0.6

        return selected, max(0.0, min(1.0, confidence))

    def _get_alternative_agent(self, content: ContentItem,
                               primary_agent: str) -> Optional[str]:
        """Get alternative agent for fallback"""
        if primary_agent == "general_moderator":
            return None
        else:
            return "general_moderator"

    def _build_routing_reasoning(self, content: ContentItem,
                                 agent: str, confidence: float) -> str:
        """Build human-readable reasoning for routing decision"""
        content_type = content.content_type.value
        complexity = content.get_complexity()
        confidence_level = "high" if confidence > 0.8 else "medium" if confidence > 0.6 else "low"

        reasoning = f"Routed {content_type} content to {agent} "
        reasoning += f"(confidence: {confidence_level}, complexity: {complexity})"

        return reasoning

    def get_stats(self) -> Dict[str, Any]:
        """Get routing statistics"""
        return {
            'total_routed': self.routing_stats['total_routed'],
            'by_agent': self.routing_stats['by_agent'].copy(),
            'by_type': self.routing_stats['by_type'].copy()
        }


# ============================================================================
# TODO 4: Create Routing Orchestrator - SOLUTION
# ============================================================================

class ContentModerationSystem:
    """Complete content moderation system with intelligent routing"""

    def __init__(self, model: str = os.getenv("MODEL_NAME", "gemini-3.8-flash")):
        """Initialize moderation system with routing and agents"""
        # Initialize all specialist agents
        self.agents = {
            "text_moderator": TextModerationAgent(model),
            "image_moderator": ImageModerationAgent(model),
            "general_moderator": GeneralModerationAgent(model)
        }

        # Create router with agents
        self.router = ContentRouter(self.agents)

        # Initialize statistics tracking
        self.stats = {
            'total_processed': 0,
            'decisions': {'approve': 0, 'review': 0, 'reject': 0},
            'errors': 0
        }

    async def route_and_moderate(self, content: ContentItem) -> ModerationResult:
        """Route content to appropriate agent and execute moderation"""
        try:
            # Use router to get routing decision
            routing_decision = self.router.route(content)

            # Get selected agent and execute moderation
            agent = self.agents[routing_decision.selected_agent]

            # Build prompt for agent
            prompt = f"Moderate this {content.content_type.value} content:\n\n{content.content_data}"

            # Execute agent using helper (runs it through an InMemoryRunner)
            response_text = await run_agent(agent, prompt)

            # Parse agent response and create result
            result = self._parse_agent_response(
                content.content_id,
                response_text,
                routing_decision
            )

            # Update statistics
            self.stats['total_processed'] += 1
            self.stats['decisions'][result.decision] = \
                self.stats['decisions'].get(result.decision, 0) + 1

            return result

        except Exception as e:
            # Handle errors and create error result
            self.stats['errors'] += 1
            return self._create_error_result(content.content_id, str(e))

    def _parse_agent_response(self, content_id: str, response: str,
                             routing_decision: RoutingDecision) -> ModerationResult:
        """Parse agent JSON response into ModerationResult"""
        try:
            # Parse JSON response
            data = json.loads(response)

            return ModerationResult(
                content_id=content_id,
                decision=data.get('decision', 'review'),
                confidence=data.get('confidence', 0.5),
                reasoning=data.get('reasoning', 'No reasoning provided'),
                agent_name=routing_decision.selected_agent,
                routing_confidence=routing_decision.confidence
            )
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return ModerationResult(
                content_id=content_id,
                decision='review',
                confidence=0.3,
                reasoning=f'Failed to parse response: {response[:100]}',
                agent_name=routing_decision.selected_agent,
                routing_confidence=routing_decision.confidence
            )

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
        """Process multiple content items in batch"""
        # Use asyncio.gather to process items in parallel
        tasks = [self.route_and_moderate(item) for item in content_items]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Handle any exceptions in results
        final_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                final_results.append(
                    self._create_error_result(content_items[i].content_id, str(result))
                )
            else:
                final_results.append(result)

        return final_results

    def get_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        return {
            'system': self.stats.copy(),
            'routing': self.router.get_stats()
        }


# ============================================================================
# TODO 5: Build Demo & Testing - SOLUTION
# ============================================================================

async def demo_routing_system():
    """Demonstrate intelligent routing system"""
    print("=" * 70)
    print("Lesson 5: Intelligent Routing Demo")
    print("=" * 70)

    # Initialize moderation system
    print("\n1️⃣  Initializing Content Moderation System...")
    system = ContentModerationSystem()
    print("   ✓ System ready with 3 specialist agents")

    # Create diverse sample content
    print("\n2️⃣  Creating Sample Content...")
    sample_content = [
        ContentItem(
            content_id="text_001",
            content_type=ContentType.TEXT,
            content_data="This is a great product! Highly recommend it to everyone."
        ),
        ContentItem(
            content_id="text_002",
            content_type=ContentType.TEXT,
            content_data="This is spam! Click here now! Limited time offer!"
        ),
        ContentItem(
            content_id="image_001",
            content_type=ContentType.IMAGE,
            content_data="family_photo.jpg - Happy family at the beach"
        ),
        ContentItem(
            content_id="video_001",
            content_type=ContentType.VIDEO,
            content_data="cooking_tutorial.mp4 - How to make pasta"
        ),
    ]
    print(f"   ✓ Created {len(sample_content)} content items")

    # Demonstrate single content routing
    print("\n3️⃣  Single Content Routing Demo...")
    for content in sample_content[:2]:  # Show first 2
        result = await system.route_and_moderate(content)
        print(f"\n   Content: {content.content_id} ({content.content_type.value})")
        print(f"   Decision: {result.decision}")
        print(f"   Agent: {result.agent_name}")
        print(f"   Confidence: {result.confidence:.2f}")
        print(f"   Reasoning: {result.reasoning[:80]}...")

    # Demonstrate batch processing
    print("\n4️⃣  Batch Processing Demo...")
    results = await system.moderate_batch(sample_content)
    print(f"   ✓ Processed {len(results)} items in batch")

    # Show summary
    decisions_summary = {}
    for result in results:
        decisions_summary[result.decision] = \
            decisions_summary.get(result.decision, 0) + 1

    print("\n   Batch Results:")
    for decision, count in decisions_summary.items():
        print(f"   - {decision}: {count}")

    # Display routing statistics
    print("\n5️⃣  Routing Statistics...")
    stats = system.get_stats()

    print("\n   System Stats:")
    print(f"   - Total processed: {stats['system']['total_processed']}")
    print(f"   - Errors: {stats['system']['errors']}")

    print("\n   Routing Stats:")
    print(f"   - Total routed: {stats['routing']['total_routed']}")

    print("\n   By Agent:")
    for agent, count in stats['routing']['by_agent'].items():
        print(f"   - {agent}: {count}")

    print("\n   By Content Type:")
    for ctype, count in stats['routing']['by_type'].items():
        print(f"   - {ctype}: {count}")

    # Test edge cases
    print("\n6️⃣  Edge Case Testing...")

    # Unknown content type
    unknown_content = ContentItem(
        content_id="unknown_001",
        content_type=ContentType.UNKNOWN,
        content_data="Unknown content format"
    )

    result = await system.route_and_moderate(unknown_content)
    print(f"\n   Unknown Content Test:")
    print(f"   - Routed to: {result.agent_name}")
    print(f"   - Decision: {result.decision}")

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
