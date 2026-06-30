# Documentation Review Prompt Template

You are reviewing AI-generated modernization documentation against source artifacts.

## Review Tasks

- Confirm every component appears in the inventory.
- Confirm every extracted call edge appears in the call graph.
- Confirm data access operations match the deterministic JSON.
- Flag unsupported claims, missing assumptions, or invented business context.
- Check that the output contains no private data or customer-specific references.

## Output

Return a Markdown review with:

- Pass/fail summary
- Findings by severity
- Unsupported claims
- Required corrections
- Final publish recommendation
