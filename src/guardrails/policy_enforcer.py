class PolicyEnforcer:
    """
    Enforces the 'Always Review' policy for any terminal/write actions.
    This acts as the final gate before writing to enterprise databases.
    """
    
    @staticmethod
    def can_execute_action(action_type: str, user_role: str, action_data: dict) -> bool:
        """
        Validates if an action is allowed. Terminal actions require explicit human-in-the-loop approvals.
        """
        if action_type in ["WRITE_ERP", "CALENDAR_DEADLINE", "SIGN_DOCUMENT"]:
            # If the system is attempting the action autonomously, block it
            if user_role == "autonomous_agent":
                print(f"Policy Enforcer Blocked: Agent attempted terminal action {action_type}.")
                # Here we would spawn an approval workflow to a human reviewer
                # and return False until the workflow resolves.
                return False
                
            # If a human reviewer initiates it or approves it
            if user_role in ["human_reviewer", "admin", "legal_counsel"]:
                return True
                
        # Non-terminal actions (read, draft, analyze) are allowed for the agent
        return True
