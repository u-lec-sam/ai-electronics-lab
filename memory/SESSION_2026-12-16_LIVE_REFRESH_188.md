# Session 188 — F280039C datasheet / errata applicability refresh

Date: 2026-12-16 (KST)

## Read-first and live refresh
- Read Session 187 record Blob 146fa0a1d9713c94e1342648caa28680931803f4 and prompt Blob 088005dab6148a8fa4ed824de4b94af4a37ec445.
- Read PR #3 Session 187 terminal checkpoint comment 7753489541.
- Starting PR #3 HEAD / work-branch ref: 0aa3c08771ed17965ea2a89602f941d91429bc6d; parent b42df13d4a1773edb9a639c0fd8b21ce7445d9f3; tree 59b85b0e6ef3ccfb5d8f3579923765014b56c176.
- Main: d273b9be56a63566d9a2f684760cdd34ed0b7da2.
- PR #3 Open/Draft/Unmerged, 2627 ahead / 6 behind, merge base 7262e002473f1cc39924d5c803ba9ee557f6b819, 499 changed files.
- PR #4 Open/Draft/Unmerged, HEAD e24134876728467a15a8d512511eb3c2ee1813e5, 150 ahead / 7 behind, merge base 5a2d74369ccf2a667ce56e8df5951c1b6bfe923f, 11 changed files.

## All 11 refs refreshed live
- agent/ael-002-48v-modular-servo-brief: 0aa3c08771ed17965ea2a89602f941d91429bc6d
- agent/ael-002-ch07-regeneration-exercise-20261202: dc72d8c1d3f626fb28b303845f7c8e6355bc22f1
- agent/ael-002-ci-closeout-20261202: 0c50c282c03764f99cd58bf3c2481e846b3f221a
- agent/ael-002-ci-diagnostic-20261202: 9ace4635a2d06342aae4f9f231ecd66034dc73c4
- agent/ael-002-ci-fixes-20261202: 0dd9c49f46c0244023503c7f8b80c5c7482904b9
- agent/ael-002-ci-fixes2-20261202: d31dccc67241b75c342a78262ec01ecf9b7d3584
- agent/ael-002-mna-event-heartbeat-20261202: 72c7e217c896f919fbdaca9e10bdfae1e4e8acad
- agent/mandatory-session-closeout: e24134876728467a15a8d512511eb3c2ee1813e5
- agent/one-button-operator-loop: 2c5d27655a848e5d86d4ef4da486dd7a662ecd1d
- agent/recursive-evaluation-bootstrap: ec2845ae7623f53ddba8d70fa2d138dda625c9e2
- main: d273b9be56a63566d9a2f684760cdd34ed0b7da2

## Active Blob inventory at starting HEAD
- Trip Zone audit: 4d40606d101cc58b197bc0c4bb993d7a53c1facc
- Session 187 record: 146fa0a1d9713c94e1342648caa28680931803f4
- Next prompt 187: 088005dab6148a8fa4ed824de4b94af4a37ec445

## Exact-head CI — SHA 0aa3c08771ed17965ea2a89602f941d91429bc6d
All three run records independently confirmed matching head_sha and completed SUCCESS:
- Push electronics-lab-ci 49675281402: SUCCESS; Jobs inspected once; 9/9 jobs.
- PR electronics-lab-ci 49675289564: SUCCESS; Jobs inspected once; 9/9 jobs.
- PR parser-prototype 49675289662: SUCCESS; Jobs inspected once; 1/1 job.
- Workflows 432348368 (.github/workflows/ci.yml) and 452304391 (.github/workflows/parser-prototype.yml) ACTIVE.
- Combined status: 0 contexts / empty statuses; separate from Actions.
- No polling.

## Official TI source refresh
- Product page https://www.ti.com/product/TMS320F280039C currently lists datasheet SPRSP61C Rev.C (Dec 7, 2023), silicon errata SPRZ496E Rev.E (Aug 20, 2026 product-folder listing; PDF revised Aug 2026), and TRM SPRUIW9C Rev.C. These are separate documents/revision sequences.
- Official datasheet PDF https://www.ti.com/lit/ds/symlink/tms320f280039c.pdf identifies SPRSP61C Rev.C and includes TMS320F280039C in supported devices.
- Official errata PDF https://www.ti.com/lit/er/sprz496e/sprz496e.pdf identifies SPRZ496E Rev.E / Silicon Revision 0 and explicitly supports TMS320F280039C.
- Errata Table 2-1 maps REVID address 0x5D000C, silicon revision code 0 / revision 0 to 0x0000 0000. Actual AEL MCU REVID is unavailable; do not assume silicon Rev.0.
- Rev.E lists three ePWM Rev.0 advisories: trip transition near blanking-window end can cause glitch; DCxEVTy.force async path with FRCSYNCSEL=1 can miss OST/CBC trip unless the documented latch fields/path conditions are met; blanking window does not filter first three cycles after start. Applicability is conditional on actual REVID and exact signal path.
- Audit Section 16 records the official-source findings and applicability limits. No technical inference beyond the explicit errata statements.

## Repository consistency
- Current CTRL-02 circuit design contract already marks fault-return electrical contract, gate-driver polarity/type, latch/clear/re-arm, blanking and propagation unresolved.
- Existing audit Section 15 already captures the three Rev.0 ePWM errata topics and keeps actual REVID / Digital Compare path conditional.
- Session 188 adds current product-folder document inventory, datasheet/errata revision separation, device support and REVID mapping; it does not close missing TRM semantics.

## Remaining gates
- Actual device REVID NOT VERIFIED; Rev.0 errata applicability to the physical MCU remains conditional.
- Exact Digital Compare force path and fields not selected.
- SPRUIW9C Rev.C §20.9 and Tables 20-75–20-81 body NOT READ / NOT SIGNED OFF.
- Trip arbitration/dominance, clear/reassert order, CBC+OST coexistence, interrupt order, CBC release, OST re-arm, safe PWM recovery, GPIO/X-BAR/Trip setup remain OPEN.
- ADC Chapter 16 OPEN / NOT SIGNED OFF; OPAx320 SBOM437G Rev.G BLOCKED / NOT RUN; shunt, AMC1300B GND1, AMC1311B divider, gate-driver and isolator gates remain open.
- No firmware, schematic, PCB, BOM, component or hardware changes. NO-CHARGE / NO STACK / NO POWER; no physical work, energization, motor drive, flashing or HIL.
- PR #3/#4 remain Open/Draft/Unmerged; no merge/rebase/force-push/delete.
