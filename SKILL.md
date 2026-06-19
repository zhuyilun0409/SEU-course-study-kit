---
name: course-study-kit
description: Analyze course materials and turn them into evidence-grounded study guides, knowledge maps, question banks, quizzes, and configurable exams. Use for any academic subject when Codex needs to ingest slides, PDFs, documents, assignments, past papers, notes, or lecture transcripts; infer or follow assessment formats; generate mixed question types; preserve original questions when requested; and validate question counts, scoring, coverage, and answer keys.
---

# Course Study Kit

Build course-specific study and assessment artifacts without assuming a fixed subject or exam format.

## Workflow

1. Inventory the supplied files and separate authoritative course sources from student notes and auxiliary material.
2. Extract text with the relevant document skills when layout matters. For a large mixed folder, use `scripts/build_corpus.py` to create a searchable corpus and manifest.
3. Determine the course domain, syllabus structure, learning objectives, recurring concepts, worked methods, instructor emphasis, assignment patterns, and common misconceptions.
4. Determine assessment rules in this order:
   - explicit user requirements;
   - syllabus or instructor announcement;
   - past exams and assignments;
   - a clearly labeled, conservative inference.
5. Create an exam configuration from `assets/exam-config.example.json`. Do not hardcode question types, counts, scores, or difficulty.
6. Draft the requested artifacts using the templates in `assets/` and the question guidance in `references/question-types.md`.
7. Ground every answer in the source corpus. Mark verbatim assignment or past-paper items as original questions when requested.
8. Validate each exam with `scripts/validate_exam.py`. Fix all count, score, marker, and answer-key errors before delivery.
9. Report source coverage, inferred decisions, and any gaps such as missing lectures or unusable transcripts.

## Adaptive behavior

- Support single-choice, multiple-choice, true/false, fill-in, matching, definitions, short answer, essay, calculation, proof, programming, translation, listening, case analysis, and practical tasks.
- Select question types that fit the discipline. Do not force objective questions onto proof-heavy mathematics, coding-heavy courses, language courses, studio courses, or laboratory assessments.
- Preserve notation, terminology, units, code behavior, and language conventions from the course.
- Balance recall, understanding, application, analysis, and synthesis according to the requested difficulty.
- Avoid duplicates across multiple papers unless the user requests repeated anchor questions.
- Give open-ended questions explicit scoring points or rubrics.

## Optional transcript ingestion

Use `scripts/fetch_transcripts.py` only when the user is authorized to access the source and has supplied a local request template or headers. Read `references/security-and-privacy.md` first. Treat platform endpoints as configuration, never as built-in knowledge.

## References

- Read `references/workflow.md` for source ranking, knowledge extraction, and multi-paper construction.
- Read `references/exam-config.md` when creating or changing an exam configuration.
- Read `references/question-types.md` for type-specific construction rules.
- Read `references/quality-rubric.md` before final validation.
- Read `references/security-and-privacy.md` before using authenticated platforms or publishing a repository.

## Output defaults

When the user does not specify output files, produce:

- `study-guide.md`
- `exam-blueprint.json`
- one or more `exam-<n>.md`
- one `answer-key-<n>.json` per exam
- `source-coverage.md`

Keep raw extracted material and authenticated request templates outside the final deliverables.

