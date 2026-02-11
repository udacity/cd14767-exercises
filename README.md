# Course 2: Agentic Workflows with ADK

## Course Overview

This course teaches you to design, implement, and deploy multi-agent systems using ADK and Vertex AI Gemini. You'll master 8 core agentic workflow patterns through hands-on exercises and apply them in a comprehensive capstone project.

## Learning Path

### **Prerequisites**
- Python programming experience
- Basic understanding of LLMs and APIs
- Google Cloud Platform familiarity

### **Modules**

| Module | Focus | Duration | Key Skills |
|--------|-------|----------|------------|
| [Lesson 1](./lesson-1-workflow-analysis/) | Workflow Analysis & ADK Basics | 60 min | Task decomposition, agent coordination |
| [Lesson 2](./lesson-2-workflow-modeling/) | Code-First Workflow Modeling | 45 min | Agent classes, data flow design |
| [Lesson 3](./lesson-3-workflow-implementation/) | ADK Implementation Patterns | 60 min | SequentialAgent, ParallelAgent, Gemini integration |
| [Lesson 4](./lesson-4-prompt-chaining/) | Prompt Chaining Pattern | 45 min | Sequential validation, context passing |
| [Lesson 5](./lesson-5-routing-pattern/) | Routing Pattern | 45 min | Input classification, intelligent routing |
| [Lesson 6](./lesson-6-parallelization/) | Parallelization Pattern | 45 min | Concurrent execution, result aggregation |
| [Lesson 7](./lesson-7-evaluator-optimizer/) | Evaluator-Optimizer Pattern | 60 min | Iterative refinement, quality loops |
| [Lesson 8](./lesson-8-orchestrator-workers/) | Orchestrator-Workers Pattern | 60 min | Dynamic delegation, multi-agent systems |

### **Capstone Project**
[**AI Research Assistant**](./project-research-assistant/) - Build a comprehensive research agent that demonstrates all 8 workflow patterns in an integrated system for automated knowledge synthesis.


## Setup Instructions

### 1. Environment Setup
```bash
# Clone the course repository
git clone [repository-url]
cd course-2-agentic-workflows-adk

# Install dependencies
pip install -r requirements.txt

# Set up GCP authentication
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
```

### 2. Verify Installation
```bash
# Test ADK availability
python -c "from google.adk.agents import LlmAgent; print('ADK ready!')"

# Test Vertex AI access
python -c "from google import genai; print('Vertex AI ready!')"
```
