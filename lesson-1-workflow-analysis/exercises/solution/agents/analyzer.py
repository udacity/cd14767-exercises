"""
Task Analyzer Agent - Lesson 1

This agent is responsible for breaking down complex tasks into manageable components.
It demonstrates the core concept of task decomposition in agentic workflows.

Learning Focus:
- Task decomposition strategies
- Component identification and categorization
- Dependency analysis
- Complexity assessment
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging
import os

# ADK imports (with fallback for students without GCP)
try:
    from google.adk.agents import LlmAgent
    from google import genai
    ADK_AVAILABLE = True
except ImportError:
    ADK_AVAILABLE = False
    
from utils.workflow import TaskRequest, AnalysisResult, TaskComponent


logger = logging.getLogger(__name__)


class TaskAnalyzer:
    """
    Agent responsible for analyzing and decomposing complex tasks.
    
    This agent demonstrates:
    1. Breaking complex requests into smaller components
    2. Identifying dependencies between components
    3. Assessing complexity and resource requirements
    4. Creating structured analysis output
    """
    
    def __init__(self, project_id: str):
        """
        Initialize the Task Analyzer agent.
        
        Args:
            project_id: GCP project ID for Vertex AI access
        """
        self.project_id = project_id
        self.adk_available = ADK_AVAILABLE
        self.client = None
        
        # Initialize ADK agent if available
        if self.adk_available:
            try:
                import vertexai
                vertexai.init(project=project_id, location=os.getenv("LOCATION", "global"))
                
                self.client = genai.Client(
                    vertexai=True,
                    project=project_id,
                    location=os.getenv("LOCATION", "global")
                )
                
                self.llm_agent = LlmAgent(
                    name="task_analyzer",
                    model=os.getenv("MODEL_NAME", "gemini-3.8-flash"),
                    instruction="You are an expert task analysis agent that breaks down complex tasks into manageable components with clear dependencies and resource requirements."
                )
            except Exception as e:
                logger.warning(f"Failed to initialize ADK agent: {e}")
                self.adk_available = False
        
        logger.info(f"TaskAnalyzer initialized (ADK available: {self.adk_available})")
    
    def analyze_task(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Analyze a complex task and break it down into manageable components.
        
        Args:
            task_request: The task to analyze
            
        Returns:
            AnalysisResult: Structured analysis with components and dependencies
        """
        print(f"🔍 Analyzing task: {task_request.description[:50]}...")
        
        # TODO 2: Implement task analysis logic
        # Your analysis should:
        # 1. Identify main components/phases of the task
        # 2. Determine dependencies between components
        # 3. Assess complexity and resource requirements
        # 4. Estimate time requirements for each component
        
        if self.adk_available:
            # TODO 2a: Use ADK LlmAgent for intelligent analysis
            return self._analyze_with_adk(task_request)
        else:
            # TODO 2b: Implement rule-based analysis as fallback
            return self._analyze_with_rules(task_request)
    
    def _analyze_with_adk(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Use ADK LlmAgent to perform intelligent task analysis.
        """
        # Create comprehensive analysis prompt
        analysis_prompt = f"""
        Analyze the following task and break it down into manageable components:
        
        Task: {task_request.description}
        Complexity Level: {task_request.complexity_level}
        Deadline: {task_request.deadline_days} days
        Resource Constraints: {task_request.resource_constraints}
        Stakeholders: {', '.join(task_request.stakeholders) if task_request.stakeholders else 'Not specified'}
        
        Please provide a structured analysis with:
        1. 3-7 main components/phases with specific names and descriptions
        2. Estimated hours for each component (8-40 hours range)
        3. Required skills for each component
        4. Dependencies between components
        5. Overall complexity score (0.0-1.0)
        6. 2-5 potential risks or challenges
        7. Key assumptions being made
        
        Format your response as JSON with this structure:
        {{
            "components": [
                {{
                    "name": "Component Name",
                    "description": "Detailed description",
                    "estimated_hours": 16,
                    "required_skills": ["skill1", "skill2"],
                    "dependencies": ["component_name"]
                }}
            ],
            "complexity_score": 0.7,
            "risk_factors": ["risk1", "risk2"],
            "assumptions": ["assumption1", "assumption2"]
        }}
        """
        
        try:
            # Call ADK agent with prompt
            response = self.llm_agent.generate(analysis_prompt)
            
            # Parse and structure the response
            import json
            analysis_data = json.loads(response.content)
            
            # Convert to TaskComponent objects
            components = []
            for comp_data in analysis_data.get("components", []):
                component = TaskComponent(
                    name=comp_data["name"],
                    description=comp_data["description"],
                    estimated_hours=comp_data["estimated_hours"],
                    dependencies=comp_data.get("dependencies", []),
                    required_skills=comp_data.get("required_skills", [])
                )
                components.append(component)
            
            # Build dependencies dictionary
            dependencies = {}
            for comp in components:
                if comp.dependencies:
                    dependencies[comp.name] = comp.dependencies
            
            return AnalysisResult(
                task_id=f"adk_{hash(task_request.description) % 10000}",
                components=components,
                dependencies=dependencies,
                estimated_total_hours=sum(c.estimated_hours for c in components),
                complexity_score=analysis_data.get("complexity_score", 0.5),
                risk_factors=analysis_data.get("risk_factors", []),
                assumptions=analysis_data.get("assumptions", [])
            )
            
        except Exception as e:
            logger.warning(f"ADK analysis failed: {e}, falling back to rule-based analysis")
            return self._analyze_with_rules(task_request)
    
    def _analyze_with_rules(self, task_request: TaskRequest) -> AnalysisResult:
        """
        Rule-based analysis as fallback when ADK is not available.
        """
        print("📋 Using rule-based analysis (ADK not available)")
        
        # Identify keywords and patterns in task description
        description = task_request.description.lower()
        components = []
        
        # Pattern detection logic for common task types
        patterns = {
            "plan": ("Planning Phase", "Initial planning and requirement gathering", 8, ["project management", "analysis"]),
            "research": ("Research Phase", "Research and information gathering", 12, ["research", "analysis"]),
            "design": ("Design Phase", "Solution design and architecture", 16, ["design", "architecture"]),
            "develop": ("Development Phase", "Implementation and development", 24, ["development", "programming"]),
            "implement": ("Implementation Phase", "System implementation and setup", 20, ["implementation", "configuration"]),
            "test": ("Testing Phase", "Quality assurance and testing", 12, ["testing", "qa"]),
            "deploy": ("Deployment Phase", "Production deployment and go-live", 8, ["deployment", "operations"]),
            "organize": ("Organization Phase", "Event or project organization", 16, ["organization", "coordination"]),
            "venue": ("Venue Management", "Venue selection and booking", 8, ["logistics", "negotiation"]),
            "catering": ("Catering Coordination", "Food and beverage arrangements", 6, ["vendor management", "logistics"]),
            "activity": ("Activity Planning", "Team activities and entertainment", 10, ["event planning", "coordination"]),
            "marketing": ("Marketing Campaign", "Marketing and promotional activities", 20, ["marketing", "communications"]),
            "speaker": ("Speaker Management", "Speaker recruitment and coordination", 12, ["relationship management", "coordination"]),
            "logistics": ("Logistics Coordination", "Event logistics and operations", 14, ["logistics", "operations"])
        }
        
        # Create components based on detected patterns
        for keyword, (name, desc, hours, skills) in patterns.items():
            if keyword in description:
                components.append(TaskComponent(
                    name=name,
                    description=desc,
                    estimated_hours=hours,
                    dependencies=[],
                    required_skills=skills
                ))
        
        # If no patterns matched, create generic components
        if not components:
            components = [
                TaskComponent(
                    name="Analysis Phase",
                    description="Requirements analysis and planning",
                    estimated_hours=8,
                    dependencies=[],
                    required_skills=["analysis", "planning"]
                ),
                TaskComponent(
                    name="Execution Phase", 
                    description="Main task execution and implementation",
                    estimated_hours=16,
                    dependencies=["Analysis Phase"],
                    required_skills=["execution", "coordination"]
                ),
                TaskComponent(
                    name="Review Phase",
                    description="Quality review and completion",
                    estimated_hours=4,
                    dependencies=["Execution Phase"],
                    required_skills=["review", "quality assurance"]
                )
            ]
        
        # Determine dependencies between components (sequential order)
        for i in range(1, len(components)):
            if not components[i].dependencies:
                components[i].dependencies = [components[i-1].name]
        
        # Assess complexity based on task characteristics
        complexity_score = self._assess_complexity(task_request)
        
        return AnalysisResult(
            task_id=f"task_{hash(task_request.description) % 10000}",
            components=components,
            dependencies=self._extract_dependencies(components),
            estimated_total_hours=sum(c.estimated_hours for c in components),
            complexity_score=complexity_score,
            risk_factors=self._identify_risks(task_request),
            assumptions=["Standard business hours operation", "Resources available as needed"]
        )
    
    def _assess_complexity(self, task_request: TaskRequest) -> float:
        """
        Assess task complexity on a scale of 0.0 to 1.0.
        """
        # Start with base complexity based on predefined level
        complexity_map = {
            "low": 0.3,
            "medium": 0.5, 
            "high": 0.7,
            "critical": 0.9
        }
        base_complexity = complexity_map.get(task_request.complexity_level, 0.5)
        
        # Adjust based on task characteristics
        description = task_request.description.lower()
        
        # Complexity increasing factors
        complexity_increases = [
            ("multiple", 0.1), ("complex", 0.15), ("integrate", 0.1), 
            ("coordinate", 0.1), ("cross-functional", 0.15), ("enterprise", 0.1),
            ("stakeholder", 0.05), ("compliance", 0.1), ("regulation", 0.1),
            ("international", 0.15), ("scale", 0.1), ("concurrent", 0.1)
        ]
        
        # Complexity decreasing factors  
        complexity_decreases = [
            ("simple", 0.1), ("basic", 0.1), ("standard", 0.05),
            ("routine", 0.1), ("straightforward", 0.1), ("minimal", 0.05)
        ]
        
        # Apply adjustments
        for keyword, adjustment in complexity_increases:
            if keyword in description:
                base_complexity += adjustment
                
        for keyword, adjustment in complexity_decreases:
            if keyword in description:
                base_complexity -= adjustment
        
        # Factor in constraints
        if task_request.deadline_days < 14:  # Tight deadline
            base_complexity += 0.1
        elif task_request.deadline_days > 90:  # Long timeline
            base_complexity -= 0.05
            
        # Factor in resource constraints
        if task_request.resource_constraints:
            if "budget" in task_request.resource_constraints:
                base_complexity += 0.05
            if "team_size" in task_request.resource_constraints:
                team_size = task_request.resource_constraints.get("team_size", 5)
                if team_size < 3:
                    base_complexity += 0.1
                elif team_size > 10:
                    base_complexity += 0.05
        
        # Factor in stakeholder count
        stakeholder_count = len(task_request.stakeholders) if task_request.stakeholders else 0
        if stakeholder_count > 3:
            base_complexity += 0.05 * (stakeholder_count - 3)
        
        return min(1.0, max(0.0, base_complexity))
    
    def _extract_dependencies(self, components: List[TaskComponent]) -> Dict[str, List[str]]:
        """
        Extract dependencies between task components.
        """
        dependencies = {}
        
        # Define common dependency patterns
        dependency_patterns = {
            "planning": [],  # Planning typically has no dependencies
            "research": [],  # Research typically comes first
            "design": ["Planning Phase", "Research Phase"],
            "development": ["Design Phase", "Planning Phase"],
            "implementation": ["Development Phase", "Design Phase", "Planning Phase"],
            "testing": ["Development Phase", "Implementation Phase"],
            "deployment": ["Testing Phase", "Implementation Phase"],
            "organization": ["Planning Phase"],
            "venue": ["Planning Phase", "Organization Phase"],
            "catering": ["Planning Phase", "Venue Management"],
            "activity": ["Planning Phase", "Venue Management"],
            "marketing": ["Planning Phase"],
            "speaker": ["Planning Phase", "Organization Phase"],
            "logistics": ["Planning Phase", "Organization Phase"],
            "execution": ["Planning Phase", "Analysis Phase"],
            "review": ["Execution Phase", "Implementation Phase", "Development Phase"]
        }
        
        # Extract dependencies for each component
        for component in components:
            component_deps = []
            component_name_lower = component.name.lower()
            
            # Check for pattern matches
            for pattern, deps in dependency_patterns.items():
                if pattern in component_name_lower:
                    # Find actual components that match the dependency names
                    for dep in deps:
                        for other_comp in components:
                            if (dep.lower() in other_comp.name.lower() or 
                                other_comp.name == dep):
                                if other_comp.name != component.name:
                                    component_deps.append(other_comp.name)
                    break
            
            # If no pattern matched, use component's existing dependencies
            if not component_deps and component.dependencies:
                component_deps = component.dependencies
            
            # Store dependencies if any exist
            if component_deps:
                dependencies[component.name] = list(set(component_deps))  # Remove duplicates
        
        return dependencies
    
    def _identify_risks(self, task_request: TaskRequest) -> List[str]:
        """
        Identify potential risks and challenges.
        """
        risks = []
        description = task_request.description.lower()
        
        # Timeline-related risks
        if task_request.deadline_days < 14:
            risks.append("Tight deadline may lead to quality compromises")
        elif task_request.deadline_days < 7:
            risks.append("Extremely tight deadline - high risk of failure")
        
        # Complexity-related risks
        complexity_score = self._assess_complexity(task_request)
        if complexity_score > 0.7:
            risks.append("High complexity may require additional expertise")
        if complexity_score > 0.8:
            risks.append("Very high complexity - consider breaking into smaller phases")
        
        # Resource constraint risks
        if task_request.resource_constraints:
            if "budget" in task_request.resource_constraints:
                budget = task_request.resource_constraints.get("budget", 0)
                if budget < 10000:
                    risks.append("Limited budget may restrict vendor options")
            
            if "team_size" in task_request.resource_constraints:
                team_size = task_request.resource_constraints.get("team_size", 5)
                if team_size < 3:
                    risks.append("Small team size may create bottlenecks")
                elif team_size > 15:
                    risks.append("Large team may create coordination challenges")
        
        # Stakeholder-related risks
        stakeholder_count = len(task_request.stakeholders) if task_request.stakeholders else 0
        if stakeholder_count > 5:
            risks.append("Multiple stakeholders may create conflicting requirements")
        elif stakeholder_count == 0:
            risks.append("No identified stakeholders may lead to unclear requirements")
        
        # Task-specific risks based on keywords
        risk_keywords = {
            "external": "External dependencies may cause delays",
            "vendor": "Vendor reliability and coordination risks",
            "compliance": "Regulatory compliance requirements may be complex",
            "integration": "System integration challenges may arise",
            "international": "Cross-timezone coordination challenges",
            "new": "Unfamiliar processes may have unknown complexities",
            "first": "First-time execution may have unexpected challenges",
            "concurrent": "Parallel activities may create resource conflicts",
            "multiple": "Multiple components increase coordination complexity"
        }
        
        for keyword, risk in risk_keywords.items():
            if keyword in description:
                risks.append(risk)
        
        # Generic risks if none identified
        if not risks:
            risks.extend([
                "Resource availability may change during execution",
                "Requirements may evolve during project lifecycle"
            ])
        
        return risks
    
    def _create_placeholder_analysis(self, task_request: TaskRequest) -> AnalysisResult:
        """Create a placeholder analysis for demonstration purposes."""
        return AnalysisResult(
            task_id=f"placeholder_{hash(task_request.description) % 10000}",
            components=[
                TaskComponent(
                    name="Planning Phase",
                    description="Initial planning and analysis",
                    estimated_hours=8,
                    dependencies=[],
                    required_skills=["planning", "analysis"]
                )
            ],
            dependencies={},
            estimated_total_hours=24,
            complexity_score=0.7,
            risk_factors=["Timeline constraints", "Resource availability"]
        )