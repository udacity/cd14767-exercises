"""
Workflow Utility Classes - Lesson 1

Data structures and utilities for agentic workflow analysis.
These classes provide the foundation for representing tasks, analysis results,
and workflow coordination in a structured way.

Learning Focus:
- Data modeling for agentic workflows
- Task representation and decomposition
- Result structures for agent communication
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Union
from datetime import datetime, timedelta
from enum import Enum


class ComplexityLevel(Enum):
    """Task complexity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ComponentStatus(Enum):
    """Status of workflow components."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    FAILED = "failed"


@dataclass
class TaskRequest:
    """
    Represents a complex task request for analysis.
    
    This is the input to the workflow analysis process.
    """
    description: str
    complexity_level: str = "medium"
    deadline_days: int = 30
    resource_constraints: Dict[str, Any] = field(default_factory=dict)
    priority: str = "normal"
    stakeholders: List[str] = field(default_factory=list)
    additional_context: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """Validate and normalize task request data."""
        if not self.description or self.description.strip() == "":
            raise ValueError("Task description cannot be empty")
        
        if self.deadline_days <= 0:
            raise ValueError("Deadline must be positive")


@dataclass
class TaskComponent:
    """
    Represents a single component of a decomposed task.
    
    Components are the building blocks of workflow analysis.
    """
    name: str
    description: str
    estimated_hours: float
    dependencies: List[str] = field(default_factory=list)
    required_skills: List[str] = field(default_factory=list)
    status: ComponentStatus = ComponentStatus.PENDING
    assigned_agent: Optional[str] = None
    priority: int = 1  # 1 = highest, 5 = lowest
    deliverables: List[str] = field(default_factory=list)
    acceptance_criteria: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate component data."""
        if self.estimated_hours < 0:
            raise ValueError("Estimated hours must be non-negative")
        
        if self.priority < 1 or self.priority > 5:
            raise ValueError("Priority must be between 1 and 5")


@dataclass
class AnalysisResult:
    """
    Result of task analysis containing decomposed components and metadata.
    
    This is the output of the TaskAnalyzer agent.
    """
    task_id: str
    components: List[TaskComponent]
    dependencies: Dict[str, List[str]]
    estimated_total_hours: float
    complexity_score: float  # 0.0 to 1.0
    risk_factors: List[str]
    assumptions: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    
    def get_critical_path(self) -> List[str]:
        """
        Calculate the critical path through the components.
        
        TODO: Implement critical path calculation
        """
        # This is a simplified version - students can expand
        return [comp.name for comp in sorted(self.components, key=lambda x: x.priority)]
    
    def get_total_duration_days(self, hours_per_day: float = 8.0) -> float:
        """Calculate total project duration in days."""
        return self.estimated_total_hours / hours_per_day


@dataclass 
class WorkflowPlan:
    """
    Coordinated workflow plan with sequencing and resource allocation.
    
    This is the output of the WorkflowCoordinator agent.
    """
    plan_id: str
    task_request: TaskRequest
    analysis_result: AnalysisResult
    execution_sequence: List[str]  # Component names in execution order
    resource_allocation: Dict[str, Dict[str, Any]]
    milestone_schedule: Dict[str, datetime]
    contingency_plans: Dict[str, str] = field(default_factory=dict)
    quality_gates: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    
    def get_next_milestone(self) -> Optional[tuple[str, datetime]]:
        """Get the next upcoming milestone."""
        now = datetime.now()
        future_milestones = [(name, date) for name, date in self.milestone_schedule.items() if date > now]
        if future_milestones:
            return min(future_milestones, key=lambda x: x[1])
        return None


@dataclass
class ValidationResult:
    """
    Result of workflow validation.
    
    This is the output of the OutputValidator agent.
    """
    is_valid: bool
    confidence_score: float  # 0.0 to 1.0
    validation_errors: List[str] = field(default_factory=list)
    validation_warnings: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)
    completeness_score: float = 0.0  # 0.0 to 1.0
    feasibility_score: float = 0.0   # 0.0 to 1.0
    validated_at: datetime = field(default_factory=datetime.now)
    
    def get_overall_score(self) -> float:
        """Calculate overall validation score."""
        return (self.confidence_score + self.completeness_score + self.feasibility_score) / 3.0


@dataclass
class WorkflowResult:
    """
    Complete workflow execution result.
    
    This represents the final output of the entire workflow process.
    """
    workflow_id: str
    task_request: TaskRequest
    analysis_result: AnalysisResult
    workflow_plan: WorkflowPlan
    validation_result: ValidationResult
    execution_metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    
    def is_successful(self) -> bool:
        """Check if the workflow completed successfully."""
        return (
            self.validation_result.is_valid and 
            self.validation_result.confidence_score > 0.7 and
            len(self.validation_result.validation_errors) == 0
        )
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of the workflow result."""
        return {
            "workflow_id": self.workflow_id,
            "task_description": self.task_request.description[:100] + "...",
            "components_count": len(self.analysis_result.components),
            "estimated_hours": self.analysis_result.estimated_total_hours,
            "complexity_score": self.analysis_result.complexity_score,
            "validation_score": self.validation_result.get_overall_score(),
            "is_successful": self.is_successful(),
            "created_at": self.created_at.isoformat()
        }


class WorkflowMetrics:
    """
    Utility class for calculating workflow metrics and performance indicators.
    
    TODO: Students can expand this with additional metrics
    """
    
    @staticmethod
    def calculate_efficiency_score(workflow_result: WorkflowResult) -> float:
        """
        Calculate workflow efficiency score.
        
        TODO: Implement efficiency calculation
        """
        # Factors to consider:
        # - Time estimation accuracy
        # - Resource utilization
        # - Dependency optimization
        # - Risk mitigation effectiveness
        
        return 0.5  # Placeholder
    
    @staticmethod
    def analyze_bottlenecks(workflow_plan: WorkflowPlan) -> List[str]:
        """
        Identify potential bottlenecks in the workflow.
        
        TODO: Implement bottleneck analysis
        """
        bottlenecks = []
        
        # Look for components with many dependencies
        # Look for components with long duration
        # Look for resource conflicts
        
        return bottlenecks
    
    @staticmethod
    def estimate_project_risk(analysis_result: AnalysisResult) -> float:
        """
        Estimate overall project risk score.
        
        TODO: Implement risk estimation
        """
        # Consider:
        # - Complexity score
        # - Number of dependencies
        # - Number of risk factors
        # - Resource requirements
        
        risk_score = analysis_result.complexity_score * 0.4
        risk_score += len(analysis_result.risk_factors) * 0.1
        
        return min(1.0, risk_score)


# Utility functions for workflow processing

def create_sample_task() -> TaskRequest:
    """Create a sample task for testing and demonstration."""
    return TaskRequest(
        description="Plan a company retreat for 50 employees including venue, catering, and team activities",
        complexity_level="medium",
        deadline_days=45,
        resource_constraints={"budget": 25000, "team_size": 3},
        stakeholders=["HR Manager", "Event Coordinator", "Finance"]
    )


def validate_workflow_data(data: Any) -> List[str]:
    """
    Validate workflow data structures.
    
    TODO: Implement comprehensive validation
    """
    errors = []
    
    # Add validation logic for different data types
    # Check required fields
    # Validate data types and constraints
    # Check business rules
    
    return errors