import os
from dotenv import load_dotenv
from orchestrator import run_pipeline

# Load API key from .env file
load_dotenv()

# Verify API key is loaded
if not os.getenv("ANTHROPIC_API_KEY"):
    print("ERROR: No API key found!")
    print("Please create a .env file with your ANTHROPIC_API_KEY")
    exit(1)

if __name__ == "__main__":
    print("\nWelcome to NemesisAI")
    print("Every unfair bill has a Nemesis.\n")
    
    # Run the full multi-agent pipeline
    results = run_pipeline()
    
    print("\nAnalysis complete!")
    print("Check the output above for your full report and dispute letter.")