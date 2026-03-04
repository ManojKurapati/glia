import json
import re
from src.agent.router import get_router

router = get_router()

class EntityExtractor:
    """Extracts legal entities, parties, jurisdictions, and deadlines."""
    
    async def extract_from_document(self, text: str) -> dict:
        """
        Takes raw document text and extracts key entities and dates.
        """
        prompt = f"""
Identify all Parties, Jurisdictions, Governing Laws, and Deadlines (Dates/Durations) from the text.
Return the result strictly as a JSON object with these exact keys:
'Parties' (list of strings)
'Jurisdiction' (string)
'Deadlines' (list of objects with 'Date_or_Condition' and 'Description')

Text:
{text}
"""
        response = await router.route_query(prompt, temperature=0.0)
        
        try:
            content = response['choices'][0]['message']['content']
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
                
            return json.loads(content.strip())
        except Exception as e:
            return {
                "Parties": [],
                "Jurisdiction": "Unknown",
                "Deadlines": [],
                "Error": str(e),
                "Raw": content
            }
            
    def calendar_deadlines(self, extraction_result: dict) -> list:
        """
        Formats deadlines for calendaring systems (e.g., standard iCal format or internal API payload).
        """
        events = []
        for deadline in extraction_result.get("Deadlines", []):
            events.append({
                "summary": f"Deadline: {deadline.get('Description', 'Pending Action')}",
                "trigger_date": deadline.get('Date_or_Condition', 'Unknown')
            })
        return events
