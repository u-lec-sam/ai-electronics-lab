# ChatGPT host UI interaction evidence protocol

## Purpose

Define what can and cannot be proven about the visibility and mobile interaction of the response controls used by AI Electronics Lab. This protocol deliberately separates repository/source validation from the ChatGPT host renderer and the user's actual mobile input.

## Evidence levels

| Level | Evidence | What it establishes | What it does not establish |
|---|---|---|---|
| L1 — Repository contract | GitHub CI runs repository tests and validator self-tests | The committed validator and its fixtures behave as expected | That any particular response contains controls |
| L2 — Response-source check | The exact captured response source passes `scripts/validate_operator_response.py` | The captured source contains the required labels/actions/prompt bindings | That the host rendered the controls or made them tappable |
| L3 — Host visual check | A screenshot of the actual ChatGPT client shows the response and its controls | The controls were visibly rendered in that client at capture time | That a tap hit the control or the action succeeded |
| L4 — Host interaction check | A screen recording or paired before/after captures show the tap and the expected result | The specific control was actionable in that client/session and the observed result followed | That all clients, sessions, screen sizes, or future responses behave identically |

Never report L1 or L2 as L3/L4. Never infer L4 from a screenshot of visible controls.

## Mobile verification procedure

Use the actual client in which the user experienced the issue. Treat the Android ChatGPT app and ChatGPT in a mobile browser as separate clients; passing one does not prove the other.

1. Record the client type (Android app or mobile browser), app/browser version, device/OS version, date/time and conversation context. Do not expose account identifiers.
2. Capture a screenshot showing the complete assistant response and the **개선하기** control, including enough surrounding context to identify which response it belongs to. This is L3 visual evidence only.
3. For an interaction test, record the screen before the tap, the tap itself, and the resulting state. Keep the control label visible in the recording where practical.
4. Tap **개선하기** once. Verify that the resulting new user message is the intended improvement-only prompt and that it is submitted in the same conversation. A tap animation alone is not success.
5. If separately checking **Copy for new chat**, tap it and paste into an unsent composer or other safe scratch area. Compare the pasted text with the expected canonical prompt; do not send it merely to test clipboard behavior.
6. Record the result as L4 only when the post-action result is visible and matches the expected action. Otherwise mark it failed or inconclusive and preserve the capture.
7. Redact names, email addresses, tokens, private project data and unrelated conversation content before sharing evidence. Do not commit raw screenshots, recordings, HAR files or other potentially sensitive artifacts to the public repository.

A test intended to exercise a production action should be run only when the user intends that action. For a non-destructive interaction check, use a separate test conversation and a harmless test prompt.

## Supported evidence channels and limits

- A user-provided screenshot or screen recording from the actual ChatGPT client is the direct evidence for L3/L4. The agent may inspect an artifact the user supplies, but cannot independently capture the user's Android screen or touch events from this GitHub connection.
- OpenAI Support's UI troubleshooting guidance accepts screenshots and screen recordings as useful evidence. It also describes HAR capture for browser-based UI troubleshooting when Support requests it. HAR files may contain sensitive data; do not collect or share one casually. Follow Support's instructions and sanitize before sharing.
- The official mobile-app troubleshooting guidance recommends comparing the same account on the web and mobile app for supported app troubleshooting. That comparison can isolate a client-specific issue; it is not an automated tap-test API.
- ChatGPT Work cloud browser runs on a separate remote computer and interacts with supported websites. It is not the user's Android app, does not share the user's local browser session, and therefore cannot prove that a control rendered or received a tap on the user's phone.
- GitHub Actions, repository connectors, and source validators have no documented access in this workflow to the live ChatGPT message render tree, mobile hit targets, touch dispatch, or host-side action telemetry. Do not claim such access or fabricate host test results.

## Reporting template

For each test, record:

- Exact response/turn reference (avoid copying private content into public records)
- Client: Android app or mobile browser
- App/browser and OS versions
- Evidence level: L1, L2, L3 or L4
- Control tested: `개선하기`, `Run next task`, or `Copy for new chat`
- Expected result
- Observed result
- Evidence artifact location and redaction status
- Status: PASS / FAIL / INCONCLUSIVE

An L3/L4 status requires user-supplied evidence from the actual client. If no such artifact is available, report host rendering and interaction as **NOT VERIFIED**.

## Current project boundary

This repository can strengthen source-level contracts and test fixtures, but it cannot close the host-UI evidence gap by CI alone. Do not weaken or remove existing response-validator or repository regression tests to make this limitation appear resolved. No paid service, local-device access, external contact, or physical/hardware action is required or authorized by this protocol.
