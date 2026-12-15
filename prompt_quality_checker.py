
def check_prompt(prompt):
    prompt = prompt.lower()

    checks = {
        "Clear role": ["act as", "you are", "role:"],
        "Context": ["context", "background", "about"],
        "Specific task": [
            "create", "explain", "summarize", "analyze",
            "write", "compare", "generate", "solve"
        ],
        "Target audience": ["for beginners", "for students", "audience"],
        "Constraints": [
            "must", "avoid", "do not", "don't", "within", "limit"
        ],
        "Output format": [
            "bullet points", "table", "json", "steps",
            "format", "numbered list"
        ]
    }

    score = 0
    print("\nPROMPT QUALITY REPORT")
    print("-" * 30)

    for category, keywords in checks.items():
        found = any(word in prompt for word in keywords)

        if found:
            score += 1
            print(f"[PASS] {category}")
        else:
            print(f"[IMPROVE] {category}")

    print("-" * 30)
    print(f"Prompt Structure Score: {score}/6")

    if score == 6:
        print("Excellent! Your prompt has a strong structure.")
    elif score >= 4:
        print("Good prompt! A few improvements are possible.")
    else:
        print("Try adding more context, details and clear instructions.")

    return score


if __name__ == "__main__":
    print("PROMPT QUALITY CHECKER")
    user_prompt = input("\nEnter your prompt: ")

    if user_prompt.strip():
        check_prompt(user_prompt)
    else:
        print("Please enter a valid prompt.")
