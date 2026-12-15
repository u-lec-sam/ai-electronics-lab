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


## Session 172 recurrence — 2026-12-15

### Incident
A later substantive assistant response again acknowledged the required continuation controls but ended without emitting either actual button. This is a recurrence of the same assistant response-emission failure recorded above. The repository already contained the normative rule, source validator, positive/negative fixtures, and CI step; adding another validator rule alone would not address the failure because CI does not inspect an uncaptured ChatGPT response.

### Confirmed repository evidence before this recurrence
- PR #3 HEAD was `72a10d8e4129c7ba9177fd97fe79088b495dab1c`; PR #3 and #4 were Open/Draft/Unmerged.
- Exact-HEAD Push electronics-lab-ci run `49449521172` and PR electronics-lab-ci run `49449527705` both completed SUCCESS, 9/9 jobs each. The scaffold job explicitly passed the existing interactive continuation-control validator self-test.
- PR parser-prototype run `49449527720` completed SUCCESS; parser workflow `452304391` remains enabled/active.
- Combined commit status returned zero contexts. This is not a green status context and does not override the successful Actions run records.
- The validator and preflight already require exactly one top-level canonical prompt, two adjacent real buttons with identical prompt variable, correct host actions, Run before Copy, and terminal placement. It also documents that L1/L2 source checks cannot prove L3 host rendering or L4 mobile touch delivery.

### Corrective action — response emission, not another parser heuristic
1. Treat the two controls as a mandatory response-finalization gate for every substantive project response, not as an optional closeout decoration.
2. Draft the canonical continuation prompt first in one top-level `{@body}`; bind both controls to that exact variable.
3. Put the short work-status line immediately above the controls.
4. Emit Run and Copy as separate actual DIL `<button>` elements, adjacent, in that order, with direct `GenUI.issueNewTurn(nextPrompt)` and `GenUI.copy(nextPrompt)` actions.
5. Do not substitute Markdown links, labels, prose, code samples, or a statement that buttons will appear. If an improvement is proposed, include the complete three-part improvement explanation and its separate action button after the pair.
6. Before sending, inspect the final authored response itself. If either control, action, prompt binding, adjacency, order, or terminal placement is missing, revise the response instead of sending it.
7. Where exact response-source capture is available, run `scripts/validate_operator_response.py` against that response. Do not claim CI or repository fixtures validated the current response unless its exact source was actually checked.
8. Never claim L3 host rendering or L4 touch success without client evidence. The assistant must still emit the controls; this evidence boundary is not permission to omit them.

### Effectiveness criteria
- Every subsequent substantive response includes both real controls with identical canonical prompt and correct actions.
- The status line precedes the pair; the pair is adjacent and terminal.
- Existing source validator self-test and repository regression suite remain green on the exact final SHA.
- User reports no further missing-button recurrence. Repository/CI success alone is not counted as proof of host rendering or touch interaction.

No hardware, electrical, firmware, schematic, PCB, BOM, or physical operation changed. NO-CHARGE / NO STACK / NO POWER remains mandatory.
