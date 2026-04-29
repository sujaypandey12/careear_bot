import json
from model_caller import call_all_models
from prompt import build_prompt


# Yeh function model ke raw text ko
# JSON mein convert karne ki koshish karta hai
def parse_response(raw_text):

    try:
        # Kabhi kabhi model JSON ke upar/neeche
        # extra text de deta hai — strip karo pehle
        cleaned = raw_text.strip()

        # Agar model ne ```json ``` lagaya ho toh hatao
        if "```json" in cleaned:
            cleaned = cleaned.split("```json")[1]
            cleaned = cleaned.split("```")[0]

        return json.loads(cleaned)

    except:
        # JSON nahi bana toh None return karo
        return None


# Yeh function sabse best answer chuntta hai
def pick_best(valid_answers):

    # Sabse lamba final_recommendation wala answer
    # best mana jaayega — zyada detail = zyada sochi hui baat
    best = max(
        valid_answers,
        key=lambda x: len(x.get("final_recommendation", ""))
    )

    return best


# Yeh main function hai — sab kuch yahan jod'ta hai
def get_best_answer(user_question):

    # Step 1 — prompt banao
    system_prompt, user_prompt = build_prompt(user_question)

    # Step 2 — teeno models pe chalao
    all_responses = call_all_models(system_prompt, user_prompt)

    # Step 3 — valid JSON answers filter karo
    valid_answers = []

    for item in all_responses:
        parsed = parse_response(item["response"])

        if parsed is not None:
            valid_answers.append(parsed)
            print(f"{item['model']} ka answer valid hai ✓")
        else:
            print(f"{item['model']} ka answer invalid tha ✗")

    # Step 4 — koi valid answer nahi aaya
    if len(valid_answers) == 0:
        return {"error": "Koi bhi model sahi JSON nahi de paya"}

    # Step 5 — best answer chunno
    return pick_best(valid_answers)