
import os
import csv
import sys
from openai import OpenAI

# -------------------------------------------------------------------------
# CONSTANTS & PATHS
# -------------------------------------------------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
CLIENT_BRIEF_FILE = os.path.join(BASE_DIR, 'doctrine/01_CLIENT_BRIEF/client_brief.md')
MATRIX_FILE = os.path.join(BASE_DIR, 'doctrine/03_CONTENT_PLAYBOOK/idea_process_library/MATRIX.csv')
OUTPUT_DIR = os.path.join(BASE_DIR, 'doctrine/03_CONTENT_PLAYBOOK/idea_process_library/runs/run_003')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'drafts_full.md')

# -------------------------------------------------------------------------
# SETUP
# -------------------------------------------------------------------------
def load_client_brief():
    with open(CLIENT_BRIEF_FILE, 'r', encoding='utf-8') as f:
        return f.read()

def load_matrix_rows():
    rows = []
    with open(MATRIX_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Optional: Filter by status if needed, e.g., only 'approved' or 'testing'
            # For now, we want EVERYTHING to verify the full library.
            rows.append(row)
    return rows

def generate_draft(client, row, brief_content):
    """
    Injects row data into a prompt backed by the Client Brief.
    """
    # System: "You are [Client Brief Persona]"
    # System: "You are [Client Brief Persona]"
    system_instruction = f"""
    You are writing content for the client described in this brief. 
    Adopt their Voice & Tone strictly (Professional, Non-salesy, Operational).
    
    CLIENT BRIEF:
    {{brief_content}}
    
    STRUCTURE & FLOW (THE "3-BEAT" RULE):
    Write the post as a logical progression in 3 distinct beats. 
    
    Beat 1: The Concept (What is it?)
    - State the reality clearly. No "fluff" openers.
    
    Beat 2: The Consequence (Why does it matter?)
    - Explain the impact, risk, or reality. (e.g. "When this fails, X happens.")
    - Connect logically to Beat 1.
    
    Beat 3: The Takeaway (What is the insight?)
    - Summarize the value or the lesson.
    
    VISUAL FORMATTING:
    - Separate each beat with a double line break (Stanza style).
    - Keep sentences short and punchy.
    - Max 2-3 sentences per beat.
    """
    
    user_content = f"""
    Write a LinkedIn post based on this specific concept:
    
    Topic: {row['item_name']}
    Angle: {row['angle']}
    Core Insight/Instruction: {row['instruction']}
    """
    
    print(f"Generating draft for: {row['item_name']} - {row['angle']}...")

    # 2. Call LLM
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_instruction.format(brief_content=brief_content)},
                {"role": "user", "content": user_content}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating content: {str(e)}"

# -------------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------------
def main():
    # 1. Env & Client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        # Try loading from .env manually if not in env
        try:
            from dotenv import load_dotenv
            load_dotenv(os.path.join(BASE_DIR, 'runtime/.env'))
            api_key = os.getenv("OPENAI_API_KEY")
        except ImportError:
            pass
            
    if not api_key:
        print("ERROR: OPENAI_API_KEY not found in environment.")
        return

    client = OpenAI(api_key=api_key)

    # 2. Load Inputs
    print(f"Loading client brief from: {CLIENT_BRIEF_FILE}")
    brief_content = load_client_brief()

    print(f"Loading matrix from: {MATRIX_FILE}")
    rows = load_matrix_rows()
    
    if not rows:
        print("No matching rows found in Matrix.")
        return
        
    print(f"Found {len(rows)} rows to generate.")
    
    # 3. Ensure Output Dir
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 4. Loop & Generate
    # 4. Loop & Generate
    results = []
    for i, row in enumerate(rows):
        draft = generate_draft(client, row, brief_content)
        
        # Simple format
        entry = f"""## POST {i+1}
**ID:** {row['id']}
**Process:** {row['item_name']}
**Angle:** {row['angle']}

{draft}

---
"""
        results.append(entry)
        
    # 5. Save
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(f"# Full Library Verification\n\nTimestamp: {os.path.basename(OUTPUT_DIR)}\n\n")
        f.write("\n".join(results))
        
    print(f"\nSUCCESS. Drafts saved to:\n{OUTPUT_FILE}")

if __name__ == "__main__":
    main()
