from src.rag import build_prompt, NO_ANSWER
def test_prompt_requires_grounded_answers():
    prompt = build_prompt("What is the answer?", [{"source":"a.txt","chunk_id":0,"text":"The answer is 42."}], [])
    assert "only the DOCUMENT CONTEXT" in prompt
    assert NO_ANSWER in prompt
    assert "a.txt" in prompt
