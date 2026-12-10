# Investigating the Effects of LLM Choice and Prompt Type on Hallucination Rates
Anushka Reddy Annareddy, Srija Reddy Koya, Ibrahim Mohammed — University of Oklahoma, Fall 2026.

## Reproduce the analysis
Extract this archive. In its directory run `python -m pip install -r requirements.txt`, then `python verify_analysis.py`. The script verifies the question-level sample, analysis datasets, aggregate rates and sets of Holm-adjusted p-values against the saved results. It does not independently validate factual labels or regenerate model responses.

## Contents
- sampled_questions.csv: 200 selected benchmark questions (HaluEval, https://github.com/RUCAIBox/HaluEval).
- SEP RESEARCH.ipynb: original experimental notebook, including exploratory and historical cells; not tested end-to-end in a fresh runtime.
- prompt_templates.txt: exact prompt definitions extracted from the notebook.
- combined_results_recovered.csv: all 1,800 generated responses.
- final_evaluation_audited.csv: authoritative provisional AI-assisted labels for 450 responses.
- primary_analysis.csv: 378 responses, 42 matched questions.
- sensitivity_analysis.csv: 426 responses, excluding only unresolved hallucination labels.
- condition_results.csv, rq1_results.csv, rq2_results.csv, sensitivity_rq1.csv, sensitivity_rq2.csv, abstention_results.csv: descriptive results.
- statistical_results.csv, pairwise_results.csv: matched tests and Holm adjustments.
- research_figures/: three original figures.
- evaluation_guidelines.md: scoring criteria and limitations.

## Generation
Use the supplied 200 questions and original notebook with Hugging Face Transformers in a GPU runtime. Models: Qwen/Qwen2.5-1.5B-Instruct, HuggingFaceTB/SmolLM2-1.7B-Instruct, Qwen/Qwen2.5-3B-Instruct. Apply each model's chat template and the supplied prompt definitions; max_new_tokens=150, do_sample=False. Original model revisions and exact dependency versions are not confirmed. The original 200-question selection procedure is not verified here; the supplied sample fixes the inputs. Notebook cells may require uploaded files or runtime setup. Use saved responses for statistical reproduction rather than assuming regenerated responses will be identical.

## Analysis
Sort unique question IDs and sample 50 without replacement with pandas random_state=42. Retain all nine conditions. Exclude all questions containing unresolved hallucination labels for primary analysis; exclude only flagged rows for sensitivity analysis. These exclusions were chosen post hoc. Hallucination rate includes unanswered responses without false claims in the denominator. The adjusted rate excludes that label only. Use Cochran Q within each model or prompt (six tests, Holm correction), then exact McNemar follow-ups for significant omnibus tests (12 tests, Holm correction). These are conditional comparisons, not factorial interaction tests.

## Limitations and status
AI-assisted labels are provisional; independent human verification and inter-rater agreement are pending. Earlier scoring files are intentionally excluded to avoid confusion. The analysis verification script was added during packaging and executed successfully; the full generation notebook was not rerun. Requirements list the analysis verification environment, not the original Colab environment. Confirm course and dataset redistribution requirements before public release.

