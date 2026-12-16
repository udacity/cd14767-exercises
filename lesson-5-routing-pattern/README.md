# Lesson 5: Intelligent Routing with ADK Multi-Agent Systems

**Module**: C2.M5 | **Duration**: 80 minutes | **Type**: Practical Implementation

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:

1. **Classify content** to determine appropriate specialist agents
2. **Implement routing logic** with confidence scoring and fallbacks
3. **Build complete workflows** integrating routing with agent execution

## ⏱️ Expected Time Commitment

### Total Duration: 80 minutes

#### Phase 1: Understanding Routing (15 min)
- **5 min**: Routing patterns overview (watch video)
- **5 min**: Content classification strategies
- **5 min**: Exploring starter code structure

#### Phase 2: Implementation (50 min)
- **10 min**: TODO 1 - Define domain models for routing
- **10 min**: TODO 2 - Build specialist agents
- **15 min**: TODO 3 - Implement routing logic
- **10 min**: TODO 4 - Create routing orchestrator
- **5 min**: TODO 5 - Build demo and testing

#### Phase 3: Testing & Review (15 min)
- **5 min**: Test with different content types
- **5 min**: Review solution code
- **5 min**: Understanding routing patterns and best practices

## 📚 What You'll Build

A content moderation system that intelligently routes different content types (text, images, video) to appropriate specialist agents based on content analysis and confidence scoring.

### System Components

1. **Domain Models** - Content items, routing decisions, moderation results
2. **Specialist Agents** - Text moderator, image moderator, general moderator
3. **Routing Logic** - Content classification and agent selection algorithm
4. **Orchestrator** - Complete workflow coordinating routing and agent execution
5. **Demo System** - Comprehensive testing showing routing in action

## 💡 Key Concepts

### Routing Patterns
- **Content-Based Routing**: Direct content to appropriate specialists
- **Confidence Scoring**: Quantify routing decision quality
- **Fallback Strategies**: Handle edge cases and unknown content types
- **Performance Tracking**: Monitor routing effectiveness

### Agent Specialization
- **Text Specialist**: Expert in text moderation (toxicity, spam, violations)
- **Image Specialist**: Expert in image moderation (inappropriate content, violence)
- **General Agent**: Fallback handler for any content type

### Routing Intelligence
- Simple type-to-specialist mapping
- Complexity-aware confidence adjustment
- Alternative agent selection for fallbacks
- Clear reasoning for routing decisions

## 🎓 Before You Begin

### Prerequisites
- Completed Lesson 4 (LoopAgent)
- Understanding of ADK LlmAgent
- Basic async/await Python knowledge

### Setup Verification
```bash
# Verify ADK installation
python -c "from google.adk.agents import LlmAgent; print('✓ ADK ready')"

# Set GCP Project ID and Location
export PROJECT_ID="your-gcp-project-id"
export LOCATION="global"  # gemini-3.8-flash is not served on us-central1
export MODEL_NAME="gemini-3.8-flash"  # optional: the code uses this model unless you set another

# Example for Udacity course:
# export PROJECT_ID="your-gcp-project-id"

# Ensure you're authenticated with GCP
gcloud auth application-default login

# Navigate to lesson directory
cd lesson-5-routing-pattern/exercises/starter
```

## 🏗️ Implementation Guide

### TODO 1: Define Domain Models (~10 min)
Create data structures for content, routing decisions, and results.

**Key Tasks:**
- Define ContentType enum and validation
- Implement ContentItem with complexity assessment
- Create RoutingDecision with confidence levels
- Build ModerationResult with review logic

**Learning Focus:** Clean data modeling for routing systems

### TODO 2: Build Specialist Agents (~10 min)
Create specialized LLM agents for different content types.

**Key Tasks:**
- Implement TextModerationAgent with focused instructions
- Create ImageModerationAgent for visual content
- Build GeneralModerationAgent as fallback
- Configure JSON response formats

**Learning Focus:** Agent specialization and prompt engineering

### TODO 3: Implement Routing Logic (~15 min)
Create intelligent routing algorithm to select best agent.

**Key Tasks:**
- Implement content type classification
- Build agent selection algorithm
- Calculate routing confidence scores
- Add fallback logic and reasoning

**Learning Focus:** Intelligent routing decision-making

### TODO 4: Create Routing Orchestrator (~10 min)
Build complete workflow coordinating routing and execution.

**Key Tasks:**
- Initialize routing system with agents
- Implement route-and-moderate workflow
- Add error handling and statistics
- Support batch processing

**Learning Focus:** Workflow orchestration patterns

### TODO 5: Build Demo & Testing (~5 min)
Create demonstration showing routing in action.

**Key Tasks:**
- Create diverse sample content
- Demonstrate single and batch routing
- Display routing statistics
- Test edge cases

**Learning Focus:** System validation and testing

## 📊 Assessment Criteria

### Routing Intelligence (50%)
- Correct content-to-agent mapping
- Appropriate confidence scoring
- Effective fallback handling
- Clear routing reasoning

### Code Quality (30%)
- Clean, readable implementation
- Proper error handling
- Good code organization
- Following ADK best practices

### Testing & Validation (20%)
- Comprehensive demo coverage
- Edge case handling
- Clear output and statistics
- Working end-to-end system

## 🎯 Success Criteria

Your implementation should:
- ✅ Route text content to text_moderator
- ✅ Route image content to image_moderator
- ✅ Route unknown content to general_moderator
- ✅ Calculate appropriate confidence scores
- ✅ Handle errors gracefully
- ✅ Process content in batches
- ✅ Display routing statistics

## 🚀 Getting Started

1. **Review the starter code** in `exercises/starter/main.py`
2. **Read through all TODOs** to understand the structure
3. **Implement sequentially** starting with TODO 1
4. **Test frequently** as you complete each section
5. **Compare with solution** after attempting implementation

## 💡 Tips for Success

- **Start simple**: Basic content type matching before optimizing
- **Test incrementally**: Verify each TODO before moving forward
- **Use the solution**: Reference when stuck, but try first
- **Think about edge cases**: Unknown content, missing data, errors
- **Focus on routing**: This lesson is about intelligent routing, not complex moderation logic

## 🔗 Related Concepts

- **Lesson 4**: LoopAgent for iterative refinement
- **Lesson 6**: Parallelization patterns (coming next)
- **Real-world applications**: Content moderation, request routing, load balancing

## 📝 Recording Guide (For Instructors)

**Duration**: 8-10 minutes

1. **Concept Overview** (2-3 min)
   - What is intelligent routing?
   - Why use specialized agents?
   - Real-world routing patterns

2. **Code Walkthrough** (3-4 min)
   - Show simple routing function
   - Demonstrate confidence scoring
   - Explain fallback strategy

3. **Implementation Tips** (2-3 min)
   - Common routing mistakes
   - Testing strategies
   - When to use routing vs single agent

---

Ready to build your routing system? Open `exercises/starter/main.py` and let's get started! 🚀
