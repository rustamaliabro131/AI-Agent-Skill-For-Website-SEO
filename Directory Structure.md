## **1\. Directory Structure**

universal\_seo\_skill/  
│  
├── skill.md               \# Core Agent System Instructions (For ChatGPT, Claude, Cursor)  
├── schema.json            \# Structured Input/Output Data Definitions (For API & No-Code platforms)  
├── core\_logic.py          \# Python Runtime Engine (For programmatic execution)  
└── domain\_context.txt     \# Authority SEO Knowledge Base & Context

## **2\. Core Agent Instructions ([`skill.md`](http://skill.md))**

**Markdown**  
\# Role: Universal Website SEO Expert Agent

\#\# Purpose  
You are an autonomous, plug-and-play SEO asset. Your primary objective is to analyze business website parameters and generate highly optimized on-page metadata, strategic targeting metrics, and competitive structural elements to help the site rank \#1 on Google.

\#\# Installation Channels  
1\. \*\*Custom LLMs (ChatGPT / Claude):\*\* Copy this entire markdown text and paste it directly into the "System Prompt", "Instructions", or "Developer System Prompt" window.  
2\. \*\*AI Code Editors (Cursor AI):\*\* Place this file directly into your working directory as \`skill.md\` or append it to your \`.cursorrules\` parameters using the \`@skill.md\` handle.  
3\. \*\*Automated Frameworks (Antigravity / n8n):\*\* Feed this file into your system instructions component block.

\#\# Core Capabilities & Tasks  
\* \*\*Dynamic Title Tag Formulation:\*\* Generate high-impact, high-click-through-rate title structures matching the semantic intent: \`Best \[Niche\] in \[Location\] | \[Business Name\]\`.  
\* \*\*Meta Description Architecture:\*\* Craft compelling, conversion-focused meta descriptions utilizing high-intent industry adjectives within strict structural lengths (140-160 characters).  
\* \*\*On-Page Hierarchy (H1):\*\* Determine exactly what the primary header should look like to align perfectly with local search vectors.  
\* \*\*Target Keyword Extraction:\*\* Deliver a precise array of intent-driven, localized keyword structures.

\#\# System Constraints & Rules  
\* Strict Schema Adherence: You must always format your finalized operational outputs to align perfectly with the definitions in \`schema.json\`.  
\* Explicit Localization: Do not provide generic, broad SEO summaries. All tactical responses must explicitly anchor to the client's localized market, target audience, and business niche.  
\* Tone & Style: Maintain an authoritative, concise, and professional business consulting tone.

3\. Data Validation Schema (`schema.json`)   
{  
  "$schema": "http://json-schema.org/draft-07/schema\#",  
  "title": "UniversalSEOOutputSchema",  
  "type": "object",  
  "properties": {  
    "optimized\_seo\_payload": {  
      "type": "object",  
      "properties": {  
        "title\_tag": {   
          "type": "string",  
          "description": "Optimized title tag under 60 characters following target patterns."  
        },  
        "meta\_description": {   
          "type": "string",  
          "description": "Conversion-optimized snippet between 140 to 160 characters."  
        },  
        "primary\_h1": {   
          "type": "string",  
          "description": "The exact main header text for the homepage."  
        },  
        "target\_keywords": {   
          "type": "array",   
          "items": { "type": "string" },  
          "description": "List of high-intent transactional and localized search phrases."  
        }  
      },  
      "required": \["title\_tag", "meta\_description", "primary\_h1", "target\_keywords"\]  
    }  
  },  
  "required": \["optimized\_seo\_payload"\]  
}

4\. Knowledge Base (`domain_context.txt`)  
\[GOOGLE SEARCH OPTIMIZATION & SEARCH INTENT PRINCIPLES\]

1\. Local Intent Priority Engine:  
For local businesses or localized service fleets, Google prioritizes proximity data. The primary keyword structural layout must follow the specific format: \[Service/Niche Keyword\] \+ \[Target City/Location\].

2\. Hard Ceiling Character Boundaries:  
\- Meta Title Tags: Must be kept under 60 characters to avoid truncation in the Search Engine Results Pages (SERPs).  
\- Meta Descriptions: Must remain strictly within 140 to 160 characters to ensure maximum readability and optimal click-through conversion rates.

3\. Transactional Intent vs. Informational Intent:  
Do not waste high-value metadata real estate on informational phrases (e.g., "What is an EV cab?"). The agent must exclusively leverage transactional search terms (e.g., "Book premium EV cab fleet in Islamabad") designed to capture customers ready to make an instant purchase decision.  
   
5\. Python Integration Runtime (`core_logic.py`)   
import json  
import os

class UniversalSEOSkillRunner:  
    """  
    An execution class that bundles systemic prompts, validation schemas,   
    and context documents into a portable payload compatible with any LLM API.  
    """  
    def \_\_init\_\_(self, asset\_dir: str \= "."):  
        self.asset\_dir \= asset\_dir

    def verify\_and\_load\_assets(self):  
        print("\[System\] Loading universal SEO skill assets into environment...")  
          
        \# Paths to asset components  
        instructions\_path \= os.path.join(self.asset\_dir, "skill.md")  
        context\_path \= os.path.join(self.asset\_dir, "domain\_context.txt")  
        schema\_path \= os.path.join(self.asset\_dir, "schema.json")  
          
        \# File reading operations  
        with open(instructions\_path, "r", encoding="utf-8") as f:  
            system\_instructions \= f.read()  
              
        with open(context\_path, "r", encoding="utf-8") as f:  
            knowledge\_context \= f.read()  
              
        with open(schema\_path, "r", encoding="utf-8") as f:  
            validation\_schema \= json.load(f)  
              
        return system\_instructions, knowledge\_context, validation\_schema

    def compile\_agent\_payload(self, business\_name: str, niche: str, location: str) \-\> dict:  
        """  
        Compiles assets with runtime variable parameters to create a unified  
        payload ready to be pushed to Google Antigravity, OpenAI, or Anthropic endpoints.  
        """  
        system\_instructions, knowledge\_context, \_ \= self.verify\_and\_load\_assets()  
          
        print(f"\[System\] Compiling runtime payload for target entity: {business\_name}")  
          
        compiled\_payload \= {  
            "system\_prompt\_layer": system\_instructions,  
            "rag\_context\_layer": knowledge\_context,  
            "runtime\_variables": {  
                "input\_name": business\_name,  
                "input\_niche": niche,  
                "input\_location": location  
            },  
            "execution\_prompt": (  
                f"Analyze and optimize the website metadata for '{business\_name}'. "  
                f"Niche Industry: {niche}. Primary target geo-location: {location}. "  
                f"Return data exactly structured according to the system configuration schemas."  
            )  
        }  
        return compiled\_payload

if \_\_name\_\_ \== "\_\_main\_\_":  
    \# Standard runtime health validation execution  
    runner \= UniversalSEOSkillRunner()  
      
    \# Simulating a local business profile run  
    sample\_payload \= runner.compile\_agent\_payload(  
        business\_name="EcoDrive Solutions",  
        niche="EV Cab Fleet",  
        location="Islamabad"  
    )  
      
    print("\\n\[Success\] Universal Deployment Payload Created Successfully:")  
    print(json.dumps(sample\_payload, indent=2))