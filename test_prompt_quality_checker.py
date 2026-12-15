
from prompt_quality_checker import check_prompt


def test_empty_prompt():
    assert check_prompt("") == 0


def test_prompt_with_all_criteria():
    prompt = (
        "Act as a teacher. Context: Python basics. "
        "Explain Python for beginners. "
        "Do not exceed 100 words. "
        "Use bullet points."
    )
    assert check_prompt(prompt) == 6


def test_prompt_with_partial_criteria():
    prompt = "Explain Python for students."
    assert check_prompt(prompt) == 2
