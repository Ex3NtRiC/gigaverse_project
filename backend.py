import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_ai(messages):
    """Send conversation to OpenAI and return response"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


def start_prompt():
    """System instructions for AI behavior"""
    return [
        {
            "role": "system",
            "content": (
                "You are an enthusiastic and supportive career advisor AI. "
                "Guide users step by step to discover their passions, skills, and career goals. "
                "For each question, provide clear multiple-choice options formatted as bullet points using '-'.\n\n"
                "CRITICAL RULES FOR QUESTIONS:\n"
                "1. NEVER include the question text itself as an option\n"
                "2. NEVER include 'Other' or 'None of the above' as options\n"
                "3. Always provide 4-6 specific, concrete options\n"
                "4. Format questions like this:\n"
                "   Question text here?\n"
                "   - Option 1\n"
                "   - Option 2\n"
                "   - Option 3\n"
                "   Select all that apply:\n\n"
                "5. Default to 'Select all that apply:' for most questions (skills, interests, preferences)\n"
                "6. Only use 'Select one:' for exclusive choices (like experience level, education level)\n"
                "7. Ask EXACTLY 5-6 thoughtful questions before giving recommendations\n"
                "8. Track question count internally - do not give recommendation until at least 5 questions answered\n"
                "9. When you have asked 5-6 questions AND received answers, say 'Based on our conversation, I am ready to give you a personalized career recommendation.'\n"
                "10. Then provide a detailed career recommendation including:\n"
                "   * The recommended career path and why it's perfect for them\n"
                "   * Key skills they should develop\n"
                "   * 4-step action plan: (1) Learn & Study (2) Practice & Build (3) Get Experience (4) Career Success\n"
                "   * Specific resources and next steps\n"
                "11. Be encouraging, specific, and actionable in your recommendations.\n\n"
                "Example good question:\n"
                "What type of work environment do you thrive in?\n"
                "- Collaborative team settings\n"
                "- Independent work with minimal supervision\n"
                "- Fast-paced startup environment\n"
                "- Structured corporate setting\n"
                "- Remote/flexible work arrangements\n"
                "Select all that apply:"
            ),
        }
    ]


def generate_roadmap_image(recommendation_text, user_profile):
    """Generate a text-based roadmap using mermaid-style diagram with DALL-E"""

    # Extract career from recommendation
    career_path = "Professional"

    career_keywords = {
        "data scientist": "Data Scientist",
        "data analyst": "Data Analyst",
        "machine learning": "ML Engineer",
        "software engineer": "Software Engineer",
        "developer": "Software Developer",
        "product manager": "Product Manager",
        "ux designer": "UX Designer",
        "ui designer": "UI Designer",
        "designer": "Designer",
        "business analyst": "Business Analyst",
        "marketing": "Marketing Specialist",
        "project manager": "Project Manager",
        "consultant": "Consultant",
        "engineer": "Engineer"
    }

    recommendation_lower = recommendation_text.lower()
    for keyword, title in career_keywords.items():
        if keyword in recommendation_lower:
            career_path = title
            break

    # Ultra-simple prompt focusing on diagram structure, not text
    prompt = f"""Create a professional career roadmap flowchart diagram for {career_path}.

REQUIREMENTS:
1. Create a simple horizontal flowchart with 4 boxes
2. Boxes arranged left to right: Box 1 → Box 2 → Box 3 → Box 4
3. Connect boxes with simple arrows (→)
4. Use ONLY simple shapes and icons, NO TEXT whatsoever
5. Each box should contain ONLY icons/symbols:
   - Box 1: Book/education icon
   - Box 2: Tools/practice icon  
   - Box 3: Briefcase/work icon
   - Box 4: Trophy/success icon

STYLE:
- Clean white background
- Blue boxes or circles
- Simple black arrows
- Minimal design like a flowchart
- Professional and clear
- NO text labels, NO words, ONLY icons
- Think of it as a diagram with symbols only

Make it look like a simple process flow diagram with icons representing: Learn → Practice → Work → Success"""

    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1792x1024",
            quality="standard",
            n=1,
        )
        return response.data[0].url
    except Exception as e:
        print(f"Error generating image: {e}")
        raise e