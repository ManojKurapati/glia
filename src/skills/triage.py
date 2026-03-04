import aiohttp
import os

class IntakeTriage:
    """Handles initial document intake and routing to HRIS/ERP systems via open-source webhooks."""
    
    def __init__(self):
        # We assume integrating with an open-source ERP/HRIS API or a mock URL
        self.webhook_url = os.getenv("ERP_WEBHOOK_URL", "http://localhost:8080/api/intake")
        self.auth_token = os.getenv("ERP_AUTH_TOKEN", "local_dev_token")
        
    async def route_document(self, document_metadata: dict, extracted_entities: dict) -> bool:
        """
        Routes the processed document metadata and key entities to the target system.
        Terminal action requiring guardrail policy checks before calling.
        """
        payload = {
            "document_id": document_metadata.get("id"),
            "document_type": document_metadata.get("type", "contract"),
            "parties": extracted_entities.get("Parties", []),
            "jurisdiction": extracted_entities.get("Jurisdiction", "Unknown"),
            "status": "pending_review"
        }
        
        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json"
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(self.webhook_url, json=payload, headers=headers) as response:
                    return response.status in (200, 201, 202)
        except Exception as e:
            print(f"Failed to route document: {e}")
            return False
