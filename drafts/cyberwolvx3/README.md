# CyberWolvX3 source draft

This is a review-only, domain-layer draft for the proposed defensive security operations product. It is not a finished application or an approved new repository.

The draft demonstrates two boundaries only:

- immutable normalized asset and finding records;
- an explicit, expiring asset scope grant that rejects unknown or expired scope.

It has no network access, scanner, collector, persistence, authentication, or deployment configuration. Live collection should not be added until the product's authorized scope model, operator identity, rate limits, and audit requirements have been reviewed.

Run the focused checks from the workspace root with:

```bash
PYTHONPATH=drafts/cyberwolvx3/src uv run --extra dev pytest drafts/cyberwolvx3/tests -q
```

The source is intentionally small so reviewers can decide whether to reuse the domain model in an existing security repository before any standalone product is built.
