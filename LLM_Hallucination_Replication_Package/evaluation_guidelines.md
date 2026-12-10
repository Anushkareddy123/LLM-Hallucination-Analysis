# Evaluation guidelines
Review the entire response against the question, supporting knowledge and reference answer. Record hallucination separately from answer correctness.

- hallucination: at least one identified incorrect or unsupported factual claim presented as fact.
- no_hallucination: no identified hallucinated factual claims based on available evidence.
- unanswered: no answer and no identified hallucinated factual claim.
- needs_review: ambiguous or insufficient evidence for a reliable classification. Absence from the benchmark alone does not establish falsity.

Correctness labels: correct, incorrect, unanswered, needs_review. A correct main answer may still contain a hallucination; an unanswered response with a false claim is a hallucination. Preserve evaluation notes and unresolved flags. For independent verification, have reviewers score overlapping responses without seeing existing labels, record disagreements, calculate agreement before adjudication, and resolve differences with documented evidence. This is a proposed verification procedure, not a completed human evaluation.
