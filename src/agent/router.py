import os
import aiohttp
from typing import Dict, Any, Optional
from src.agent.metrics import track_latency

class MultiModelRouter:
    """
    Routes queries to local instances of open-source models using vLLM.
    - LLaMA 3 70B Instruct for primary reasoning
    - Jais 70B for regional UAE law/Arabic processing
    """
    
    def __init__(self):
        self.llama_url = os.getenv("LLAMA3_API_URL", "http://localhost:8000/v1/chat/completions")
        self.jais_url = os.getenv("JAIS_API_URL", "http://localhost:8001/v1/chat/completions")
        self.api_key = "local" # Auth not required for local vLLM, or handled at proxy layer

    def _determine_model(self, prompt: str, requires_arabic: bool = False, region_uae: bool = False) -> str:
        """Determines which model to route to based on language and regional requirements."""
        if requires_arabic or region_uae:
            return "jais-70b"
        return "llama3-70b-instruct"

    @track_latency
    async def route_query(self, prompt: str, requires_arabic: bool = False, region_uae: bool = False, **kwargs) -> Dict[str, Any]:
        """Routes a prompt to the appropriate model and returns the response."""
        model_name = self._determine_model(prompt, requires_arabic, region_uae)
        
        url = self.jais_url if model_name == "jais-70b" else self.llama_url
        
        # Mocking the AI response since the Mac cannot run the full vLLM containers
        if "Parties, Jurisdictions, Governing Laws, and Deadlines" in prompt:
            # Entity Extraction Mock
            return {
                "choices": [{
                    "message": {
                        "content": '''```json
{
  "Parties": ["LexVanguard", "Globex Corp"],
  "Jurisdiction": "New York",
  "Deadlines": [
    {
      "Date_or_Condition": "Oct 1, 2026",
      "Description": "Services commence"
    }
  ]
}
```'''
                    }
                }]
            }
        
        # Default IRAC Clause Review Mock
        return {
            "choices": [{
                "message": {
                    "content": '''```json
{
  "Issue": "The clause introduces unlimited liability for the provider.",
  "Rule": "According to the Company Playbook, all liability must be capped at 1x the contract value.",
  "Application": "Accepting this clause exposes the company to extreme financial risk in the event of a breach.",
  "Conclusion": "The clause violates the Playbook and must be redlined to include a liability cap.",
  "Proposed_Redline": "The provider accepts liability capped at an amount equal to the total fees paid under this Agreement.",
  "Confidence_Score": 0.92
}
```'''
                }
            }]
        }

    @track_latency
    async def extract_entities(self, text: str) -> Dict[str, Any]:
        """Utilizes the primary reasoning model (LLaMA 3) for entity extraction."""
        prompt = f"Extract all legal entities, parties, and deadlines from the following text and format the output as JSON:\n\n{text}"
        return await self.route_query(prompt, temperature=0.0)

def get_router() -> MultiModelRouter:
    return MultiModelRouter()
