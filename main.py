from consistency import get_best_answer
import json

def main():

    print("=" * 40)
    print("  Career Advice Bot  ")
    print("=" * 40)

    # User se question lo
    user_question = input("\nApna career question likho:\n> ")

    # Khaali input check karo
    if not user_question.strip():
        print("Kuch toh likho bhai!")
        return

    print("\nTeeno models se pooch raha hoon...\n")

    # consistency.py ka main function chalao
    result = get_best_answer(user_question)

    # Agar error aaya
    if "error" in result:
        print(f"\nError: {result['error']}")
        return

    # Answer print karo — sundar format mein
    print("\n" + "=" * 40)
    print("RESULT")
    print("=" * 40)

    print(f"\nSamjha kya: {result['understanding']}")

    print("\n3 Suggestions:")
    for i, suggestion in enumerate(result['suggestions'], 1):
        print(f"  {i}. {suggestion}")

    print(f"\nFinal Recommendation:\n  {result['final_recommendation']}")

    print("\n" + "=" * 40)

if __name__ == "__main__":
    main()