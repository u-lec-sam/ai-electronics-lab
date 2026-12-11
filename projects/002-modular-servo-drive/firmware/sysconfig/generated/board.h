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

#ifndef BOARD_H
#define BOARD_H

//*****************************************************************************
//
// If building with a C++ compiler, make all of the definitions in this header
// have a C binding.
//
//*****************************************************************************
#ifdef __cplusplus
extern "C"
{
#endif

//
// Included Files
//

#include "driverlib.h"
#include "device.h"

//*****************************************************************************
//
// PinMux Configurations
//
//*****************************************************************************

//
// EPWM1 -> aelEPWM1 Pinmux
//
//
// EPWM1_A - GPIO Settings
//
#define GPIO_PIN_EPWM1_A 0
#define aelEPWM1_EPWMA_GPIO 0
#define aelEPWM1_EPWMA_PIN_CONFIG GPIO_0_EPWM1_A
//
// EPWM1_B - GPIO Settings
//
#define GPIO_PIN_EPWM1_B 1
#define aelEPWM1_EPWMB_GPIO 1
#define aelEPWM1_EPWMB_PIN_CONFIG GPIO_1_EPWM1_B

//
// EPWM2 -> aelEPWM2 Pinmux
//
//
// EPWM2_A - GPIO Settings
//
#define GPIO_PIN_EPWM2_A 2
#define aelEPWM2_EPWMA_GPIO 2
#define aelEPWM2_EPWMA_PIN_CONFIG GPIO_2_EPWM2_A
//
// EPWM2_B - GPIO Settings
//
#define GPIO_PIN_EPWM2_B 3
#define aelEPWM2_EPWMB_GPIO 3
#define aelEPWM2_EPWMB_PIN_CONFIG GPIO_3_EPWM2_B

//
// EPWM3 -> aelEPWM3 Pinmux
//
//
// EPWM3_A - GPIO Settings
//
#define GPIO_PIN_EPWM3_A 4
#define aelEPWM3_EPWMA_GPIO 4
#define aelEPWM3_EPWMA_PIN_CONFIG GPIO_4_EPWM3_A
//
// EPWM3_B - GPIO Settings
//
#define GPIO_PIN_EPWM3_B 5
#define aelEPWM3_EPWMB_GPIO 5
#define aelEPWM3_EPWMB_PIN_CONFIG GPIO_5_EPWM3_B

//
// EQEP1 -> aelEQEP1 Pinmux
//
//
// EQEP1_A - GPIO Settings
//
#define GPIO_PIN_EQEP1_A 6
#define aelEQEP1_EQEPA_GPIO 6
#define aelEQEP1_EQEPA_PIN_CONFIG GPIO_6_EQEP1_A
//
// EQEP1_B - GPIO Settings
//
#define GPIO_PIN_EQEP1_B 7
#define aelEQEP1_EQEPB_GPIO 7
#define aelEQEP1_EQEPB_PIN_CONFIG GPIO_7_EQEP1_B
//
// EQEP1_INDEX - GPIO Settings
//
#define GPIO_PIN_EQEP1_INDEX 9
#define aelEQEP1_EQEPINDEX_GPIO 9
#define aelEQEP1_EQEPINDEX_PIN_CONFIG GPIO_9_EQEP1_INDEX
//
// GPIO10 - GPIO Settings
//
#define aelGateEnable_GPIO_PIN_CONFIG GPIO_10_GPIO10
//
// GPIO11 - GPIO Settings
//
#define aelGateFaultB_GPIO_PIN_CONFIG GPIO_11_GPIO11
//
// GPIO12 - GPIO Settings
//
#define aelGateFaultA_GPIO_PIN_CONFIG GPIO_12_GPIO12
//
// GPIO13 - GPIO Settings
//
#define aelTripLatchClear_GPIO_PIN_CONFIG GPIO_13_GPIO13

//
// MCAN -> aelMCAN Pinmux
//
//
// MCAN_RX - GPIO Settings
//
#define GPIO_PIN_MCAN_RX 61
#define aelMCAN_MCANRX_GPIO 61
#define aelMCAN_MCANRX_PIN_CONFIG GPIO_61_MCAN_RX
//
// MCAN_TX - GPIO Settings
//
#define GPIO_PIN_MCAN_TX 60
#define aelMCAN_MCANTX_GPIO 60
#define aelMCAN_MCANTX_PIN_CONFIG GPIO_60_MCAN_TX

//*****************************************************************************
//
// EPWM Configurations
//
//*****************************************************************************
#define aelEPWM1_BASE EPWM1_BASE
#define aelEPWM1_TBPRD 0
#define aelEPWM1_COUNTER_MODE EPWM_COUNTER_MODE_STOP_FREEZE
#define aelEPWM1_TBPHS 0
#define aelEPWM1_CMPA 0
#define aelEPWM1_CMPB 0
#define aelEPWM1_CMPC 0
#define aelEPWM1_CMPD 0
#define aelEPWM1_DBRED 0
#define aelEPWM1_DBFED 0
#define aelEPWM1_TZA_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM1_TZB_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM1_INTERRUPT_SOURCE EPWM_INT_TBCTR_DISABLED
#define aelEPWM2_BASE EPWM2_BASE
#define aelEPWM2_TBPRD 0
#define aelEPWM2_COUNTER_MODE EPWM_COUNTER_MODE_STOP_FREEZE
#define aelEPWM2_TBPHS 0
#define aelEPWM2_CMPA 0
#define aelEPWM2_CMPB 0
#define aelEPWM2_CMPC 0
#define aelEPWM2_CMPD 0
#define aelEPWM2_DBRED 0
#define aelEPWM2_DBFED 0
#define aelEPWM2_TZA_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM2_TZB_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM2_INTERRUPT_SOURCE EPWM_INT_TBCTR_DISABLED
#define aelEPWM3_BASE EPWM3_BASE
#define aelEPWM3_TBPRD 0
#define aelEPWM3_COUNTER_MODE EPWM_COUNTER_MODE_STOP_FREEZE
#define aelEPWM3_TBPHS 0
#define aelEPWM3_CMPA 0
#define aelEPWM3_CMPB 0
#define aelEPWM3_CMPC 0
#define aelEPWM3_CMPD 0
#define aelEPWM3_DBRED 0
#define aelEPWM3_DBFED 0
#define aelEPWM3_TZA_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM3_TZB_ACTION EPWM_TZ_ACTION_HIGH_Z
#define aelEPWM3_INTERRUPT_SOURCE EPWM_INT_TBCTR_DISABLED

//*****************************************************************************
//
// EQEP Configurations
//
//*****************************************************************************
#define aelEQEP1_BASE EQEP1_BASE
void aelEQEP1_init();

//*****************************************************************************
//
// GPIO Configurations
//
//*****************************************************************************
#define aelGateEnable 10
void aelGateEnable_init();
#define aelGateFaultB 11
void aelGateFaultB_init();
#define aelGateFaultA 12
void aelGateFaultA_init();
#define aelTripLatchClear 13
void aelTripLatchClear_init();

//*****************************************************************************
//
// MCAN Configurations
//
//*****************************************************************************
#define aelMCAN_BASE MCANA_DRIVER_BASE
//
// Defines
//
#define aelMCAN_MCAN_STD_ID_FILTER_NUM          (1)
#define aelMCAN_MCAN_EXT_ID_FILTER_NUM          (1)
#define aelMCAN_MCAN_FIFO_0_NUM                 (10)
#define aelMCAN_MCAN_FIFO_1_NUM                 (10)
#define aelMCAN_MCAN_TX_BUFF_SIZE               (10)
#define aelMCAN_MCAN_TX_EVENT_SIZE              (10)

#define aelMCAN_MCAN_STD_ID_FILT_START_ADDR     (0)
#define aelMCAN_MCAN_EXT_ID_FILT_START_ADDR     (4)
#define aelMCAN_MCAN_FIFO_0_START_ADDR          (12)
#define aelMCAN_MCAN_FIFO_1_START_ADDR          (732)
#define aelMCAN_MCAN_RX_BUFF_START_ADDR         (1452)
#define aelMCAN_MCAN_TX_BUFF_START_ADDR         (2172)
#define aelMCAN_MCAN_TX_EVENT_START_ADDR        (3612)

void aelMCAN_init();

//*****************************************************************************
//
// SYNC Scheme Configurations
//
//*****************************************************************************

//*****************************************************************************
//
// Board Configurations
//
//*****************************************************************************
void	Board_init();
void	EPWM_init();
void	EQEP_init();
void	GPIO_init();
void	MCAN_SYSCFG_init();
void	SYNC_init();
void	PinMux_init();

//*****************************************************************************
//
// Mark the end of the C bindings section for C++ compilers.
//
//*****************************************************************************
#ifdef __cplusplus
}
#endif

#endif  // end of BOARD_H definition
