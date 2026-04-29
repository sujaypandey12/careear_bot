# Yeh function Role Prompting aur Chain of Thought
# dono ko combine karke prompt banata hai

def build_prompt(user_question):

    # ROLE PROMPTING — model ko expert persona dena
    system_prompt = """
    You are an expert career counselor with 20 years of experience.
    You have helped thousands of people in India with career decisions.
    Always respond in a warm, encouraging tone.
    """

    # CHAIN OF THOUGHT — step by step sochne ka instruction
    user_prompt = f"""
    Answer this career question step by step:

    Step 1: Understand what the person is asking
    Step 2: Think about their possible background
    Step 3: Give 3 specific suggestions
    Step 4: Give one final recommendation

    Question: {user_question}

    Respond ONLY in this JSON format:
    {{
        "understanding": "...",
        "suggestions": ["...", "...", "..."],
        "final_recommendation": "..."
    }}
    """

    return system_prompt, user_prompt