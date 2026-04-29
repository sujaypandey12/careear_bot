from groq import Groq
from config import GROQ_API_KEY, MODELS

# Groq client banao — ek baar banana kaafi hai
client = Groq(api_key=GROQ_API_KEY)


# Yeh function ek model pe ek baar call karta hai
def call_model(model_name, system_prompt, user_prompt):

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt}
            ],
            temperature=0.7
        )

        # Model ka actual text answer nikalo
        return response.choices[0].message.content

    except Exception as e:
        # Agar koi error aaya toh print karo aur None do
        print(f"{model_name} mein error aaya: {e}")
        return None


# Yeh function teeno models pe call karta hai
def call_all_models(system_prompt, user_prompt):

    all_responses = []

    for model in MODELS:
        print(f"Calling {model}...")

        raw = call_model(model, system_prompt, user_prompt)

        # Sirf valid responses rakho
        if raw is not None:
            all_responses.append({
                "model": model,
                "response": raw
            })
            print(f"{model} — SUCCESS ✓")
        else:
            print(f"{model} — FAILED ✗")

    return all_responses