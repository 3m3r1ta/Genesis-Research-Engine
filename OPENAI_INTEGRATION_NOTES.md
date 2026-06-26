# OpenAI Integration Notes

The proposed engine can be implemented as a schema-first workflow using a model API that returns structured JSON.

## Recommended pattern

1. Ingest domain brief.
2. Apply Genesis variable mapping.
3. Return JSON matching `schemas/genesis-analysis.schema.json`.
4. Generate hypotheses and falsification tests.
5. Store output with provenance and model version.
6. Run comparison and validation passes.

## Important

AI outputs should be treated as draft analyses requiring human review.
