class OutreachPersonalizationAgent:
    """
    Generates personalized pitch emails without looking like spam.
    Context-aware mentions, value proposition, and anchor text suggestions.
    """
    
    def generate_pitch(self, target_site: str, author_name: str, topic: str, user_url: str) -> dict:
        """
        Simulates an LLM generating a highly personalized outreach template.
        """
        subject = f"Question about your recent article on {topic}"
        
        body = f"Hi {author_name if author_name else 'team'},\n\n"
        body += f"I was reading your excellent piece on {topic} at {target_site} and really appreciated the insights on [Dynamic Insight].\n\n"
        body += "I actually just published a comprehensive guide that expands on that exact point with new 2026 data. "
        body += f"It might make a great supplementary resource for your readers if you're ever updating the post:\n{user_url}\n\n"
        body += "Keep up the great work!\n\nBest,\n[Your Name]"
        
        return {
            "subject": subject,
            "body": body,
            "suggested_anchor": topic,
            "spam_risk": "Low"
        }

outreach_agent = OutreachPersonalizationAgent()
