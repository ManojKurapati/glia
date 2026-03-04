import os
import aiohttp
from typing import Dict, Any, Optional

class KeycloakAuthenticator:
    """Manages Authentication and RBAC syncing using open-source Keycloak."""
    
    def __init__(self):
        self.keycloak_url = os.getenv("KEYCLOAK_URL", "http://localhost:8080/auth/")
        self.realm = os.getenv("KEYCLOAK_REALM", "glia-legal")
        self.client_id = os.getenv("KEYCLOAK_CLIENT_ID", "agent-service")
        # In a real app this would use public keys or introspection endpoint
        
    async def validate_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Validates JWT token against Keycloak introspection endpoint.
        Returns payload and roles if valid, None otherwise.
        """
        introspection_url = f"{self.keycloak_url}realms/{self.realm}/protocol/openid-connect/token/introspect"
        client_secret = os.getenv("KEYCLOAK_CLIENT_SECRET", "change-me")
        
        data = {
            "token": token,
            "client_id": self.client_id,
            "client_secret": client_secret
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(introspection_url, data=data) as response:
                    result = await response.json()
                    
                    if result.get("active"):
                        # Extract roles for RBAC
                        realm_access = result.get("realm_access", {})
                        roles = realm_access.get("roles", [])
                        return {
                            "user_id": result.get("sub"),
                            "username": result.get("preferred_username"),
                            "roles": roles
                        }
                    else:
                        print("Invalid token")
                        return None
        except Exception as e:
            print(f"Token validation failed: {e}")
            return None

    def has_role(self, user_info: dict, required_role: str) -> bool:
        """Checks if the user has the required RBAC role."""
        if not user_info:
            return False
            
        roles = user_info.get("roles", [])
        return required_role in roles
