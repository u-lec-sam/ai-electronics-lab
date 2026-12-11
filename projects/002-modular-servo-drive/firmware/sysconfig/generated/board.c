/*
 * Copyright (c) 2020 Texas Instruments Incorporated - http://www.ti.com
 * All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions
 * are met:
 *
 * *  Redistributions of source code must retain the above copyright
 *    notice, this list of conditions and the following disclaimer.
 *
 * *  Redistributions in binary form must reproduce the above copyright
 *    notice, this list of conditions and the following disclaimer in the
 *    documentation and/or other materials provided with the distribution.
 *
 * *  Neither the name of Texas Instruments Incorporated nor the names of
 *    its contributors may be used to endorse or promote products derived
 *    from this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
 * AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO,
 * THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
 * PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR
 * CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
 * EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
 * PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS;
 * OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY,
 * WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR
 * OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE,
 * EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
 *
 */

#include "board.h"

//*****************************************************************************
//
// Board Configurations
// Initializes the rest of the modules.
// Call this function in your application if you wish to do all module
// initialization.
// If you wish to not use some of the initializations, instead of the
// Board_init use the individual Module_inits
//
//*****************************************************************************
void Board_init()
{
	EALLOW;

	PinMux_init();
	SYNC_init();
	EPWM_init();
	EQEP_init();
	GPIO_init();
	MCAN_SYSCFG_init();

	EDIS;
}

//*****************************************************************************
//
// PINMUX Configurations
//
//*****************************************************************************
void PinMux_init()
{
	//
	// PinMux for modules assigned to CPU1
	//

	//
	// EPWM1 -> aelEPWM1 Pinmux
	//
	GPIO_setPinConfig(aelEPWM1_EPWMA_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM1_EPWMA_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM1_EPWMA_GPIO, GPIO_QUAL_SYNC);

	GPIO_setPinConfig(aelEPWM1_EPWMB_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM1_EPWMB_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM1_EPWMB_GPIO, GPIO_QUAL_SYNC);

	//
	// EPWM2 -> aelEPWM2 Pinmux
	//
	GPIO_setPinConfig(aelEPWM2_EPWMA_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM2_EPWMA_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM2_EPWMA_GPIO, GPIO_QUAL_SYNC);

	GPIO_setPinConfig(aelEPWM2_EPWMB_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM2_EPWMB_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM2_EPWMB_GPIO, GPIO_QUAL_SYNC);

	//
	// EPWM3 -> aelEPWM3 Pinmux
	//
	GPIO_setPinConfig(aelEPWM3_EPWMA_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM3_EPWMA_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM3_EPWMA_GPIO, GPIO_QUAL_SYNC);

	GPIO_setPinConfig(aelEPWM3_EPWMB_PIN_CONFIG);
	GPIO_setPadConfig(aelEPWM3_EPWMB_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEPWM3_EPWMB_GPIO, GPIO_QUAL_SYNC);

	//
	// EQEP1 -> aelEQEP1 Pinmux
	//
	GPIO_setPinConfig(aelEQEP1_EQEPA_PIN_CONFIG);
	GPIO_setPadConfig(aelEQEP1_EQEPA_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEQEP1_EQEPA_GPIO, GPIO_QUAL_SYNC);

	GPIO_setPinConfig(aelEQEP1_EQEPB_PIN_CONFIG);
	GPIO_setPadConfig(aelEQEP1_EQEPB_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEQEP1_EQEPB_GPIO, GPIO_QUAL_SYNC);

	GPIO_setPinConfig(aelEQEP1_EQEPINDEX_PIN_CONFIG);
	GPIO_setPadConfig(aelEQEP1_EQEPINDEX_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelEQEP1_EQEPINDEX_GPIO, GPIO_QUAL_SYNC);

	// GPIO10 -> aelGateEnable Pinmux
	GPIO_setPinConfig(GPIO_10_GPIO10);
	// GPIO11 -> aelGateFaultB Pinmux
	GPIO_setPinConfig(GPIO_11_GPIO11);
	// GPIO12 -> aelGateFaultA Pinmux
	GPIO_setPinConfig(GPIO_12_GPIO12);
	// GPIO13 -> aelTripLatchClear Pinmux
	GPIO_setPinConfig(GPIO_13_GPIO13);
	//
	// MCAN -> aelMCAN Pinmux
	//
	GPIO_setPinConfig(aelMCAN_MCANRX_PIN_CONFIG);
	GPIO_setPadConfig(aelMCAN_MCANRX_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelMCAN_MCANRX_GPIO, GPIO_QUAL_ASYNC);

	GPIO_setPinConfig(aelMCAN_MCANTX_PIN_CONFIG);
	GPIO_setPadConfig(aelMCAN_MCANTX_GPIO, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelMCAN_MCANTX_GPIO, GPIO_QUAL_ASYNC);


}

//*****************************************************************************
//
// EPWM Configurations
//
//*****************************************************************************
void EPWM_init(){
    EPWM_setClockPrescaler(aelEPWM1_BASE, EPWM_CLOCK_DIVIDER_1, EPWM_HSCLOCK_DIVIDER_2);	
    EPWM_setTimeBasePeriod(aelEPWM1_BASE, 0);	
    EPWM_setTimeBaseCounter(aelEPWM1_BASE, 0);	
    EPWM_setTimeBaseCounterMode(aelEPWM1_BASE, EPWM_COUNTER_MODE_STOP_FREEZE);	
    EPWM_disablePhaseShiftLoad(aelEPWM1_BASE);	
    EPWM_setPhaseShift(aelEPWM1_BASE, 0);	
    EPWM_setCounterCompareValue(aelEPWM1_BASE, EPWM_COUNTER_COMPARE_A, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM1_BASE, EPWM_COUNTER_COMPARE_A, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_setCounterCompareValue(aelEPWM1_BASE, EPWM_COUNTER_COMPARE_B, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM1_BASE, EPWM_COUNTER_COMPARE_B, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM1_BASE, EPWM_ACTION_QUALIFIER_A);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM1_BASE, EPWM_ACTION_QUALIFIER_B);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM1_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_setRisingEdgeDelayCountShadowLoadMode(aelEPWM1_BASE, EPWM_RED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableRisingEdgeDelayCountShadowLoadMode(aelEPWM1_BASE);	
    EPWM_setFallingEdgeDelayCountShadowLoadMode(aelEPWM1_BASE, EPWM_FED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableFallingEdgeDelayCountShadowLoadMode(aelEPWM1_BASE);	
    EPWM_setDeadBandControlShadowLoadMode(aelEPWM1_BASE, EPWM_DB_LOAD_ON_CNTR_ZERO);	
    EPWM_disableDeadBandControlShadowLoadMode(aelEPWM1_BASE);	
    EPWM_setClockPrescaler(aelEPWM2_BASE, EPWM_CLOCK_DIVIDER_1, EPWM_HSCLOCK_DIVIDER_2);	
    EPWM_setTimeBasePeriod(aelEPWM2_BASE, 0);	
    EPWM_setTimeBaseCounter(aelEPWM2_BASE, 0);	
    EPWM_setTimeBaseCounterMode(aelEPWM2_BASE, EPWM_COUNTER_MODE_STOP_FREEZE);	
    EPWM_disablePhaseShiftLoad(aelEPWM2_BASE);	
    EPWM_setPhaseShift(aelEPWM2_BASE, 0);	
    EPWM_setCounterCompareValue(aelEPWM2_BASE, EPWM_COUNTER_COMPARE_A, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM2_BASE, EPWM_COUNTER_COMPARE_A, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_setCounterCompareValue(aelEPWM2_BASE, EPWM_COUNTER_COMPARE_B, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM2_BASE, EPWM_COUNTER_COMPARE_B, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM2_BASE, EPWM_ACTION_QUALIFIER_A);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM2_BASE, EPWM_ACTION_QUALIFIER_B);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM2_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_setRisingEdgeDelayCountShadowLoadMode(aelEPWM2_BASE, EPWM_RED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableRisingEdgeDelayCountShadowLoadMode(aelEPWM2_BASE);	
    EPWM_setFallingEdgeDelayCountShadowLoadMode(aelEPWM2_BASE, EPWM_FED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableFallingEdgeDelayCountShadowLoadMode(aelEPWM2_BASE);	
    EPWM_setDeadBandControlShadowLoadMode(aelEPWM2_BASE, EPWM_DB_LOAD_ON_CNTR_ZERO);	
    EPWM_disableDeadBandControlShadowLoadMode(aelEPWM2_BASE);	
    EPWM_setClockPrescaler(aelEPWM3_BASE, EPWM_CLOCK_DIVIDER_1, EPWM_HSCLOCK_DIVIDER_2);	
    EPWM_setTimeBasePeriod(aelEPWM3_BASE, 0);	
    EPWM_setTimeBaseCounter(aelEPWM3_BASE, 0);	
    EPWM_setTimeBaseCounterMode(aelEPWM3_BASE, EPWM_COUNTER_MODE_STOP_FREEZE);	
    EPWM_disablePhaseShiftLoad(aelEPWM3_BASE);	
    EPWM_setPhaseShift(aelEPWM3_BASE, 0);	
    EPWM_setCounterCompareValue(aelEPWM3_BASE, EPWM_COUNTER_COMPARE_A, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM3_BASE, EPWM_COUNTER_COMPARE_A, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_setCounterCompareValue(aelEPWM3_BASE, EPWM_COUNTER_COMPARE_B, 0);	
    EPWM_setCounterCompareShadowLoadMode(aelEPWM3_BASE, EPWM_COUNTER_COMPARE_B, EPWM_COMP_LOAD_ON_CNTR_ZERO);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM3_BASE, EPWM_ACTION_QUALIFIER_A);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_A, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_disableActionQualifierShadowLoadMode(aelEPWM3_BASE, EPWM_ACTION_QUALIFIER_B);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_ZERO);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_PERIOD);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPA);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_UP_CMPB);	
    EPWM_setActionQualifierAction(aelEPWM3_BASE, EPWM_AQ_OUTPUT_B, EPWM_AQ_OUTPUT_NO_CHANGE, EPWM_AQ_OUTPUT_ON_TIMEBASE_DOWN_CMPB);	
    EPWM_setRisingEdgeDelayCountShadowLoadMode(aelEPWM3_BASE, EPWM_RED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableRisingEdgeDelayCountShadowLoadMode(aelEPWM3_BASE);	
    EPWM_setFallingEdgeDelayCountShadowLoadMode(aelEPWM3_BASE, EPWM_FED_LOAD_ON_CNTR_ZERO);	
    EPWM_disableFallingEdgeDelayCountShadowLoadMode(aelEPWM3_BASE);	
    EPWM_setDeadBandControlShadowLoadMode(aelEPWM3_BASE, EPWM_DB_LOAD_ON_CNTR_ZERO);	
    EPWM_disableDeadBandControlShadowLoadMode(aelEPWM3_BASE);	
}

//*****************************************************************************
//
// EQEP Configurations
//
//*****************************************************************************
void EQEP_init(){
	aelEQEP1_init();
}

void aelEQEP1_init(){
	EQEP_SourceSelect source_aelEQEP1 =
	{
		EQEP_SOURCE_DEVICE_PIN, 		// eQEPA source
		EQEP_SOURCE_DEVICE_PIN,		// eQEPB source
		EQEP_SOURCE_DEVICE_PIN,  	// eQEP Index source
	};
	//
	// Selects the source for eQEPA/B/I signals
	//
	EQEP_selectSource(aelEQEP1_BASE, source_aelEQEP1);
	//
	// Set the strobe input source of the eQEP module.
	//
	EQEP_setStrobeSource(aelEQEP1_BASE,EQEP_STROBE_FROM_GPIO);
	//
	// Sets the polarity of the eQEP module's input signals.
	//
	EQEP_setInputPolarity(aelEQEP1_BASE,false,false,false,false);
	//
	// Configures eQEP module's quadrature decoder unit.
	//
	EQEP_setDecoderConfig(aelEQEP1_BASE, (EQEP_CONFIG_QUADRATURE | EQEP_CONFIG_2X_RESOLUTION | EQEP_CONFIG_NO_SWAP | EQEP_CONFIG_IGATE_DISABLE));
	//
	// Set the emulation mode of the eQEP module.
	//
	EQEP_setEmulationMode(aelEQEP1_BASE,EQEP_EMULATIONMODE_STOPIMMEDIATELY);
	//
	// Configures eQEP module position counter unit.
	//
	EQEP_setPositionCounterConfig(aelEQEP1_BASE,EQEP_POSITION_RESET_IDX,0U);
	//
	// Sets the current encoder position.
	//
	EQEP_setPosition(aelEQEP1_BASE,0U);
	//
	// Disables the eQEP module unit timer.
	//
	EQEP_disableUnitTimer(aelEQEP1_BASE);
	//
	// Disables the eQEP module watchdog timer.
	//
	EQEP_disableWatchdog(aelEQEP1_BASE);
	//
	// Configures the quadrature modes in which the position count can be latched.
	//
	EQEP_setLatchMode(aelEQEP1_BASE,(EQEP_LATCH_CNT_READ_BY_CPU|EQEP_LATCH_RISING_STROBE|EQEP_LATCH_RISING_INDEX));
	//
	// Set the quadrature mode adapter (QMA) module mode.
	//
	EQEP_setQMAModuleMode(aelEQEP1_BASE,EQEP_QMA_MODE_BYPASS);
	//
	// Disable Direction Change During Index
	//
	EQEP_disableDirectionChangeDuringIndex(aelEQEP1_BASE);
	//
	// Configures the mode in which the position counter is initialized.
	//
	EQEP_setPositionInitMode(aelEQEP1_BASE,(EQEP_INIT_DO_NOTHING));
	//
	// Sets the software initialization of the encoder position counter.
	//
	EQEP_setSWPositionInit(aelEQEP1_BASE,false);
	//
	// Sets the init value for the encoder position counter.
	//
	EQEP_setInitialPosition(aelEQEP1_BASE,0U);
	//
	// Disables the eQEP module.
	//
	EQEP_disableModule(aelEQEP1_BASE);
}

//*****************************************************************************
//
// GPIO Configurations
//
//*****************************************************************************
void GPIO_init(){
	aelGateEnable_init();
	aelGateFaultB_init();
	aelGateFaultA_init();
	aelTripLatchClear_init();
}

void aelGateEnable_init(){
	GPIO_writePin(aelGateEnable, 0);
	GPIO_setPadConfig(aelGateEnable, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelGateEnable, GPIO_QUAL_SYNC);
	GPIO_setDirectionMode(aelGateEnable, GPIO_DIR_MODE_OUT);
	GPIO_setControllerCore(aelGateEnable, GPIO_CORE_CPU1);
}
void aelGateFaultB_init(){
	GPIO_setPadConfig(aelGateFaultB, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelGateFaultB, GPIO_QUAL_SYNC);
	GPIO_setDirectionMode(aelGateFaultB, GPIO_DIR_MODE_IN);
	GPIO_setControllerCore(aelGateFaultB, GPIO_CORE_CPU1);
}
void aelGateFaultA_init(){
	GPIO_setPadConfig(aelGateFaultA, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelGateFaultA, GPIO_QUAL_SYNC);
	GPIO_setDirectionMode(aelGateFaultA, GPIO_DIR_MODE_IN);
	GPIO_setControllerCore(aelGateFaultA, GPIO_CORE_CPU1);
}
void aelTripLatchClear_init(){
	GPIO_writePin(aelTripLatchClear, 0);
	GPIO_setPadConfig(aelTripLatchClear, GPIO_PIN_TYPE_STD);
	GPIO_setQualificationMode(aelTripLatchClear, GPIO_QUAL_SYNC);
	GPIO_setDirectionMode(aelTripLatchClear, GPIO_DIR_MODE_OUT);
	GPIO_setControllerCore(aelTripLatchClear, GPIO_CORE_CPU1);
}

//*****************************************************************************
//
// MCAN Configurations
//
//*****************************************************************************
void MCAN_SYSCFG_init(){
    aelMCAN_init();
}

void aelMCAN_init(){
    MCAN_RevisionId revid_aelMCAN;
    MCAN_InitParams initParams_aelMCAN;
    MCAN_MsgRAMConfigParams    msgRAMConfigParams_aelMCAN;
    MCAN_BitTimingParams       bitTimes_aelMCAN;
    //
    // Initialize MCAN Init parameters.
    //
    initParams_aelMCAN.fdMode            = true;
    initParams_aelMCAN.brsEnable         = true;
    initParams_aelMCAN.txpEnable         = false;
    initParams_aelMCAN.efbi              = false;
    initParams_aelMCAN.pxhddisable       = false;
    initParams_aelMCAN.darEnable         = false;
    initParams_aelMCAN.wkupReqEnable     = false;
    initParams_aelMCAN.autoWkupEnable    = false;
    initParams_aelMCAN.emulationEnable   = false;
    initParams_aelMCAN.tdcEnable         = false;
    initParams_aelMCAN.wdcPreload        = 255;
    //
    // Transmitter Delay Compensation parameters.
    //
    initParams_aelMCAN.tdcConfig.tdcf    = 10;
    initParams_aelMCAN.tdcConfig.tdco    = 6;
    //
    // Initialize Message RAM Sections Configuration Parameters.
    //
    msgRAMConfigParams_aelMCAN.flssa                = aelMCAN_MCAN_STD_ID_FILT_START_ADDR;
    //
    // Standard ID Filter List Start Address.
    //
    msgRAMConfigParams_aelMCAN.lss                  = aelMCAN_MCAN_STD_ID_FILTER_NUM;
    //
    // List Size: Standard ID.
    //
    msgRAMConfigParams_aelMCAN.flesa                = aelMCAN_MCAN_EXT_ID_FILT_START_ADDR;
    //
    // Extended ID Filter List Start Address.
    //
    msgRAMConfigParams_aelMCAN.lse                  = aelMCAN_MCAN_EXT_ID_FILTER_NUM;
    //
    // List Size: Extended ID.
    //
    msgRAMConfigParams_aelMCAN.txStartAddr          = aelMCAN_MCAN_TX_BUFF_START_ADDR;
    //
    // Tx Buffers Start Address.
    //
    msgRAMConfigParams_aelMCAN.txBufNum             = aelMCAN_MCAN_TX_BUFF_SIZE;
    //
    // Number of Dedicated Transmit Buffers.
    //
    msgRAMConfigParams_aelMCAN.txFIFOSize           = 10;
    msgRAMConfigParams_aelMCAN.txBufMode            = 0;
    msgRAMConfigParams_aelMCAN.txBufElemSize        = 7;
    //
    // Tx Buffer Element Size.
    //
    msgRAMConfigParams_aelMCAN.txEventFIFOStartAddr = aelMCAN_MCAN_TX_EVENT_START_ADDR;
    //
    // Tx Event FIFO Start Address.
    //
    msgRAMConfigParams_aelMCAN.txEventFIFOSize      = aelMCAN_MCAN_TX_EVENT_SIZE;
    //
    // Event FIFO Size.
    //
    msgRAMConfigParams_aelMCAN.txEventFIFOWaterMark = 3;
    //
    // Level for Tx Event FIFO watermark interrupt.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO0startAddr     = aelMCAN_MCAN_FIFO_0_START_ADDR;
    //
    // Rx FIFO0 Start Address.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO0size          = aelMCAN_MCAN_FIFO_0_NUM;
    //
    // Number of Rx FIFO elements.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO0waterMark     = 3; // Rx FIFO0 Watermark.
    msgRAMConfigParams_aelMCAN.rxFIFO0OpMode        = 0;
    msgRAMConfigParams_aelMCAN.rxFIFO1startAddr     = aelMCAN_MCAN_FIFO_1_START_ADDR;
    //
    // Rx FIFO1 Start Address.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO1size          = aelMCAN_MCAN_FIFO_1_NUM;
    //
    // Number of Rx FIFO elements.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO1waterMark     = 3; // Level for Rx FIFO 1
                                                  // watermark interrupt.
    msgRAMConfigParams_aelMCAN.rxFIFO1OpMode        = 0; // FIFO blocking mode.
    msgRAMConfigParams_aelMCAN.rxBufStartAddr       = aelMCAN_MCAN_RX_BUFF_START_ADDR;
    //
    // Rx Buffer Start Address.
    //
    msgRAMConfigParams_aelMCAN.rxBufElemSize        = 7;
    //
    // Rx Buffer Element Size.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO0ElemSize      = 7;
    //
    // Rx FIFO0 Element Size.
    //
    msgRAMConfigParams_aelMCAN.rxFIFO1ElemSize      = 7;
    //
    // Rx FIFO1 Element Size.
    //
    //
    // Initialize bit timings.
    //
    bitTimes_aelMCAN.nomRatePrescalar   = 7; // Nominal Baud Rate Pre-scaler.
    bitTimes_aelMCAN.nomTimeSeg1        = 4; // Nominal Time segment before sample point.
    bitTimes_aelMCAN.nomTimeSeg2        = 3; // Nominal Time segment after sample point.
    bitTimes_aelMCAN.nomSynchJumpWidth  = 3; // Nominal (Re)Synchronization Jump Width Range.
    bitTimes_aelMCAN.dataRatePrescalar  = 3; // Data Baud Rate Pre-scaler.
    bitTimes_aelMCAN.dataTimeSeg1       = 4; // Data Time segment before sample point.
    bitTimes_aelMCAN.dataTimeSeg2       = 3; // Data Time segment after sample point.
    bitTimes_aelMCAN.dataSynchJumpWidth = 3; // Data (Re)Synchronization Jump Width.
    //
    // Get MCANSS Revision ID.
    //
    MCAN_getRevisionId(aelMCAN_BASE, &revid_aelMCAN);
    //
    // Wait for Memory initialization to be completed.
    //
    while(0 == MCAN_isMemInitDone(aelMCAN_BASE));
    //
    // Put MCAN in SW initialization mode.
    //
    MCAN_setOpMode(aelMCAN_BASE, MCAN_OPERATION_MODE_SW_INIT);
    //
    // Wait till MCAN is not initialized.
    //
    while (MCAN_OPERATION_MODE_SW_INIT != MCAN_getOpMode(aelMCAN_BASE));
    //
    // Initialize MCAN module.
    //
    MCAN_init(aelMCAN_BASE, &initParams_aelMCAN);
    //
    // Configure Bit timings.
    //
    MCAN_setBitTime(aelMCAN_BASE, &bitTimes_aelMCAN);
    //
    // Configure Message RAM Sections
    //
    MCAN_msgRAMConfig(aelMCAN_BASE, &msgRAMConfigParams_aelMCAN);
    //
    // Internal loopback mode
    //
    MCAN_lpbkModeEnable(aelMCAN_BASE, MCAN_LPBK_MODE_EXTERNAL, true);
    //
    // Take MCAN out of the SW initialization mode
    //
    MCAN_setOpMode(aelMCAN_BASE, MCAN_OPERATION_MODE_NORMAL);
    while (MCAN_OPERATION_MODE_NORMAL != MCAN_getOpMode(aelMCAN_BASE));
}

//*****************************************************************************
//
// SYNC Scheme Configurations
//
//*****************************************************************************
void SYNC_init(){
	SysCtl_setSyncOutputConfig(SYSCTL_SYNC_OUT_SRC_EPWM1SYNCOUT);
	//
	// SOCA
	//
	SysCtl_enableExtADCSOCSource(0);
	//
	// SOCB
	//
	SysCtl_enableExtADCSOCSource(0);
}
