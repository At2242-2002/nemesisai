from agents.parser_agent import run_parser_agent
from agents.evaluator_agent import run_evaluator_agent
from agents.critic_agent import run_critic_agent
from tools.dispute_letter import generate_dispute_letter

def run_pipeline():
    """
    Orchestrator - Central Controller for NemesisAI
    Coordinates all agents in sequence:
    User Bill -> Agent 1 (Parser) -> Agent 2 (Evaluator) -> Agent 3 (Critic) -> Dispute Letter
    """
    print("\n")
    print("="*60)
    print("   NEMESISAI - Medical Bill Analysis System")
    print("   Every unfair bill has a Nemesis.")
    print("="*60)
    print("\nStarting multi-agent pipeline...\n")

    # Step 1 - Run Parser Agent
    print(">>> STEP 1: Parsing and decoding your medical bill...")
    parser_output = run_parser_agent()

    # Step 2 - Run Evaluator Agent
    print(">>> STEP 2: Evaluating charges against Medicare benchmarks...")
    evaluator_output = run_evaluator_agent(parser_output)

    # Step 3 - Run Critic Agent
    print(">>> STEP 3: Running quality control on findings...")
    critic_output = run_critic_agent(evaluator_output)

    # Step 4 - Generate Dispute Letter
    print(">>> STEP 4: Generating your dispute letter...")
    dispute_letter = generate_dispute_letter(critic_output)

    # Final Summary
    print("="*60)
    print("NEMESISAI COMPLETE - Here is your summary:")
    print("="*60)
    print(f"Total Charged:          ${evaluator_output['total_charged']:,.2f}")
    print(f"Medicare Benchmark:     ${evaluator_output['total_medicare']:,.2f}")
    print(f"Potential Savings:      ${evaluator_output['potential_savings']:,.2f}")
    print(f"Flagged Issues:         {len(evaluator_output['flagged_items'])}")
    print("="*60)
    print("\nDispute letter has been generated above.")
    print("Print it, sign it, and send it to your hospital billing department.")
    print("\n")

    return {
        "parser_output": parser_output,
        "evaluator_output": evaluator_output,
        "critic_output": critic_output,
        "dispute_letter": dispute_letter
    }
