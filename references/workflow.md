# Course Analysis Workflow

## 1. Rank sources

Use this default authority order:

1. exam announcement and syllabus;
2. instructor slides and lecture transcripts;
3. assignments, official solutions, and past exams;
4. textbook and assigned readings;
5. student notes and third-party summaries.

Resolve conflicts in favor of the higher-ranked source and disclose meaningful conflicts.

## 2. Build the knowledge map

For each module, record:

- concepts and definitions;
- procedures, formulas, proofs, algorithms, or techniques;
- comparisons and boundary cases;
- examples and counterexamples;
- instructor repetition or explicit exam hints;
- assignment frequency;
- prerequisites and downstream dependencies;
- likely misconceptions.

Assign a priority using evidence rather than intuition. A practical score is:

`priority = syllabus_weight + assignment_frequency + instructor_emphasis + prerequisite_centrality`

Use the score only for ranking; do not present it as an official grade weight.

## 3. Infer assessment format carefully

Prefer explicit rules. When rules are missing:

- infer from past exams only if there is enough consistent evidence;
- infer from assignments with lower confidence;
- otherwise propose a balanced format appropriate to the discipline;
- label all inferred counts, scoring, and timing assumptions.

## 4. Construct multiple papers

Keep papers comparable by sharing the same blueprint, difficulty distribution, and module weights. Change surface details, examples, numbers, datasets, and prompts. Avoid answer-pattern artifacts in objective questions.

Suggested difficulty bands:

- foundational: direct recall or one-step application;
- standard: comparison, multi-step application, or moderate transfer;
- challenging: novel transfer, synthesis, proof, debugging, or case analysis.

## 5. Use original questions

Include original assignment or past-paper questions only when the user requests or permits it. Label them clearly. Do not falsely call reconstructed or paraphrased questions original.

## 6. Deliver

Make the study guide navigable, concise, and exam-oriented. Keep the question paper usable without exposing answers. Put answer keys after a clear divider or in a separate artifact according to the user request.

