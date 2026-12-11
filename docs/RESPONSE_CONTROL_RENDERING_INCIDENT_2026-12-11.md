# Response-control rendering incident — 2026-12-11

## Incident

A substantive assistant response omitted the required interactive continuation controls even though the repository's source validator and preflight documentation already required them. This is an assistant response-emission failure, not evidence that the validator or host renderer malfunctioned.

## Root cause boundary

- The repository validator checks a captured DIL response source only when that source is actually captured and passed to the validator.
- A green validator self-test proves the validator's fixtures, not that every assistant response invokes the validator or emits controls.
- GitHub Actions cannot inspect the live ChatGPT response tree or mobile touch dispatch.
- Therefore the observed omission is an L2 response-authoring/process gap. L3 host rendering and L4 interaction remain unverified without user-provided client evidence.

## Mandatory response-emission gate

For every substantive AI Electronics Lab response:

1. Declare one canonical continuation prompt in a top-level `{@body}`.
2. Emit two real, separate `<button>` controls, not Markdown labels, pseudo-buttons, links or explanatory prose:
   - `Run next task` calls `GenUI.issueNewTurn(nextPrompt)`.
   - `Copy for new chat` calls `GenUI.copy(nextPrompt)`.
3. Use the exact same canonical prompt variable for both actions.
4. Put Run before Copy, adjacent, and at the end of the response (except closing layout tags).
5. If an improvement proposal is included, place its three required explanations and a separate real `개선하기` button after the continuation pair; otherwise omit the improvement control.
6. Before sending, inspect the authored response itself for the actual DIL button elements and actions. Do not treat this GitHub record or CI as proof that the current response rendered.
7. Keep the short work-status line above the continuation controls.

## Verification and limits

- Existing `scripts/validate_operator_response.py` and its repository tests remain the source-level regression gate. Capture the exact response DIL source and run the validator when that source is available.
- Session 116 exact-head Push and pull_request runs on `870a3e27a6e85da638b0024d9506c6a8f7a69c3e` were later observed completed SUCCESS, with 9/9 successful jobs in each run. These validate only that SHA and do not prove the response in this incident or any later response rendered.
- Current response's L3 rendering and L4 tap behavior are NOT VERIFIED until the actual ChatGPT client supplies evidence.

## Safety

No engineering design, firmware, schematic, PCB, component selection or physical operation is changed. NO-CHARGE / NO STACK / NO POWER remains in force.
