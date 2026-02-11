"""
Data Models - Lesson 8 (Simplified)
Core data structures for orchestrator-workers pattern
"""

import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class TaskStatus(Enum):
    """Task status enumeration."""
    PENDING = "pending"
    ASSIGNED = "assigned"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class WorkerStatus(Enum):
    """Worker status enumeration."""
    IDLE = "idle"
    BUSY = "busy"
    OFFLINE = "offline"


@dataclass
class Task:
    """Task for orchestrated execution."""
    task_id: str
    task_type: str
    task_data: Any
    base_priority: float = 1.0
    dependencies: List[str] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    priority_score: float = 0.0
    
    def __post_init__(self):
        if not self.task_id:
            raise ValueError("task_id is required")
        if not self.task_type:
            raise ValueError("task_type is required")


@dataclass
class OrchestrationResult:
    """Result of orchestrated task execution."""
    task_id: str
    success: bool
    result_data: Optional[Any] = None
    error_message: Optional[str] = None
    execution_time: float = 0.0
    worker_id: str = ""
    created_at: float = field(default_factory=time.time)
    validated: bool = False
    
    def __post_init__(self):
        if not self.task_id:
            raise ValueError("task_id is required")