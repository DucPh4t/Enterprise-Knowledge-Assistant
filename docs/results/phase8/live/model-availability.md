# Runtime model availability and approved release-scope decision

**Decision update:** owner explicitly approved the proposed bounded release-model
migration after the smoke. It is implemented as [ADR0010](../../../adr/0010-explicit-deployment-deepseek-model.md).
The proposal below is retained as the review record; its pending wording is historical.

The authorized GET /models returned HTTP200 with onlydeepseek-flash and
deepseek-v4-pro. No completion request was sent to retireddeepseek-chat. The user
explicitly approveddeepseek-flash **for the Phase8 smoke only**. Actual live3cases
use that model and explicitly disable thinking; none of the old Phase7 results,
model names, prompts, configuration, annotations or SPEC were rewritten.

The base deployment Compose and Settings still default todeepseek-chat per the
existing implementation. Its continued service cannot be established from this
metadata. The live result is therefore not proof that an unchanged default model
can serve a new release. A08-2 has actual evidence for the explicitly authorized
smoke profile; A08-8 release acceptance must retain this availability qualification.

Original concrete proposal (subsequently approved and applied):

```diff
--- infra/compose/deploy.compose.yaml (api.environment only)
-      LLM_MODEL: deepseek-chat
+      LLM_MODEL: ${EKA_DEPLOY_LLM_MODEL:?Choose and validate the release DeepSeek model}
```

Set `EKA_DEPLOY_LLM_MODEL=deepseek-flash` in the deploy example/runbook, not in frozen
benchmark or historical evaluation configuration. Make thinking-mode selection an
explicit runtime setting supported by the provider, pinned todisabled for this
release. Add offline payload/config regressions; preserve historical defaults for
old evidence. Record a new ADR for release-model migration; do not silently amend
SPEC or imply Phase7 performance transfer. No extra paid requests are needed or
permitted by this proposal; the smoke ledger remains closed4/5andUSD0.10cap intact.

This changes the release inference configuration beyond the explicit smoke-only
approval. Owner must approve that bounded deployment-model migration or accept a
qualified release retaining the legacy model availability blocker. Until then,
report A08-8 as pending that decision, never an unconditional PASS. No merge/tag
or public deployment is authorized by either option.
