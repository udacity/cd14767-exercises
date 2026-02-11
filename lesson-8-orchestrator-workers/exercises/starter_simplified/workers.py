"""
Worker Agents - Lesson 8 (Simplified)
Specialized workers for orchestrator-workers pattern
"""

import asyncio
import time
import random
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


class BaseWorker:
    """Base worker class with common functionality."""
    
    def __init__(self, worker_id: str, worker_type: str = "general"):
        self.worker_id = worker_id
        self.worker_type = worker_type
        self.is_busy = False
        self.tasks_completed = 0
        self.total_execution_time = 0.0
        logger.info(f"Worker {worker_id} ({worker_type}) initialized")
    
    async def execute_task(self, task: 'Task') -> Any:
        """Execute a task and return results."""
        self.is_busy = True
        start_time = time.time()
        
        try:
            # Simulate task processing
            processing_time = random.uniform(0.5, 2.0)
            await asyncio.sleep(processing_time)
            
            # Create result based on task type
            result = {
                'task_id': task.task_id,
                'worker_id': self.worker_id,
                'worker_type': self.worker_type,
                'processing_time': processing_time,
                'processed_data': task.task_data,
                'timestamp': time.time()
            }
            
            self.tasks_completed += 1
            self.total_execution_time += processing_time
            
            return result
            
        finally:
            self.is_busy = False


class SpecializedWorker(BaseWorker):
    """Specialized worker with type-specific processing."""
    
    def __init__(self, worker_id: str, worker_type: str):
        super().__init__(worker_id, worker_type)
        self.specialization_bonus = 0.2 if worker_type != 'general' else 0.0
    
    async def execute_task(self, task: 'Task') -> Any:
        """Execute task with specialization optimizations."""
        self.is_busy = True
        start_time = time.time()
        
        try:
            # Specialized processing time (faster for matching types)
            base_time = random.uniform(0.5, 2.0)
            if hasattr(task, 'task_type') and task.task_type in self.worker_type:
                base_time *= (1.0 - self.specialization_bonus)  # Faster for specialized tasks
            
            await asyncio.sleep(base_time)
            
            # Enhanced result for specialized workers
            result = {
                'task_id': task.task_id,
                'worker_id': self.worker_id,
                'worker_type': self.worker_type,
                'processing_time': base_time,
                'processed_data': self._process_specialized(task.task_data),
                'specialization_used': task.task_type if hasattr(task, 'task_type') else 'general',
                'timestamp': time.time()
            }
            
            self.tasks_completed += 1
            self.total_execution_time += base_time
            
            return result
            
        finally:
            self.is_busy = False
    
    def _process_specialized(self, task_data: Any) -> Any:
        """Apply specialized processing to task data."""
        if isinstance(task_data, dict):
            processed = task_data.copy()
            processed['processed_by'] = self.worker_type
            processed['specialization_applied'] = True
            return processed
        else:
            return {
                'original_data': task_data,
                'processed_by': self.worker_type,
                'specialization_applied': True
            }