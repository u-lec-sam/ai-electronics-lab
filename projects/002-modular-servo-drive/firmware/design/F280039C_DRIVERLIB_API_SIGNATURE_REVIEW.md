# F280039C DriverLib API Signature Review

**Review date:** 2026-12-03  
**Target:** TMS320F280039C / F28003x  
**SysConfig run #7 metadata:** C2000Ware 26.02.00.00; TI SysConfig CLI 1.29.1.4896  
**Status:** API surface reviewed; target adapter not yet implemented or compiled.  
**Safety boundary:** NO STACK / NO POWER.

## 1. Source/version boundary

The run #7 generation record identifies public C2000Ware 26.02.00.00 metadata and SysConfig CLI 1.29.1.4896. TI's 26.02.00.00.LTS release notes list F28003x DriverLib 26.02.00.00.

The current TI F28003x online DriverLib API Guide was reviewed for API signatures and semantics. The public TI TexasInstruments/c2000ware-core-sdk header sources were also inspected:
- driverlib/f28003x/driverlib/epwm.h, Git blob 267464bed0e969d639e71d0792d80c22ed424c5f
- driverlib/f28003x/driverlib/mcan.h, Git blob 05bc1102c3cef611a956ec4fc4c47de01f82697d

**Important limitation:** the public GitHub SDK repository README identifies its current main snapshot as C2000Ware 26.00.00.00.STS, not the run #7 26.02.00.00.LTS package. These vendor headers corroborate the exact C prototypes below, but do not by themselves prove byte-for-byte identity with the 26.02 installed package. The 26.02 release notes confirm the package component version, but the exact installed 26.02 header files are not yet present in this repository. Therefore a target compile against the pinned 26.02 package remains mandatory before claiming the adapter is version-verified.

## 2. ePWM API signatures checked

The F28003x DriverLib header declarations are:

    void EPWM_enableTripZoneSignals(uint32_t base, uint16_t tzSignal);
    void EPWM_setTripZoneAction(uint32_t base,
                                EPWM_TripZoneEvent tzEvent,
                                EPWM_TripZoneAction tzAction);
    void EPWM_forceTripZoneEvent(uint32_t base, uint16_t tzForceEvent);
    void EPWM_clearTripZoneFlag(uint32_t base, uint16_t tzFlags);

Relevant semantics:
- Software one-shot trip request uses EPWM_forceTripZoneEvent(base, EPWM_TZ_FORCE_EVENT_OST); the call returns void.
- EPWM_setTripZoneAction programs the TZA/TZB action and returns void. The action cannot be chosen until the selected gate-driver truth table establishes the actual safe input state. LOW is not assumed to mean OFF.
- EPWM_enableTripZoneSignals enables selected TZ signal sources. It does not by itself establish the GPIO/XBAR input route or prove that the signal reaches all three ePWM modules.
- EPWM_clearTripZoneFlag clears selected flags and returns void; the application must read back status and keep external gate disable asserted throughout clear.
- The software OST force can be applied to each of EPWM1/2/3, but final action, TZ source, asynchronous qualification and physical route remain TBD.

## 3. MCAN API signatures checked

The F28003x DriverLib header declarations are:

    uint32_t MCAN_isMemInitDone(uint32_t baseAddr);
    void MCAN_setOpMode(uint32_t baseAddr, uint32_t mode);
    uint32_t MCAN_getOpMode(uint32_t baseAddr);
    int32_t MCAN_init(uint32_t baseAddr, const MCAN_InitParams *initParams);
    int32_t MCAN_config(uint32_t baseAddr, const MCAN_ConfigParams *configParams);
    int32_t MCAN_setBitTime(uint32_t baseAddr,
                            const MCAN_BitTimingParams *configParams);
    int32_t MCAN_msgRAMConfig(uint32_t baseAddr,
                              const MCAN_MsgRAMConfigParams *msgRAMConfigParams);
    uint32_t MCAN_isFDOpEnable(uint32_t baseAddr);
    void MCAN_lpbkModeEnable(uint32_t baseAddr,
                             uint32_t lpbkMode,
                             uint32_t enable);

Relevant semantics:
- MCAN_InitParams contains fdMode and brsEnable; these are not members of MCAN_ConfigParams. Safe initialization must explicitly set both to zero before MCAN_init.
- MCAN_isFDOpEnable provides an FD readback check.
- MCAN_lpbkModeEnable returns void and may be called only while MCAN is in Software Initialization mode. Both internal and external loopback should remain disabled in the production profile; external loopback affects bus state.
- MCAN_setOpMode returns void; every mode transition must be followed by a bounded poll of MCAN_getOpMode.
- MCAN_isMemInitDone must be polled with a bounded deadline.
- The status-returning initialization/configuration APIs return int32_t; the application adapter must check each result rather than discarding it.
- No nominal/data bit timing is approved. Do not copy the generated 7/4/3/3 and 3/4/3/3 values into product configuration without the MCAN clock, transceiver, network rate and sample-point contract.

## 4. Startup-order finding: do not call generated Board_init() as-is

The immutable run #7 board.c defines:

    void Board_init(void)
    {
        PinMux_init();
        SYNC_init();
        EPWM_init();
        EQEP_init();
        GPIO_init();
        MCAN_SYSCFG_init();
    }

The generated MCAN_SYSCFG_init() calls aelMCAN_init(), which:
1. sets initParams_aelMCAN.fdMode = true and brsEnable = true;
2. configures the generated message RAM and timing fields;
3. contains unbounded waits for memory initialization and mode transitions;
4. enables MCAN_LPBK_MODE_EXTERNAL;
5. enters NORMAL mode.

Therefore, an application must not call the generated Board_init() and assume it can correct MCAN after the fact. A future application-owned startup orchestrator must:
- first assert a physically verified independent gate-disable path before pinmux or peripheral initialization;
- call only the required generated init functions while outputs remain inhibited, deliberately bypassing generated MCAN_SYSCFG_init();
- run an application-owned MCAN safe-park/init path with FD/BRS/external loopback disabled and bounded waits;
- leave MCAN in SW_INIT until the approved bus clock, transceiver and nominal bit-rate contract exists;
- keep ePWM OST asserted and avoid TZA/TZB configuration until the actual gate-driver truth table and circuit are signed off.

This orchestrator is not implemented yet. The external default-OFF circuit, gate-driver MPN/truth table, ePWM action and TZ route remain unresolved. The current portable safety core is policy-only and must not be described as a complete F280039C hardware adapter.

## 5. Verification results and limits

- Exact run #7 generated files remain unchanged; current Git blob IDs match the recorded artifact objects.
- A fresh direct comparison of the committed package pin CSV and generated SysConfig pinmux normalized alternate-name separators and ignored empty trailing CSV rows. All 100 package-pin name sets matched, and all 15 peripheral owner/mode allocations matched. This was a direct committed-data comparison, not execution of the repository Python validator.
- The strict Python pinmux validator and the corrected KiCad exported-netlist validator remain CI execution gates.
- The strict-C99 host test runner has been added, but this review does not claim it passed. Push #2083 / run 47056644939 and PR #2084 / run 47056653124 were IN_PROGRESS at the one-time exact-SHA lookup; no polling was performed.
- No target compile, flash, physical assembly, energization, motor drive or HIL was performed.

## 6. References

1. TI C2000Ware 26.02.00.00.LTS release notes: https://software-dl.ti.com/C2000/c2000_apps_public_sw/c2000ware/26_02_00_00/release_notes.html
2. TI F28003x ePWM DriverLib API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/epwm.html
3. TI F28003x MCAN DriverLib API: https://software-dl.ti.com/C2000/docs/C2000_driverlib_api_guide/f28003x/build/html/modules/mcan.html
4. TI C2000Ware core SDK source: https://github.com/TexasInstruments/c2000ware-core-sdk

**NO STACK / NO POWER.**