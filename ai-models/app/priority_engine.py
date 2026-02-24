class OrchestratorPriorityEngine:
    """
    Feeds the Master Orchestrator in `backend-core`.
    Prioritizes automated tasks based on ROI.
    """
    
    def calculate_task_priority(self, expected_traffic_gain: int, ranking_probability: float, effort_score: int) -> float:
        """
        Formula: (Expected Traffic Gain x Ranking Probability) / Estimated Effort
        Highest score = Immediate Execution
        """
        if effort_score <= 0:
            effort_score = 1 # Prevent ZeroDivision
            
        roi_score = (expected_traffic_gain * ranking_probability) / effort_score
        return round(roi_score, 2)
        
    def generate_task_payload(self, keyword: str, roi_score: float, action: str) -> dict:
        return {
            "keyword": keyword,
            "action": action,
            "priority": roi_score
        }

priority_engine = OrchestratorPriorityEngine()
