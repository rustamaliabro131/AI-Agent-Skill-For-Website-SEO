import json
import os

class UniversalSEOSkillRunner:
    """
    An execution class that bundles systemic prompts, validation schemas, 
    and context documents into a portable payload compatible with any LLM API.
    """
    def __init__(self, asset_dir: str = "."):
        self.asset_dir = asset_dir

    def verify_and_load_assets(self):
        print("[System] Loading universal SEO skill assets into environment...")
        
        # Paths to asset components
        instructions_path = os.path.join(self.asset_dir, "skill.md")
        context_path = os.path.join(self.asset_dir, "domain_context.txt")
        schema_path = os.path.join(self.asset_dir, "schema.json")
        
        # File reading operations
        with open(instructions_path, "r", encoding="utf-8") as f:
            system_instructions = f.read()
            
        with open(context_path, "r", encoding="utf-8") as f:
            knowledge_context = f.read()
            
        with open(schema_path, "r", encoding="utf-8") as f:
            validation_schema = json.load(f)
            
        return system_instructions, knowledge_context, validation_schema

    def compile_agent_payload(self, business_name: str, niche: str, location: str) -> dict:
        """
        Compiles assets with runtime variable parameters to create a unified
        payload ready to be pushed to Google Antigravity, OpenAI, or Anthropic endpoints.
        """
        system_instructions, knowledge_context, _ = self.verify_and_load_assets()
        
        print(f"[System] Compiling runtime payload for target entity: {business_name}")
        
        compiled_payload = {
            "system_prompt_layer": system_instructions,
            "rag_context_layer": knowledge_context,
            "runtime_variables": {
                "input_name": business_name,
                "input_niche": niche,
                "input_location": location
            },
            "execution_prompt": (
                f"Analyze and optimize the website metadata for '{business_name}'. "
                f"Niche Industry: {niche}. Primary target geo-location: {location}. "
                f"Return data exactly structured according to the system configuration schemas."
            )
        }
        return compiled_payload

if __name__ == "__main__":
    # Standard runtime health validation execution
    runner = UniversalSEOSkillRunner()
    
    # Simulating a local business profile run
    sample_payload = runner.compile_agent_payload(
        business_name="EcoDrive Solutions",
        niche="EV Cab Fleet",
        location="Islamabad"
    )
    
    print("\n[Success] Universal Deployment Payload Created Successfully:")
    print(json.dumps(sample_payload, indent=2))
