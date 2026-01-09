import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the key
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("API Key not found! Make sure it's in your .env file.")


def generate_bdd_scenarios(user_requirement):
    """
    Sends the user requirement to Google Gemini (New SDK) and asks for strict Gherkin output.
    """

    # 1. Initialize the new Client
    client = genai.Client(api_key=API_KEY)

    # 2. Define the constraints
    known_steps = """
    - Given I am on the login page
    - When I enter valid credentials
    - When I enter invalid credentials
    - When I click the login button
    - Then I should see the products page
    - Then I should see an error message
    """

    # 3. Construct the prompt
    prompt = f"""
    You are a QA Automation Expert.
    Convert the user's business requirement into a Gherkin BDD Feature file.
    
    RULES:
    1. You must generate at least one Scenario (Happy Path) and tag it with @happy_path.
    2. You must generate at least one Negative Scenario.
    3. You must ONLY use the exact steps provided below. Do not invent new steps.
    
    ALLOWED STEPS:
    {known_steps}
    
    USER REQUIREMENT:
    {user_requirement}
    
    OUTPUT FORMAT:
    Return ONLY the Gherkin text (Feature, Scenario, Steps). 
    Do not add markdown code blocks (like ```gherkin). Just the raw text.
    """

    # 4. Generate content using the new syntax
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Clean up markdown if present
    clean_text = response.text.replace(
        "```gherkin", "").replace("```", "").strip()

    return clean_text
