#ifndef AEL_PARAMETER_PAYLOAD_V1_H
#define AEL_PARAMETER_PAYLOAD_V1_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define AEL_PARAM_V1_PAYLOAD_BYTES 62u
#define AEL_PARAM_V1_VALID_MASK 0x00003FFFu

#define AEL_PARAM_V1_VALID_POLE_PAIRS          (1u << 0)
#define AEL_PARAM_V1_VALID_ENCODER_COUNTS      (1u << 1)
#define AEL_PARAM_V1_VALID_RS                  (1u << 2)
#define AEL_PARAM_V1_VALID_LD                  (1u << 3)
#define AEL_PARAM_V1_VALID_LQ                  (1u << 4)
#define AEL_PARAM_V1_VALID_PSI_F               (1u << 5)
#define AEL_PARAM_V1_VALID_KT                  (1u << 6)
#define AEL_PARAM_V1_VALID_J                   (1u << 7)
#define AEL_PARAM_V1_VALID_B                   (1u << 8)
#define AEL_PARAM_V1_VALID_TC                  (1u << 9)
#define AEL_PARAM_V1_VALID_TL                  (1u << 10)
#define AEL_PARAM_V1_VALID_PHASE_CURRENT_PEAK  (1u << 11)
#define AEL_PARAM_V1_VALID_SPEED_LIMIT         (1u << 12)
#define AEL_PARAM_V1_VALID_REFERENCE_TEMP      (1u << 13)

typedef enum {
    AEL_PARAM_V1_OK = 0,
    AEL_PARAM_V1_ERR_ARGUMENT,
    AEL_PARAM_V1_ERR_LENGTH,
    AEL_PARAM_V1_ERR_MASK,
    AEL_PARAM_V1_ERR_UNSET_NONZERO,
    AEL_PARAM_V1_ERR_REQUIRED_ZERO,
    AEL_PARAM_V1_ERR_CROSS_FIELD,
    AEL_PARAM_V1_ERR_RANGE
} ael_param_v1_status_t;

/* Engineering-unit scale is fixed by parameter_payload_v1.json:
 * Rs=uohm/phase, Ld/Lq=nH, psi_f=nWb, Kt=nN.m/A_peak,
 * J=nkg.m^2, B=nN.m.s/rad, Tc/TL=uN.m, current=mA_peak,
 * speed=mechanical rpm, winding temperature=milli-degC.
 * Signed torque is positive in the project's declared positive mechanical
 * direction; this codec never changes signs or infers direction.
 */
typedef struct {
    uint32_t valid_mask;
    uint16_t pole_pairs;
    uint32_t encoder_counts_per_rev;
    uint32_t rs_uohm;
    uint32_t ld_nh;
    uint32_t lq_nh;
    uint32_t psi_f_nwb;
    uint32_t kt_nnm_per_apeak;
    uint64_t j_nkg_m2;
    uint32_t b_nnms_per_rad;
    int32_t tc_unm;
    int32_t tl_unm;
    uint32_t phase_current_peak_ma;
    uint32_t speed_limit_rpm;
    int32_t reference_winding_temp_mc;
} ael_param_payload_v1_t;

/* Validates field presence, unset-zero rules and cross-field conventions. */
ael_param_v1_status_t ael_param_v1_validate(
    const ael_param_payload_v1_t *parameters);

/* Canonical 62-byte encoder/decoder. No C struct is copied to/from the wire. */
ael_param_v1_status_t ael_param_v1_encode(
    const ael_param_payload_v1_t *parameters,
    uint8_t output[AEL_PARAM_V1_PAYLOAD_BYTES]);

ael_param_v1_status_t ael_param_v1_decode(
    const uint8_t *input, size_t input_length,
    ael_param_payload_v1_t *parameters);

/* Adapter signature matches aelps_validate_fn; returns 0 only for a valid v1 payload. */
int ael_param_v1_storage_validate(void *context, const uint8_t *payload,
                                  uint16_t length);

/* Optional model helper: computes round-to-nearest SPM magnet torque
 * constant 1.5*pole_pairs*psi_f in nN.m/A_peak. This is NOT a universal
 * IPMSM total-Kt validator; reluctance torque and test conventions matter.
 * Returns ERR_RANGE if the result cannot fit uint32_t.
 */
ael_param_v1_status_t ael_param_v1_spm_magnet_kt(
    uint16_t pole_pairs, uint32_t psi_f_nwb, uint32_t *kt_nnm_per_apeak);

#ifdef __cplusplus
}
#endif

#endif
