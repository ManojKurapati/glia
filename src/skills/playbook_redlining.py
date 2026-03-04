import json
from src.agent.router import get_router
from src.processing.rag import retrieve_context

router = get_router()

class PlaybookRedliner:
    """Automates contract redlining using the Company Playbook and IRAC methodology."""
    
    async def review_clause(self, clause_text: str, document_context: str = "") -> dict:
        """
        Reviews a specific clause against the company playbook.
        Enforces IRAC (Issue, Rule, Application, Conclusion) formatting.
        """
        # Fetch relevant playbook rules via RAG
        playbook_rules = retrieve_context(clause_text, top_k=2)
        
        prompt = f"""
You are a legal review agent for the company. Review the following contract clause.
Company Playbook Rules:
{playbook_rules}

Clause to review (Context: {document_context}):
{clause_text}

Provide your analysis in strict JSON format using the IRAC method. The output must contain the keys: 'Issue', 'Rule', 'Application', 'Conclusion', 'Proposed_Redline', 'Confidence_Score'.
"""
        response = await router.route_query(prompt, temperature=0.1)
        
        try:
            # Depending on vLLM output format, parse the generated text
            content = response['choices'][0]['message']['content']
            # Find JSON block if wrapped in markdown
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
                
            return json.loads(content.strip())
        except Exception as e:
            return {
                "Issue": "JSON Parsing Failed",
                "Rule": "N/A",
                "Application": "N/A",
                "Conclusion": "Failed to parse model output.",
                "Proposed_Redline": clause_text, # Default to original
                "Confidence_Score": 0.0,
                "Error": str(e)
            }
