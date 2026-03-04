import aiohttp

class ERPConnector:
    """Base API connector to integrate with generic enterprise systems via HTTP/REST."""
    
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url
        self.token = token
        
    async def _post(self, endpoint: str, payload: dict) -> dict:
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.base_url}/{endpoint}", json=payload, headers=headers) as response:
                response.raise_for_status()
                return await response.json()
        
    async def create_case(self, case_details: dict) -> dict:
        """Creates a legal case entry in the connected IT system."""
        return await self._post("cases", case_details)
        
    async def attach_document(self, case_id: str, document_id: str, document_metadata: dict) -> dict:
        """Attaches processed document metadata to a case."""
        return await self._post(f"cases/{case_id}/documents/{document_id}", document_metadata)
