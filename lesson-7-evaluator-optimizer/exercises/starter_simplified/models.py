"""
Data Models - Lesson 7 (Simplified)
Core data structures for evaluation and optimization systems

Learning Focus:
- Evaluation result modeling
- Optimization tracking structures
- Performance metrics representation
- A/B testing data models
"""

import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum


class OptimizationStatus(Enum):
    """Status enumeration for optimization operations."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class EvaluationDimension(Enum):
    """Dimensions for system evaluation."""
    QUALITY = "quality"
    PERFORMANCE = "performance"
    EFFICIENCY = "efficiency"
    RELIABILITY = "reliability"


@dataclass
class EvaluationResult:
    """
    Result of system evaluation with comprehensive metrics.
    
    This model demonstrates:
    1. Multi-dimensional evaluation tracking
    2. Quality and performance metric aggregation
    3. Temporal evaluation data
    """
    evaluation_id: str
    overall_score: float
    quality_metrics: Dict[str, float]
    performance_metrics: Dict[str, float]
    parameters_used: Dict[str, Any]
    evaluation_time: float
    created_at: float = field(default_factory=time.time)
    evaluation_duration: float = 0.0
    
    def __post_init__(self):
        """
        Validate evaluation result after initialization.
        
        TODO 1: Implement evaluation result validation
        """
        # TODO 1a: Validate score range
        if not 0.0 <= self.overall_score <= 1.0:
            raise ValueError("overall_score must be between 0.0 and 1.0")
        
        # TODO 1b: Validate metric values
        for metric, value in self.quality_metrics.items():
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Quality metric {metric} must be between 0.0 and 1.0")
        
        for metric, value in self.performance_metrics.items():
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"Performance metric {metric} must be between 0.0 and 1.0")
        
        # TODO 1c: Validate evaluation time
        if self.evaluation_time < 0:
            raise ValueError("evaluation_time must be non-negative")
    
    def get_quality_score(self) -> float:
        """
        Calculate average quality score.
        
        TODO 2: Implement quality score calculation
        """
        # TODO 2a: Handle empty metrics
        if not self.quality_metrics:
            return 0.0
        
        # TODO 2b: Calculate weighted average (equal weights for simplicity)
        return sum(self.quality_metrics.values()) / len(self.quality_metrics)
    
    def get_performance_score(self) -> float:
        """
        Calculate average performance score.
        
        TODO 3: Implement performance score calculation
        """
        # TODO 3a: Handle empty metrics
        if not self.performance_metrics:
            return 0.0
        
        # TODO 3b: Calculate weighted average
        return sum(self.performance_metrics.values()) / len(self.performance_metrics)
    
    def get_weakest_metrics(self, threshold: float = 0.7) -> List[str]:
        """
        Identify metrics below performance threshold.
        
        TODO 4: Implement weak metric identification
        """
        weak_metrics = []
        
        # TODO 4a: Check quality metrics
        for metric, value in self.quality_metrics.items():
            if value < threshold:
                weak_metrics.append(f"quality_{metric}")
        
        # TODO 4b: Check performance metrics
        for metric, value in self.performance_metrics.items():
            if value < threshold:
                weak_metrics.append(f"performance_{metric}")
        
        return weak_metrics
    
    def get_evaluation_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive evaluation summary.
        
        TODO 5: Implement evaluation summary
        """
        # TODO 5a: Create summary dictionary
        return {
            'evaluation_id': self.evaluation_id,
            'overall_score': round(self.overall_score, 3),
            'quality_score': round(self.get_quality_score(), 3),
            'performance_score': round(self.get_performance_score(), 3),
            'evaluation_time': round(self.evaluation_time, 3),
            'weak_metrics': self.get_weakest_metrics(),
            'total_metrics': len(self.quality_metrics) + len(self.performance_metrics),
            'parameters_count': len(self.parameters_used)
        }


@dataclass
class OptimizationResult:
    """
    Result of parameter optimization operation.
    
    This model demonstrates:
    1. Optimization tracking and history
    2. Parameter change documentation
    3. Improvement measurement
    """
    optimization_id: str
    success: bool
    old_parameters: Dict[str, Any]
    new_parameters: Dict[str, Any]
    score_improvement: float
    optimization_method: str
    created_at: float = field(default_factory=time.time)
    optimization_duration: float = 0.0
    confidence: float = 0.0
    
    def __post_init__(self):
        """
        Validate optimization result after initialization.
        
        TODO 6: Implement optimization result validation
        """
        # TODO 6a: Validate improvement range
        if not -1.0 <= self.score_improvement <= 1.0:
            raise ValueError("score_improvement must be between -1.0 and 1.0")
        
        # TODO 6b: Validate confidence range
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0")
        
        # TODO 6c: Validate optimization duration
        if self.optimization_duration < 0:
            raise ValueError("optimization_duration must be non-negative")
    
    def get_parameter_changes(self) -> Dict[str, Dict[str, Any]]:
        """
        Get detailed parameter changes.
        
        TODO 7: Implement parameter change analysis
        """
        changes = {}
        
        # TODO 7a: Find all parameters that changed
        all_params = set(self.old_parameters.keys()) | set(self.new_parameters.keys())
        
        for param in all_params:
            old_value = self.old_parameters.get(param)
            new_value = self.new_parameters.get(param)
            
            # TODO 7b: Calculate change details
            if old_value != new_value:
                change_info = {
                    'old_value': old_value,
                    'new_value': new_value,
                    'changed': True
                }
                
                # Calculate percentage change for numeric values
                if isinstance(old_value, (int, float)) and isinstance(new_value, (int, float)) and old_value != 0:
                    change_info['percent_change'] = ((new_value - old_value) / old_value) * 100
                else:
                    change_info['percent_change'] = None
                
                changes[param] = change_info
        
        return changes
    
    def is_significant_improvement(self, threshold: float = 0.02) -> bool:
        """
        Check if optimization resulted in significant improvement.
        
        TODO 8: Implement significance check
        """
        # TODO 8a: Check improvement threshold
        return self.success and self.score_improvement >= threshold
    
    def get_optimization_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive optimization summary.
        
        TODO 9: Implement optimization summary
        """
        # TODO 9a: Create summary
        parameter_changes = self.get_parameter_changes()
        
        return {
            'optimization_id': self.optimization_id,
            'success': self.success,
            'score_improvement': round(self.score_improvement, 3),
            'optimization_method': self.optimization_method,
            'significant_improvement': self.is_significant_improvement(),
            'parameters_changed': len(parameter_changes),
            'parameter_changes': parameter_changes,
            'confidence': round(self.confidence, 3),
            'optimization_duration': round(self.optimization_duration, 3)
        }


@dataclass
class PerformanceMetrics:
    """
    Comprehensive performance metrics for system monitoring.
    
    TODO 10: Implement performance metrics tracking
    """
    metric_id: str
    timestamp: float = field(default_factory=time.time)
    throughput: float = 0.0  # items per second
    latency: float = 0.0  # seconds per item
    error_rate: float = 0.0  # percentage
    resource_utilization: float = 0.0  # percentage
    quality_score: float = 0.0  # 0-1 scale
    
    def __post_init__(self):
        """
        Validate performance metrics after initialization.
        
        TODO 10a: Implement metrics validation
        """
        # TODO 10b: Validate metric ranges
        if self.throughput < 0:
            raise ValueError("throughput must be non-negative")
        
        if self.latency < 0:
            raise ValueError("latency must be non-negative")
        
        if not 0.0 <= self.error_rate <= 100.0:
            raise ValueError("error_rate must be between 0.0 and 100.0")
        
        if not 0.0 <= self.resource_utilization <= 100.0:
            raise ValueError("resource_utilization must be between 0.0 and 100.0")
        
        if not 0.0 <= self.quality_score <= 1.0:
            raise ValueError("quality_score must be between 0.0 and 1.0")
    
    def get_efficiency_score(self) -> float:
        """
        Calculate overall efficiency score.
        
        TODO 11: Implement efficiency calculation
        """
        # TODO 11a: Normalize metrics to 0-1 scale
        # Higher throughput is better (normalize to max expected)
        throughput_score = min(1.0, self.throughput / 20.0)  # Assume max 20 items/sec
        
        # Lower latency is better (normalize and invert)
        latency_score = max(0.0, 1.0 - (self.latency / 5.0))  # Assume max acceptable 5 sec
        
        # Lower error rate is better (invert percentage)
        error_score = max(0.0, 1.0 - (self.error_rate / 100.0))
        
        # Moderate resource utilization is best (80% is optimal)
        optimal_utilization = 80.0
        resource_score = 1.0 - abs(self.resource_utilization - optimal_utilization) / 100.0
        
        # TODO 11b: Weight and combine scores
        efficiency = (
            throughput_score * 0.3 +
            latency_score * 0.25 +
            error_score * 0.25 +
            resource_score * 0.2
        )
        
        return min(1.0, max(0.0, efficiency))
    
    def get_metrics_summary(self) -> Dict[str, Any]:
        """
        Get summary of performance metrics.
        
        TODO 12: Implement metrics summary
        """
        # TODO 12a: Create comprehensive summary
        return {
            'metric_id': self.metric_id,
            'timestamp': self.timestamp,
            'throughput': round(self.throughput, 2),
            'latency': round(self.latency, 3),
            'error_rate': round(self.error_rate, 1),
            'resource_utilization': round(self.resource_utilization, 1),
            'quality_score': round(self.quality_score, 3),
            'efficiency_score': round(self.get_efficiency_score(), 3)
        }


@dataclass
class ABTestResult:
    """
    Result of A/B testing comparison.
    
    TODO 13: Implement A/B test result model
    """
    test_id: str
    strategy_a_name: str
    strategy_b_name: str
    strategy_a_score: float
    strategy_b_score: float
    winner: str  # 'A', 'B', or 'tie'
    confidence_level: float  # 0-100 percentage
    statistical_significance: str  # 'low', 'medium', 'high'
    test_duration: float  # seconds
    sample_size: int
    created_at: float = field(default_factory=time.time)
    
    def __post_init__(self):
        """
        Validate A/B test result after initialization.
        
        TODO 13a: Implement A/B test validation
        """
        # TODO 13b: Validate scores
        if not 0.0 <= self.strategy_a_score <= 1.0:
            raise ValueError("strategy_a_score must be between 0.0 and 1.0")
        
        if not 0.0 <= self.strategy_b_score <= 1.0:
            raise ValueError("strategy_b_score must be between 0.0 and 1.0")
        
        # TODO 13c: Validate winner
        if self.winner not in ['A', 'B', 'tie']:
            raise ValueError("winner must be 'A', 'B', or 'tie'")
        
        # TODO 13d: Validate confidence level
        if not 0.0 <= self.confidence_level <= 100.0:
            raise ValueError("confidence_level must be between 0.0 and 100.0")
        
        # TODO 13e: Validate significance level
        if self.statistical_significance not in ['low', 'medium', 'high']:
            raise ValueError("statistical_significance must be 'low', 'medium', or 'high'")
    
    def get_score_difference(self) -> float:
        """
        Get absolute difference between strategy scores.
        
        TODO 14: Implement score difference calculation
        """
        # TODO 14a: Calculate absolute difference
        return abs(self.strategy_a_score - self.strategy_b_score)
    
    def get_winning_margin(self) -> float:
        """
        Get winning margin as percentage.
        
        TODO 15: Implement winning margin calculation
        """
        # TODO 15a: Calculate margin based on winner
        if self.winner == 'tie':
            return 0.0
        elif self.winner == 'A':
            if self.strategy_b_score == 0:
                return 100.0
            return ((self.strategy_a_score - self.strategy_b_score) / self.strategy_b_score) * 100
        else:  # winner == 'B'
            if self.strategy_a_score == 0:
                return 100.0
            return ((self.strategy_b_score - self.strategy_a_score) / self.strategy_a_score) * 100
    
    def is_conclusive(self, min_confidence: float = 75.0, min_difference: float = 0.05) -> bool:
        """
        Check if A/B test result is conclusive.
        
        TODO 16: Implement conclusiveness check
        """
        # TODO 16a: Check confidence and difference thresholds
        return (self.confidence_level >= min_confidence and 
                self.get_score_difference() >= min_difference)
    
    def get_test_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive A/B test summary.
        
        TODO 17: Implement test summary
        """
        # TODO 17a: Create detailed summary
        return {
            'test_id': self.test_id,
            'strategy_a': {
                'name': self.strategy_a_name,
                'score': round(self.strategy_a_score, 3)
            },
            'strategy_b': {
                'name': self.strategy_b_name,
                'score': round(self.strategy_b_score, 3)
            },
            'winner': self.winner,
            'score_difference': round(self.get_score_difference(), 3),
            'winning_margin_percent': round(self.get_winning_margin(), 1),
            'confidence_level': round(self.confidence_level, 1),
            'statistical_significance': self.statistical_significance,
            'conclusive': self.is_conclusive(),
            'test_duration': round(self.test_duration, 1),
            'sample_size': self.sample_size
        }


class OptimizationTracker:
    """
    Tracker for optimization history and trends.
    
    TODO 18: Implement optimization tracking system
    """
    
    def __init__(self):
        """Initialize optimization tracker."""
        self.optimization_history = []
        self.evaluation_history = []
        self.ab_test_history = []
        self.start_time = time.time()
    
    def record_evaluation(self, evaluation_result: EvaluationResult):
        """
        Record evaluation result in history.
        
        TODO 18a: Implement evaluation recording
        """
        # TODO 18b: Add to history
        self.evaluation_history.append(evaluation_result)
        
        # TODO 18c: Limit history size
        if len(self.evaluation_history) > 100:
            self.evaluation_history = self.evaluation_history[-100:]
    
    def record_optimization(self, optimization_result: OptimizationResult):
        """
        Record optimization result in history.
        
        TODO 18d: Implement optimization recording
        """
        # TODO 18e: Add to history
        self.optimization_history.append(optimization_result)
        
        # TODO 18f: Limit history size
        if len(self.optimization_history) > 50:
            self.optimization_history = self.optimization_history[-50:]
    
    def record_ab_test(self, ab_test_result: ABTestResult):
        """
        Record A/B test result in history.
        
        TODO 18g: Implement A/B test recording
        """
        # TODO 18h: Add to history
        self.ab_test_history.append(ab_test_result)
        
        # TODO 18i: Limit history size
        if len(self.ab_test_history) > 20:
            self.ab_test_history = self.ab_test_history[-20:]
    
    def get_optimization_trends(self) -> Dict[str, Any]:
        """
        Analyze optimization trends over time.
        
        TODO 19: Implement trend analysis
        """
        if len(self.evaluation_history) < 2:
            return {'trend': 'insufficient_data'}
        
        # TODO 19a: Calculate score trends
        recent_scores = [eval_result.overall_score for eval_result in self.evaluation_history[-10:]]
        older_scores = [eval_result.overall_score for eval_result in self.evaluation_history[-20:-10]] or [recent_scores[0]]
        
        recent_avg = sum(recent_scores) / len(recent_scores)
        older_avg = sum(older_scores) / len(older_scores)
        
        trend_direction = 'improving' if recent_avg > older_avg else 'declining' if recent_avg < older_avg else 'stable'
        trend_magnitude = abs(recent_avg - older_avg)
        
        # TODO 19b: Calculate optimization success rate
        successful_optimizations = sum(1 for opt in self.optimization_history if opt.success)
        total_optimizations = len(self.optimization_history)
        success_rate = (successful_optimizations / max(1, total_optimizations)) * 100
        
        return {
            'trend_direction': trend_direction,
            'trend_magnitude': round(trend_magnitude, 3),
            'recent_avg_score': round(recent_avg, 3),
            'optimization_success_rate': round(success_rate, 1),
            'total_evaluations': len(self.evaluation_history),
            'total_optimizations': total_optimizations,
            'total_ab_tests': len(self.ab_test_history)
        }