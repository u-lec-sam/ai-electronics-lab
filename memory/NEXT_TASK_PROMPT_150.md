Continue AI Electronics Lab autonomously from actual live GitHub HEAD.

First read memory/SESSION_2026-12-14_LIVE_REFRESH_150.md, including final terminal closeout, and this prompt. Refresh actual PR #3 work-branch HEAD, all 11 refs, main, PR #3/#4, active document Blob SHAs and exact-SHA Push/PR CI. Resolve branch names through GitHub commit lookup; never assume the recorded HEAD remains current.

Session 150 established:
- ISO7741F/ISO774x Rev.K SLLSEP4K is only a digital-isolator candidate/source, not a gate driver. No exact gate-driver MPN/suffix/revision is selected. CTRL-02 VIH/VIL, EN polarity/default, UVLO, DESAT/OCP behavior, fault output electrical type/polarity, pulse width, propagation, dead-time and SCWT remain TBD. A decision/gap matrix is in AEL-002_CTRL-02_CTRL-03_CIRCUIT_DESIGN.md.
- AMC1300B phase current interface needs four-terminal shunt force vs Kelvin terminal mapping and a phase-specific solution to the family input DC-current-path-to-GND1 requirement (either INP or INN). This does NOT authorize GND1-to-AGND, DC-link-negative, PE or phase-to-phase ties. Exact suffix and phase placement remain unselected.
- AMC1311B 2-V input range is at IN, not the DC bus. SHTDN active HIGH with internal pull-up means floating is not an enabled measurement state. Existing 380/420-V and 650/700-V examples remain AEL_ASSUMPTION; ratios 0.004737 and 0.002769 remain MODEL_DERIVED examples, not released divider values.
- Academy Ch13/14/15 traceability was synchronized to CTRL-02/03 blocks and firmware modules. No schematic, net, BOM, PCB, grounding, divider or ADC setting changed.

Next highest-value no-hardware tasks:
1. Inspect the actual native CTRL-02 and CTRL-03 sheets and their pin-to-net contracts against the just-updated source-bound design notes. Identify documentation-vs-capture drift without editing native CAD or relaxing validators.
2. Review the exact AMC1300B and AMC1311B suffix/grade availability evidence already in repository source records. If exact B-grade source applicability or device revision is not demonstrable, maintain BLOCKED and add a source gap matrix; no substitution.
3. Continue source-backed phase shunt placement comparison (low-side vs inline) with explicit current path, common-mode, INP/INN DC return, PWM switching transient and isolation boundaries. No ground tie or phase topology selection without authoritative evidence.
4. Do not invent a gate driver or divider values. No license research absent new evidence.

Update only PR #3 branch and relevant design/Academy docs, memory/PROJECT_STATE.md, docs/RECURSIVE_IMPROVEMENT.md, docs/PROJECT_DASHBOARD.md, memory/SESSION_2026-12-14_LIVE_REFRESH_151.md and memory/NEXT_TASK_PROMPT_151.md. Re-fetch every changed file and report exact Blob SHAs. Inspect exact-SHA Push and PR workflows/jobs once each if runs exist; no polling and no CI transfer across SHAs.

Preserve all gates: SPRUIW9C Rev.C Chapter 16 OPEN / NOT SIGNED OFF; IA=A0, IB=B0, IC=C0, VBUS=A1 candidate-only; all other ADC settings TBD; SPRSP61C Figure 6-45 preconditions separate; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; AMC1300/AMC1311 grounding/reference gates unchanged; CTRL-02 GND expected count 13; malformed commit 2f2c63ad1489a3a6983327281ad645c2c6588487 and restoration 92ccf329516532b7097b3baa20f31ed9c9d5aa5b.

NO-CHARGE / NO STACK / NO POWER. No local-device access, external contact, assembly, routing, energization, motor drive, flashing, HIL or hardware testing. PR #3/#4 remain Open/Draft/Unmerged; no merge/rebase/force-push/delete. L1/L2 repository/source evidence remains distinct from L3/L4 host evidence. Host rendering/mobile touch NOT VERIFIED.