from pydantic import BaseModel
from typing import Optional

class NormalizedPageMetrics(BaseModel):
    """
    Unified schema merging GSC and GA4 data for a specific page.
    This serves as input to the SEO, AIO, and AEO Agents.
    """
    page_path: str
    impressions: int = 0
    ctr: float = 0.0
    avg_position: float = 0.0
    engagement_time: float = 0.0
    conversion_rate: float = 0.0
    scroll_depth: int = 0
    index_status: str = "unknown"
    
    # Priority Score Formula from PRD:
    # Opportunity = Impressions Weight + Position Weight + CTR Gap + Conversion + Authority Gap
    @property
    def opportunity_score(self) -> float:
        score = 0
        if 8 <= self.avg_position <= 15:
            score += 30 # Page 2 opportunity
        if self.impressions > 1000 and self.ctr < 2.0:
            score += 40 # High impression, low CTR opportunity
        if self.conversion_rate > 2.0 and self.engagement_time < 30:
            score -= 10 # Good conversion, but poor engagement - needs text content fix
        return score
