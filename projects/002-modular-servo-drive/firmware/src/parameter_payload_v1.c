#include "parameter_payload_v1.h"

#include <limits.h>
#include <string.h>

enum {
    OFF_VALID_MASK = 0,
    OFF_POLE_PAIRS = 4,
    OFF_ENCODER_COUNTS = 6,
    OFF_RS = 10,
    OFF_LD = 14,
    OFF_LQ = 18,
    OFF_PSI_F = 22,
    OFF_KT = 26,
    OFF_J = 30,
    OFF_B = 38,
    OFF_TC = 42,
    OFF_TL = 46,
    OFF_PHASE_CURRENT = 50,
    OFF_SPEED_LIMIT = 54,
    OFF_REFERENCE_TEMP = 58
};

static uint16_t get_u16_le(const uint8_t *p)
{
    return (uint16_t)((uint16_t)p[0] | ((uint16_t)p[1] << 8));
}

static uint32_t get_u32_le(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

static uint64_t get_u64_le(const uint8_t *p)
{
    return (uint64_t)get_u32_le(p) |
           ((uint64_t)get_u32_le(&p[4]) << 32);
}

static int32_t get_i32_le(const uint8_t *p)
{
    uint32_t value = get_u32_le(p);
    if (value <= (uint32_t)INT32_MAX) {
        return (int32_t)value;
    }
    return (int32_t)(-1 - (int32_t)(UINT32_MAX - value));
}

static void put_u16_le(uint8_t *p, uint16_t value)
{
    p[0] = (uint8_t)value;
    p[1] = (uint8_t)(value >> 8);
}

static void put_u32_le(uint8_t *p, uint32_t value)
{
    p[0] = (uint8_t)value;
    p[1] = (uint8_t)(value >> 8);
    p[2] = (uint8_t)(value >> 16);
    p[3] = (uint8_t)(value >> 24);
}

static void put_u64_le(uint8_t *p, uint64_t value)
{
    put_u32_le(p, (uint32_t)value);
    put_u32_le(&p[4], (uint32_t)(value >> 32));
}

static void put_i32_le(uint8_t *p, int32_t value)
{
    put_u32_le(p, (uint32_t)value);
}

static int field_is_set(uint32_t mask, uint32_t bit)
{
    return (mask & bit) != 0u;
}

ael_param_v1_status_t ael_param_v1_validate(
    const ael_param_payload_v1_t *p)
{
    if (p == NULL) {
        return AEL_PARAM_V1_ERR_ARGUMENT;
    }
    if ((p->valid_mask & ~AEL_PARAM_V1_VALID_MASK) != 0u) {
        return AEL_PARAM_V1_ERR_MASK;
    }

#define REQUIRE_ZERO_WHEN_UNSET(bit, field) \
    do { if (!field_is_set(p->valid_mask, (bit)) && (p->field) != 0) \
        return AEL_PARAM_V1_ERR_UNSET_NONZERO; } while (0)
#define REQUIRE_NONZERO_WHEN_SET(bit, field) \
    do { if (field_is_set(p->valid_mask, (bit)) && (p->field) == 0) \
        return AEL_PARAM_V1_ERR_REQUIRED_ZERO; } while (0)

    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_POLE_PAIRS, pole_pairs);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_ENCODER_COUNTS, encoder_counts_per_rev);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_RS, rs_uohm);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_LD, ld_nh);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_LQ, lq_nh);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_PSI_F, psi_f_nwb);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_KT, kt_nnm_per_apeak);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_J, j_nkg_m2);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_B, b_nnms_per_rad);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_TC, tc_unm);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_TL, tl_unm);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_PHASE_CURRENT_PEAK, phase_current_peak_ma);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_SPEED_LIMIT, speed_limit_rpm);
    REQUIRE_ZERO_WHEN_UNSET(AEL_PARAM_V1_VALID_REFERENCE_TEMP, reference_winding_temp_mc);

    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_POLE_PAIRS, pole_pairs);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_ENCODER_COUNTS, encoder_counts_per_rev);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_RS, rs_uohm);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_LD, ld_nh);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_LQ, lq_nh);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_PSI_F, psi_f_nwb);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_KT, kt_nnm_per_apeak);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_J, j_nkg_m2);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_PHASE_CURRENT_PEAK, phase_current_peak_ma);
    REQUIRE_NONZERO_WHEN_SET(AEL_PARAM_V1_VALID_SPEED_LIMIT, speed_limit_rpm);

#undef REQUIRE_ZERO_WHEN_UNSET
#undef REQUIRE_NONZERO_WHEN_SET

    /* Rs is temperature-dependent: a valid resistance must carry its
     * reference winding temperature, rather than an unstated assumption. */
    if (field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_RS) &&
        !field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_REFERENCE_TEMP)) {
        return AEL_PARAM_V1_ERR_CROSS_FIELD;
    }

    /* psi_f and Kt use the Chapter 08 amplitude-invariant Park /
     * peak-phase-current convention; pole-pair count is required to interpret
     * either. Do not impose a universal Kt=1.5*p*psi_f equality: IPMSM
     * reluctance torque and vendor test definitions can make total Kt
     * operating-point dependent.
     */
    if ((field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_PSI_F) ||
         field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_KT)) &&
        !field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_POLE_PAIRS)) {
        return AEL_PARAM_V1_ERR_CROSS_FIELD;
    }

    /* Absolute temperature cannot be below 0 K. No arbitrary upper operating
     * limit is imposed before the motor insulation/thermal class is selected.
     */
    if (field_is_set(p->valid_mask, AEL_PARAM_V1_VALID_REFERENCE_TEMP) &&
        p->reference_winding_temp_mc < -273150) {
        return AEL_PARAM_V1_ERR_RANGE;
    }

    return AEL_PARAM_V1_OK;
}

ael_param_v1_status_t ael_param_v1_encode(
    const ael_param_payload_v1_t *p,
    uint8_t output[AEL_PARAM_V1_PAYLOAD_BYTES])
{
    ael_param_v1_status_t status = ael_param_v1_validate(p);
    if (status != AEL_PARAM_V1_OK) {
        return status;
    }
    if (output == NULL) {
        return AEL_PARAM_V1_ERR_ARGUMENT;
    }

    put_u32_le(&output[OFF_VALID_MASK], p->valid_mask);
    put_u16_le(&output[OFF_POLE_PAIRS], p->pole_pairs);
    put_u32_le(&output[OFF_ENCODER_COUNTS], p->encoder_counts_per_rev);
    put_u32_le(&output[OFF_RS], p->rs_uohm);
    put_u32_le(&output[OFF_LD], p->ld_nh);
    put_u32_le(&output[OFF_LQ], p->lq_nh);
    put_u32_le(&output[OFF_PSI_F], p->psi_f_nwb);
    put_u32_le(&output[OFF_KT], p->kt_nnm_per_apeak);
    put_u64_le(&output[OFF_J], p->j_nkg_m2);
    put_u32_le(&output[OFF_B], p->b_nnms_per_rad);
    put_i32_le(&output[OFF_TC], p->tc_unm);
    put_i32_le(&output[OFF_TL], p->tl_unm);
    put_u32_le(&output[OFF_PHASE_CURRENT], p->phase_current_peak_ma);
    put_u32_le(&output[OFF_SPEED_LIMIT], p->speed_limit_rpm);
    put_i32_le(&output[OFF_REFERENCE_TEMP], p->reference_winding_temp_mc);
    return AEL_PARAM_V1_OK;
}

ael_param_v1_status_t ael_param_v1_decode(
    const uint8_t *input, size_t input_length,
    ael_param_payload_v1_t *p)
{
    ael_param_payload_v1_t decoded;
    ael_param_v1_status_t status;

    if (input == NULL || p == NULL) {
        return AEL_PARAM_V1_ERR_ARGUMENT;
    }
    if (input_length != AEL_PARAM_V1_PAYLOAD_BYTES) {
        return AEL_PARAM_V1_ERR_LENGTH;
    }

    memset(&decoded, 0, sizeof(decoded));
    decoded.valid_mask = get_u32_le(&input[OFF_VALID_MASK]);
    decoded.pole_pairs = get_u16_le(&input[OFF_POLE_PAIRS]);
    decoded.encoder_counts_per_rev = get_u32_le(&input[OFF_ENCODER_COUNTS]);
    decoded.rs_uohm = get_u32_le(&input[OFF_RS]);
    decoded.ld_nh = get_u32_le(&input[OFF_LD]);
    decoded.lq_nh = get_u32_le(&input[OFF_LQ]);
    decoded.psi_f_nwb = get_u32_le(&input[OFF_PSI_F]);
    decoded.kt_nnm_per_apeak = get_u32_le(&input[OFF_KT]);
    decoded.j_nkg_m2 = get_u64_le(&input[OFF_J]);
    decoded.b_nnms_per_rad = get_u32_le(&input[OFF_B]);
    decoded.tc_unm = get_i32_le(&input[OFF_TC]);
    decoded.tl_unm = get_i32_le(&input[OFF_TL]);
    decoded.phase_current_peak_ma = get_u32_le(&input[OFF_PHASE_CURRENT]);
    decoded.speed_limit_rpm = get_u32_le(&input[OFF_SPEED_LIMIT]);
    decoded.reference_winding_temp_mc = get_i32_le(&input[OFF_REFERENCE_TEMP]);

    status = ael_param_v1_validate(&decoded);
    if (status != AEL_PARAM_V1_OK) {
        return status;
    }
    *p = decoded;
    return AEL_PARAM_V1_OK;
}

int ael_param_v1_storage_validate(void *context, const uint8_t *payload,
                                  uint16_t length)
{
    ael_param_payload_v1_t decoded;
    (void)context;
    return ael_param_v1_decode(payload, (size_t)length, &decoded) ==
           AEL_PARAM_V1_OK ? 0 : -1;
}

ael_param_v1_status_t ael_param_v1_spm_magnet_kt(
    uint16_t pole_pairs, uint32_t psi_f_nwb, uint32_t *kt_nnm_per_apeak)
{
    uint64_t product;
    uint64_t rounded;
    if (kt_nnm_per_apeak == NULL || pole_pairs == 0u || psi_f_nwb == 0u) {
        return AEL_PARAM_V1_ERR_ARGUMENT;
    }
    product = (uint64_t)3u * (uint64_t)pole_pairs * (uint64_t)psi_f_nwb;
    rounded = (product + 1u) / 2u;
    if (rounded > UINT32_MAX) {
        return AEL_PARAM_V1_ERR_RANGE;
    }
    *kt_nnm_per_apeak = (uint32_t)rounded;
    return AEL_PARAM_V1_OK;
}
