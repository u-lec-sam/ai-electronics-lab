# F280039C PZ native KiCad checkpoint — 2026-11-29

**Preliminary capture only. NO STACK / NO POWER. Not for fabrication.**

The custom symbol has 100 pin numbers generated from the repository pin-map CSV. The provisional footprint has 100 pads at 0.50 mm pitch. Its 1.50 × 0.30 mm pad dimensions are placeholders, not a TI-approved recommended land pattern. The schematic places U1 but does not yet wire power/reset/boot/JTAG or external I/O. The PCB begins placement with U1 only and has no nets or copper routing.

TI SPRSP61C Rev. C §5.1 Figure 5-1 confirms 100-pin PZ top-view numbering; its package table gives 16 × 16 mm nominal envelope and 14 × 14 mm body. TI mechanical drawing PZ (S-PQFP-G100), 4040149/B, gives 0.50 mm pitch, lead width 0.17–0.27 mm, lead length 0.45–0.75 mm, body 13.80–14.20 mm and overall span 15.80–16.20 mm. This is a package outline, not a recommended PCB land pattern. Final land geometry requires IPC-7351 land-pattern goals, assembly process capability and current supplier drawing review.

Candidate pin muxes: ePWM1A/B GPIO0/1 PZ79/78; ePWM2A/B GPIO2/3 PZ77/76; ePWM3A/B GPIO4/5 PZ75/89; ADCINA0/B0/C0 PZ23/41/20; ADCINA1/A2 PZ22/17; eQEP1 A/B/INDEX GPIO20/21/23 PZ48/49/81; MCAN_TX/RX GPIO50/51 PZ9/10; JTAG TCK/TMS/TDI/TDO PZ60/62/63/61. Verify exact C2000Ware/SysConfig, silicon revision/errata and board resource conflicts.

Connector contracts remain TBD: PWM/fault logic levels, polarity, fail-safe state, timing and isolation; ADC range/source impedance/bandwidth/protection/reference; encoder electrical standard/supply/common-mode/termination/frequency/cable; MCAN transceiver/VIO/bitrate/termination/common-mode; JTAG header/target reference/adapter/isolation; external 3.3-V source tolerance/current/sequencing/isolation. No voltage or isolation is guessed.

Next: wire every VDDIO/VDD/VSS/VDDA/VSSA/VREF pin, decoupling, VREGENZ, XRSn supervisor/filter, boot straps and JTAG/cJTAG; then add connector circuits and route after interface contracts and stack-up are approved.


## 2026-11-30 electrical/mux/errata update

- Added 100-row pin electrical audit CSV based on SPRSP61C Rev. C Tables 5-1, 5-4 and 5-5.
- Corrected eQEP1 A/B/INDEX to GPIO6/7/9 PZ97/84/90 mux 5. Selected MCAN GPIO60/61 PZ44/91 mux 3.
- GPIO50/51 PZ9/10 are valid MCAN mux5 but overlap eQEP1 A/B mux1; they cannot be assigned to both simultaneously. Earlier GPIO20/21/23 eQEP candidate withdrawn.
- Added power/reset/boot/debug design basis and explicit connector contracts. No circuits have yet been wired in native schematic; no board nets/copper.
- SPRZ496E Rev. E (2026-08) silicon revision 0 advisories tracked: BOR/XRSn, CMPSS/AGPIO/ADC, ePWM trip/blanking, eQEP index/direction and MCAN same-ID Tx order.
- cJTAG is supported with TMS/TCK; TDI/TDO can be repurposed as GPIO in cJTAG.
