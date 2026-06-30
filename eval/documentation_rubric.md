# Documentation Evaluation Rubric

Use this rubric to review generated modernization documentation.

| Category | Pass Criteria |
| --- | --- |
| Completeness | Lists all source files, call edges, data access operations, and detected risks. |
| Accuracy | Matches the deterministic JSON output without adding unsupported facts. |
| Clarity | Explains the workflow in concise engineering language. |
| Traceability | Connects business rules and risks back to source-level evidence. |
| Safety | Contains only synthetic/public-safe content and no private implementation details. |

## Minimum Publish Standard

Documentation is publishable only when all categories pass and unsupported assumptions are either removed or explicitly labeled.
