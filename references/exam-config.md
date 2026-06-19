# Exam Configuration

Use a JSON configuration to avoid hardcoded formats.

## Top-level fields

- `title`: exam title.
- `total_points`: required total score.
- `duration_minutes`: optional duration.
- `paper_count`: number of parallel papers.
- `difficulty`: object whose values sum to 1.
- `source_policy`: whether original questions may be reused.
- `sections`: ordered list of question sections.

## Section fields

- `id`: unique lowercase identifier used by Markdown markers and answer keys.
- `type`: question type.
- `label`: user-facing section title.
- `count`: number of questions.
- `points_each`: points per question.
- `answer_required`: whether an answer-key entry is required.
- `rubric_required`: whether an open-ended rubric is required.
- `constraints`: optional type-specific instructions.

The validator computes total score as the sum of `count * points_each`.

## Markdown markers

Place a marker immediately below each section heading:

```markdown
<!-- exam-section:single-choice -->
```

Number questions from 1 within each section. Store answers in a separate JSON file:

```json
{
  "single-choice": {"1": "A", "2": "C"},
  "short-answer": {"1": ["point one", "point two"]}
}
```

Run:

```text
python scripts/validate_exam.py --exam exam.md --config exam-config.json --answers answer-key.json
```

