class MasterScoringEngine:
    """
    Computes the composite TOTAL_SCORE for a website or page.
    Weights: 30% Tech, 25% Content, 15% Authority, 15% AIO/GEO, 10% AEO, 5% Engagement
    """
    
    def calculate_composite_score(self, metrics: dict) -> float:
        """
        Receives raw module scores (0-100) and computes the weighted Total Ranking Readiness Score
        """
        tech_seo_score = metrics.get('tech_seo', 0) * 0.30
        content_score = metrics.get('content', 0) * 0.25
        authority_score = metrics.get('authority', 0) * 0.15
        aio_geo_score = metrics.get('aio_geo', 0) * 0.15
        aeo_score = metrics.get('aeo', 0) * 0.10
        engagement_score = metrics.get('engagement', 0) * 0.05
        
        total_score = sum([
            tech_seo_score, 
            content_score, 
            authority_score, 
            aio_geo_score, 
            aeo_score, 
            engagement_score
        ])
        
        return round(total_score, 2)

scoring_engine = MasterScoringEngine()
