import pydantic
from typing import List, Dict

class ProspectQualificationAI:
    """
    Scores link prospects based on:
    Domain authority, Relevance score, Traffic estimate, Spam score.
    """
    
    def score_prospect(self, domain: str, metrics: Dict[str, float]) -> float:
        """
        Calculates Opportunity Score:
        (Authority × 0.4) + (Relevance × 0.3) + (Traffic × 0.2) - (Spam × 0.1)
        """
        authority = metrics.get('domain_authority', 0) * 0.4
        relevance = metrics.get('relevance_score', 0) * 0.3
        traffic = metrics.get('traffic_score', 0) * 0.2
        spam = metrics.get('spam_score', 0) * 0.1
        
        opportunity_score = authority + relevance + traffic - spam
        return round(max(0.0, min(100.0, opportunity_score)), 2)

    def filter_prospects(self, prospects: List[dict], threshold: float = 60.0) -> List[dict]:
        """
        Filters raw link prospects (from competitor backlink tools)
        that meet the high-quality white-hat threshold.
        """
        qualified = []
        for p in prospects:
            score = self.score_prospect(p['domain'], p['metrics'])
            if score >= threshold:
                p['opportunity_score'] = score
                qualified.append(p)
        
        # Sort by highest ROI opportunity
        return sorted(qualified, key=lambda x: x['opportunity_score'], reverse=True)

prospect_ai = ProspectQualificationAI()
