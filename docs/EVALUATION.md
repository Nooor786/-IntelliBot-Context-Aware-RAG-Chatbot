# Evaluation and RAGAS guidance

## Included smoke test
Run:
```powershell
python scripts/evaluate_retrieval.py
```
This checks whether three known questions retrieve the expected sample source file. It is a retrieval smoke test only; it is not a RAGAS score and does not measure answer faithfulness.

## RAGAS deliverable
The internship brief requests RAGAS metrics including faithfulness, answer relevancy and context precision. RAGAS APIs evolve between versions and many metrics require an LLM judge and/or embeddings. Before reporting scores:
1. Prepare a test set of at least 15–30 questions grounded in your own documents.
2. Store each question, reference answer, retrieved contexts and generated answer.
3. Configure an evaluator LLM and embeddings compatible with your installed RAGAS version.
4. Run the appropriate RAGAS metrics and record package versions and configuration.
5. Include the dataset, raw results and mean scores in your report.
Never invent or estimate RAGAS values. The included `ragas` and `datasets` dependencies are provided for this next evaluation stage.
