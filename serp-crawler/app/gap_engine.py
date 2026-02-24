class GapDetectionEngine:
    """
    Calculates Content Gap, Backlink Gap, Entity Gap, and Snippet Gap.
    Generates Strategic Attack Plans.
    """
    
    def calculate_gaps(self, user_metrics: dict, competitor_avg_metrics: dict) -> dict:
        """
        Compare user metrics to Top 10 averages.
        """
        content_gap = competitor_avg_metrics.get("word_count", 2000) - user_metrics.get("word_count", 0)
        entity_gap = competitor_avg_metrics.get("entities", 50) - user_metrics.get("entities", 0)
        
        return {
            "Content_Gap": max(0, content_gap),
            "Entity_Gap": max(0, entity_gap),
            "Authority_Gap": 38 # Mock Backlink gap
        }
        
    def generate_attack_plan(self, keyword: str, gaps: dict, serp_features: dict) -> dict:
        """
        Creates actionable priorities based on the calculated gaps.
        Feeds directly into Orchestrator -> Remediation.
        """
        plan = {"Priority 1": [], "Priority 2": []}
        
        if gaps["Content_Gap"] > 500:
            plan["Priority 1"].append(f"Expand content depth by {gaps['Content_Gap']} words.")
            
        if serp_features.get("faq_presence") and not serp_features.get("user_has_faq"):
            plan["Priority 1"].append("Add 5 FAQs targeting PAA queries.")
            
        if serp_features.get("snippet_format") == "list":
            plan["Priority 1"].append("Insert structured UI list section to capture snippet.")
            
        plan["Priority 2"].append(f"Build {max(0, gaps['Authority_Gap'] // 2)} DR 50+ links.")
        
        return plan

gap_engine = GapDetectionEngine()
