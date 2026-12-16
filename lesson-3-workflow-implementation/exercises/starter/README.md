# Lesson 3: Implementing Agentic Workflows with ADK

## Overview

In this lesson, you'll build a **small multi-step agent** using Google's Agent Development Kit (ADK). You'll learn how to define agent classes, integrate Vertex AI Gemini for LLM capabilities, and coordinate multi-step workflows using ADK's built-in orchestration patterns.

**Project**: Customer Support Ticket Processing System
**Time Estimate**: 120 minutes (2 hours)
**TODOs**: 5 focused exercises

## Learning Objectives

By completing this lesson, you will be able to:

1. ✅ **Define agent classes and their components**
   - Create custom agent classes inheriting from ADK's `LlmAgent`
   - Configure system prompts to define agent behavior
   - Structure agents for specific tasks

2. ✅ **Integrate LLM calls to Vertex AI Gemini**
   - Initialize Vertex AI Gemini client
   - Configure models and generation parameters
   - Connect agents to LLM capabilities

3. ✅ **Utilize ADK's SequentialAgent and ParallelAgent**
   - Build sequential workflows for dependent tasks
   - Build parallel workflows for concurrent execution
   - Combine patterns in hybrid workflows

4. ✅ **Coordinate multi-step agent execution**
   - Pass data between workflow steps
   - Implement conditional routing based on classification
   - Build complete end-to-end workflows

5. ✅ **Test small multi-step agent workflows**
   - Design comprehensive test scenarios
   - Validate workflow correctness
   - Measure and optimize performance

## Prerequisites

### Required Knowledge
- Python async/await syntax
- Basic understanding of LLMs
- Familiarity with Google Cloud (from Lesson 1)

### Required Setup
- Google Cloud Project with Vertex AI API enabled
- Python 3.8 or higher
- Environment variables configured (`PROJECT_ID`, `LOCATION`)

### Required Packages
```bash
pip install google-genai google-adk
```

## Project Structure

```
lesson-3-workflow-implementation/
├── exercises/
│   ├── starter/
│   │   ├── main.py          # ← You'll complete 5 TODOs here
│   │   └── README.md        # ← You are here
│   └── solution/
│       └── main.py          # Reference solution (check after completing)
```

## The TODOs

### TODO 1: Define ADK Agent Classes (20 minutes)

**Goal**: Create two specialized agent classes using ADK's `LlmAgent`.

**What You'll Build**:
- `TicketClassifierAgent` - Classifies support tickets by category and priority
- `TicketResolverAgent` - Generates resolution steps for classified tickets

**Key Concepts**:
- Agent class inheritance from `LlmAgent`
- System prompts that define agent behavior
- Agent initialization with model configuration

**Approach**:
1. Import `LlmAgent` from `google.adk.agents`
2. Create class that inherits from `LlmAgent`
3. Define system prompt in `__init__` method
4. Call `super().__init__()` with name, model and instruction

**Example Pattern**:
```python
from google.adk.agents import LlmAgent

class MyAgent(LlmAgent):
    def __init__(self, model):
        instruction = "You are an agent that..."
        super().__init__(
            name="my_agent",
            model=model,
            instruction=instruction
        )
```

**Tips**:
- Make system prompts specific and actionable
- Request JSON output for structured data
- Include clear guidelines for classification/resolution

---

### TODO 2: Integrate Vertex AI Gemini (25 minutes)

**Goal**: Connect your agents to Vertex AI Gemini for LLM capabilities.

**What You'll Build**:
- Vertex AI Gemini client initialization
- Model selection and configuration
- Agent initialization with the model
- Test integration with sample ticket

**Key Concepts**:
- Vertex AI client setup with project and location
- Model selection (`gemini-3.8-flash`)
- Generation configuration (temperature, tokens, etc.)
- Testing LLM integration

**Approach**:
1. Create Vertex AI client: `genai.Client(vertexai=True, ...)`
2. Select model: `model_name = os.getenv('MODEL_NAME', 'gemini-3.8-flash')`
3. Initialize agents with the model
4. Test with `await run_agent(agent, input)` (the helper in `../solution/main.py`)

**Configuration Recommendations**:
- **Classification**: Low temperature (0.3-0.5) for consistency
- **Resolution**: Medium temperature (0.5-0.7) for creative solutions
- **Max tokens**: 256-512 for most responses

**Tips**:
- Use `response_mime_type="application/json"` for structured output
- Start with lower temperature for predictable results
- Test incrementally (classifier first, then resolver)

---

### TODO 3: Use SequentialAgent & ParallelAgent (30 minutes)

**Goal**: Build workflows using ADK's coordination patterns.

**What You'll Build**:
- Sequential workflow: classify → resolve → format (steps depend on each other)
- Parallel workflow: multiple analyses at once (independent tasks)
- Hybrid workflow: parallel analysis → sequential resolution

**Key Concepts**:
- **SequentialAgent**: Executes agents in order, passing output between steps
- **ParallelAgent**: Executes agents concurrently for speed
- **Hybrid patterns**: Combine both for complex workflows

**Approach**:
1. Import coordination agents: `from google.adk.agents import SequentialAgent, ParallelAgent`
2. Create sequential: `SequentialAgent(name="sequential_workflow", sub_agents=[agent1, agent2, agent3])`
3. Create parallel: `ParallelAgent(name="parallel_workflow", sub_agents=[agent4, agent5, agent6])` (an agent belongs to one workflow only)
4. Test each pattern with sample tickets

**When to Use Each Pattern**:
- **Sequential**: When each step needs the previous step's output
  - Example: classify → resolve → format
- **Parallel**: When tasks are independent and can run at the same time
  - Example: sentiment analysis + urgency detection + categorization
- **Hybrid**: When you need both
  - Example: parallel analysis → sequential resolution

**Tips**:
- Sequential is easier but slower
- Parallel is faster but requires independent tasks
- Test both to see the performance difference

---

### TODO 4: Coordinate Multi-Step Execution (25 minutes)

**Goal**: Build a complete multi-step workflow with data passing and conditional routing.

**What You'll Build**:
- `SupportWorkflow` class that orchestrates the entire ticket processing pipeline
- Data flow between workflow steps
- Conditional routing (different resolvers for different ticket types)
- End-to-end ticket processing

**Key Concepts**:
- Multi-step workflow coordination
- Passing context between steps
- Conditional logic based on classification results
- Specialized agents for different scenarios

**Workflow Steps**:
1. **Classify** → Get category and priority from ticket text
2. **Route** → Select appropriate resolver based on category
3. **Resolve** → Generate solution using specialized resolver
4. **Format** → Create complete result with all information

**Approach**:
1. Implement `SupportWorkflow.__init__()` to store agents
2. Implement `SupportWorkflow.process()` with 4 steps
3. Pass classification result to resolver
4. Return comprehensive result dictionary

**Tips**:
- Think of it as a pipeline where each step adds information
- Use `await run_agent(agent, input)` for each step (the helper in `../solution/main.py`)
- Store intermediate results to include in final output
- Handle routing with `resolvers.get(category, default_resolver)`

---

### TODO 5: Test Small Multi-Step Agent (20 minutes)

**Goal**: Create comprehensive tests to validate your multi-step agent workflow.

**What You'll Build**:
- Diverse test scenarios covering all categories and priorities
- Validation logic to check correctness
- Performance metrics (success rate, execution time)
- Analysis and recommendations

**Key Concepts**:
- Test scenario design
- Expected vs actual validation
- Metrics calculation
- Performance benchmarking

**Test Coverage**:
- ✅ All categories: billing, technical, feature_request
- ✅ All priorities: critical, high, medium, low
- ✅ Edge cases: ambiguous tickets, multiple issues
- ✅ Performance: execution time measurement

**Approach**:
1. Define test scenarios with expected outputs
2. Run workflow on each scenario
3. Compare actual vs expected results
4. Calculate metrics (success rate, accuracy, time)
5. Analyze results and suggest improvements

**Metrics to Calculate**:
- **Success Rate**: % of tests that passed
- **Category Accuracy**: % correct category classifications
- **Priority Accuracy**: % correct priority classifications
- **Average Execution Time**: Mean time per ticket

**Tips**:
- Start with 4-6 core scenarios, then add edge cases
- Allow some flexibility for edge cases (ambiguous tickets)
- Good performance is 80%+ success rate
- Execution time under 5 seconds is excellent

---

## Getting Started

### 1. Environment Setup
```bash
# Set environment variables
export PROJECT_ID="your-gcp-project-id"
export LOCATION="global"  # gemini-3.8-flash is not served on us-central1
export MODEL_NAME="gemini-3.8-flash"  # optional: the code uses this model unless you set another

# Verify setup
echo $PROJECT_ID
```

### 2. Install Dependencies
```bash
pip install google-genai google-adk
```

### 3. Verify Authentication
```bash
gcloud auth application-default login
gcloud config set project $PROJECT_ID
```

### 4. Run the Starter Code
```bash
cd lesson-3-workflow-implementation/exercises/starter
python main.py
```

You should see TODO warnings indicating what needs to be implemented.

### 5. Complete TODOs in Order
Work through TODO 1 → TODO 2 → TODO 3 → TODO 4 → TODO 5

Each TODO builds on the previous one.

## Development Workflow

### Recommended Approach

1. **Read TODO comments carefully** - Each has detailed instructions
2. **Check the solution pattern** - Example code is provided in comments
3. **Implement incrementally** - Test after each TODO
4. **Run frequently** - See your progress with `python main.py`
5. **Check the solution** - After attempting, compare with `../solution/main.py`

### Testing Strategy

**After TODO 1**: You should see TODO 2 warnings (agents defined but not connected to Gemini)

**After TODO 2**: You should see LLM classification and resolution results

**After TODO 3**: You should see three workflow patterns execute

**After TODO 4**: You should see multi-step coordination with routing

**After TODO 5**: You should see comprehensive test results with metrics

### Debugging Tips

**ImportError for ADK or Gemini**:
```bash
pip install google-genai google-adk
```

**Authentication errors**:
```bash
gcloud auth application-default login
gcloud config set project $PROJECT_ID
```

**Slow execution**:
- Expected: 1-3 seconds per LLM call
- If slower, check network connection

**JSON parsing errors**:
- Add `response_mime_type="application/json"` to config
- Make system prompt request specific JSON format

**Low accuracy in TODO 5**:
- Refine system prompts to be more specific
- Lower temperature for classification (0.3)
- Add examples in system prompt if needed

## Expected Outcomes

### What Success Looks Like

After completing all TODOs, you should have:

✅ **2-3 working agent classes** (Classifier, Resolver, optionally Formatter)
✅ **Vertex AI Gemini integration** with successful LLM calls
✅ **3 workflow patterns** (Sequential, Parallel, Hybrid)
✅ **Complete multi-step workflow** with intelligent routing
✅ **Test suite** with 80%+ success rate
✅ **Performance metrics** showing execution times

### Example Output

```
🎓 Lesson 3: Implementing Agentic Workflows with ADK
======================================================================

✅ TODO 2 SOLUTION: Integrate Vertex AI Gemini with Agents
✅ Initialized Vertex AI Gemini client
✅ Selected model: gemini-3.8-flash
✅ Initialized all agents with Gemini model

📝 Testing LLM integration with sample ticket...
   Classification Result:
   Category: technical
   Priority: high
   Reasoning: Login authentication issue affecting user access

✅ Vertex AI Gemini integration successful!

...

📊 Test Results Summary
======================================================================
✅ Overall Performance:
   Success Rate: 87.5%
   Tests Passed: 7/8 (excluding edge cases)
   Category Accuracy: 87.5%
   Priority Accuracy: 87.5%

⚡ Execution Performance:
   Average Time: 2.34s per ticket
   Fastest: 1.89s
   Slowest: 3.12s
```

## Time Management

### Suggested Schedule

| TODO | Time | Activity |
|------|------|----------|
| 1 | 20 min | Define agent classes with system prompts |
| 2 | 25 min | Set up Gemini integration and test |
| 3 | 30 min | Build and test three workflow patterns |
| 4 | 25 min | Implement multi-step coordination |
| 5 | 20 min | Create test suite and analyze results |
| **Total** | **120 min** | **2 hours** |

### If You're Running Short on Time

**Priority Focus** (75 minutes):
- TODO 1: Agent classes (15 min)
- TODO 2: Gemini integration (20 min)
- TODO 3: Sequential workflow only (15 min)
- TODO 4: Basic multi-step workflow (15 min)
- TODO 5: Simplified tests (10 min)

**Full Experience** (120 minutes):
- Complete all TODOs as specified
- Test all three workflow patterns
- Build comprehensive test suite

## Connection to Capstone

The skills you're learning here are **foundational** for your capstone project:

- **Agent Design**: Your capstone will use multiple specialized agents
- **LLM Integration**: You'll need Vertex AI Gemini for your research assistant
- **Workflow Coordination**: Capstone requires multi-step research workflows
- **Testing**: Validation is critical for capstone success

**However**: Don't force connections now. Focus on mastering these foundations first. The application to capstone will become natural in Lesson 4.

## Additional Resources

### Documentation
- [ADK Documentation](https://adk.dev/)
- [Vertex AI Gemini](https://cloud.google.com/vertex-ai/docs/generative-ai/model-reference/gemini)
- [Python Asyncio Guide](https://docs.python.org/3/library/asyncio.html)

### Getting Help
- Review solution: `../solution/main.py`
- Check inline TODO comments for detailed instructions
- Review example patterns in comments

### Next Steps After This Lesson
- ✅ Completed Lesson 3: Small multi-step agent with ADK
- 📚 Lesson 4: Advanced coordination patterns and optimization
- 🎯 Capstone: Apply these patterns to your research assistant project

---

## Quick Reference

### Key Imports
```python
from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google import genai
from google.genai.types import GenerateContentConfig
```

### Agent Pattern
```python
class MyAgent(LlmAgent):
    def __init__(self, model):
        super().__init__(
            name="my_agent",
            model=model,
            instruction="Agent behavior...",
            generate_content_config=GenerateContentConfig(temperature=0.5)
        )
```

### Workflow Patterns
```python
# Sequential
sequential = SequentialAgent(name="seq", sub_agents=[a1, a2, a3])

# Parallel (an agent belongs to one workflow only, so use other agents here)
parallel = ParallelAgent(name="par", sub_agents=[b1, b2, b3])

# Hybrid
hybrid = SequentialAgent(name="hybrid", sub_agents=[parallel, a4])
```

### Running Agents
```python
result = await run_agent(agent, input_text)  # the helper in solution/main.py
```

---

**Ready to begin?** Open `main.py` and start with TODO 1! 🚀
