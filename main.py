import os
import subprocess
from llm_engine.generator import generate_bdd_scenarios

# 1. DEFINE THE VALIDATION LOGIC
# These are the strings we actually implemented in web_steps.py.
# If the AI hallucinates something else, we catch it here.
KNOWN_STEPS = [
    "Given I am on the login page",
    "When I enter valid credentials",
    "When I enter invalid credentials",
    "When I click the login button",
    "Then I should see the products page",
    "Then I should see an error message"
]


def validate_scenarios(gherkin_text):
    """
    Checks if every step in the generated Gherkin exists in our KNOWN_STEPS list.
    """
    print("\n--- VALIDATING STEPS ---")
    lines = gherkin_text.split('\n')
    all_valid = True

    for line in lines:
        stripped = line.strip()
        # Only check lines that start with Given/When/Then/And
        if stripped.startswith(('Given', 'When', 'Then', 'And')):
            # Check if this line contains any of our known steps
            match = any(step in stripped for step in KNOWN_STEPS)
            if not match:
                print(f"❌ WARNING: Unknown step found: '{stripped}'")
                all_valid = False
            else:
                print(f"✅ Step valid: '{stripped}'")

    return all_valid

# 2. THE MAIN WORKFLOW


def main():
    print("=== LLM-Assisted BDD Tester ===")

    # Step A: Get User Requirement
    requirement = input(
        "\nEnter the test requirement (e.g., 'Verify login works for valid users but fails for invalid ones'):\n> ")
    if not requirement:
        # Default for testing
        requirement = "Verify login functionality for valid and invalid users"

    # Step B: Generate Gherkin via LLM
    print("\n... Contacting Gemini to generate test cases ...")
    gherkin_output = generate_bdd_scenarios(requirement)

    print("\n--- GENERATED SCENARIOS ---")
    print(gherkin_output)

    # Step C: Save to file
    feature_path = "features/generated.feature"
    with open(feature_path, "w") as f:
        f.write(gherkin_output)
    print(f"\nSaved to {feature_path}")

    # Step D: Validate
    if not validate_scenarios(gherkin_output):
        print("\n⛔ VALIDATION FAILED: The AI generated steps we haven't coded yet.")
        print("Please try again or update web_steps.py")
        return

    # Step E: Manual Approval
    print("\n-----------------------------------")
    approval = input(
        "Look at the scenarios above. Run the @happy_path tests? (y/n): ")

    if approval.lower() == 'y':
        print("\n🚀 Starting Test Execution (Behave + Playwright)...\n")
        # Run the 'behave' command targeting the @happy_path tag
        # We use subprocess to run it just like you would in the terminal
        subprocess.run(["behave", "features/generated.feature",
                       "--tags=@happy_path"], shell=True)
        print("\n=== EXECUTION FINISHED ===")
    else:
        print("Execution cancelled.")


if __name__ == "__main__":
    main()
