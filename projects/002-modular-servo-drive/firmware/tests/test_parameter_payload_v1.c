#include "parameter_payload_v1.h"
#include "parameter_store.h"

#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static ael_param_payload_v1_t full_valid(void)
{
    ael_param_payload_v1_t p;
    memset(&p, 0, sizeof(p));
    p.valid_mask = AEL_PARAM_V1_VALID_MASK;
    p.pole_pairs = 7u;
    p.encoder_counts_per_rev = 4000u;
    p.rs_uohm = 120000u;
    p.ld_nh = 50000u;
    p.lq_nh = 60000u;
    p.psi_f_nwb = 1234u;
    p.kt_nnm_per_apeak = 12957u;
    p.j_nkg_m2 = UINT64_MAX;
    p.b_nnms_per_rad = 0u; /* Zero viscous friction is a valid model value. */
    p.tc_unm = INT32_MIN;
    p.tl_unm = INT32_MAX;
    p.phase_current_peak_ma = 1000u;
    p.speed_limit_rpm = 6000u;
    p.reference_winding_temp_mc = 25000;
    return p;
}

static void test_round_trip_and_golden_little_endian(void)
{
    ael_param_payload_v1_t source = full_valid();
    ael_param_payload_v1_t decoded;
    uint8_t bytes[AEL_PARAM_V1_PAYLOAD_BYTES];
    assert(ael_param_v1_encode(&source, bytes) == AEL_PARAM_V1_OK);
    assert(bytes[0] == 0xFFu && bytes[1] == 0x3Fu &&
           bytes[2] == 0x00u && bytes[3] == 0x00u);
    assert(bytes[4] == 0x07u && bytes[5] == 0x00u);
    assert(bytes[6] == 0xA0u && bytes[7] == 0x0Fu);
    assert(bytes[10] == 0xC0u && bytes[11] == 0xD4u && bytes[12] == 0x01u);
    assert(bytes[14] == 0x50u && bytes[15] == 0xC3u);
    assert(bytes[18] == 0x60u && bytes[19] == 0xEAu);
    assert(bytes[22] == 0xD2u && bytes[23] == 0x04u);
    assert(bytes[26] == 0x9Du && bytes[27] == 0x32u);
    assert(bytes[30] == 0xFFu && bytes[37] == 0xFFu);
    assert(bytes[38] == 0x00u && bytes[41] == 0x00u);
    assert(bytes[50] == 0xE8u && bytes[51] == 0x03u);
    assert(bytes[54] == 0x70u && bytes[55] == 0x17u);
    assert(bytes[58] == 0xA8u && bytes[59] == 0x61u);
    assert(bytes[42] == 0x00u && bytes[43] == 0x00u &&
           bytes[44] == 0x00u && bytes[45] == 0x80u);
    assert(bytes[46] == 0xFFu && bytes[47] == 0xFFu &&
           bytes[48] == 0xFFu && bytes[49] == 0x7Fu);
    assert(ael_param_v1_storage_validate(NULL, bytes, (uint16_t)sizeof(bytes)) == 0);
    assert(ael_param_v1_storage_validate(NULL, bytes, 61u) != 0);
    assert(ael_param_v1_decode(bytes, sizeof(bytes), &decoded) == AEL_PARAM_V1_OK);
    assert(source.valid_mask == decoded.valid_mask);
    assert(source.pole_pairs == decoded.pole_pairs);
    assert(source.encoder_counts_per_rev == decoded.encoder_counts_per_rev);
    assert(source.rs_uohm == decoded.rs_uohm);
    assert(source.ld_nh == decoded.ld_nh && source.lq_nh == decoded.lq_nh);
    assert(source.psi_f_nwb == decoded.psi_f_nwb);
    assert(source.kt_nnm_per_apeak == decoded.kt_nnm_per_apeak);
    assert(source.j_nkg_m2 == decoded.j_nkg_m2);
    assert(source.b_nnms_per_rad == decoded.b_nnms_per_rad);
    assert(source.tc_unm == decoded.tc_unm && source.tl_unm == decoded.tl_unm);
    assert(source.phase_current_peak_ma == decoded.phase_current_peak_ma);
    assert(source.speed_limit_rpm == decoded.speed_limit_rpm);
    assert(source.reference_winding_temp_mc == decoded.reference_winding_temp_mc);
}

static void test_length_and_null_rejection(void)
{
    ael_param_payload_v1_t p = full_valid();
    uint8_t bytes[AEL_PARAM_V1_PAYLOAD_BYTES];
    assert(ael_param_v1_encode(&p, bytes) == AEL_PARAM_V1_OK);
    assert(ael_param_v1_decode(bytes, 61u, &p) == AEL_PARAM_V1_ERR_LENGTH);
    assert(ael_param_v1_decode(bytes, 63u, &p) == AEL_PARAM_V1_ERR_LENGTH);
    assert(ael_param_v1_decode(NULL, sizeof(bytes), &p) == AEL_PARAM_V1_ERR_ARGUMENT);
    assert(ael_param_v1_decode(bytes, sizeof(bytes), NULL) == AEL_PARAM_V1_ERR_ARGUMENT);
    assert(ael_param_v1_encode(NULL, bytes) == AEL_PARAM_V1_ERR_ARGUMENT);
    assert(ael_param_v1_encode(&p, NULL) == AEL_PARAM_V1_ERR_ARGUMENT);
}

static void test_mask_unset_and_required_zero_rules(void)
{
    ael_param_payload_v1_t p = full_valid();
    uint8_t bytes[AEL_PARAM_V1_PAYLOAD_BYTES];

    p.valid_mask |= (1u << 14);
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_MASK);

    p = full_valid();
    p.valid_mask &= ~AEL_PARAM_V1_VALID_RS;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_UNSET_NONZERO);
    assert(ael_param_v1_encode(&p, bytes) == AEL_PARAM_V1_ERR_UNSET_NONZERO);

    p = full_valid();
    p.pole_pairs = 0u;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_REQUIRED_ZERO);

    p = full_valid();
    p.encoder_counts_per_rev = 0u;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_REQUIRED_ZERO);
}

static void test_cross_field_conventions_and_signed_boundaries(void)
{
    ael_param_payload_v1_t p = full_valid();
    uint8_t bytes[AEL_PARAM_V1_PAYLOAD_BYTES];
    p.valid_mask &= ~AEL_PARAM_V1_VALID_POLE_PAIRS;
    p.pole_pairs = 0u;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_CROSS_FIELD);

    p = full_valid();
    p.valid_mask &= ~AEL_PARAM_V1_VALID_REFERENCE_TEMP;
    p.reference_winding_temp_mc = 0;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_CROSS_FIELD);

    p = full_valid();
    p.reference_winding_temp_mc = -273151;
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_ERR_RANGE);

    p = full_valid();
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_OK);
    assert(ael_param_v1_encode(&p, bytes) == AEL_PARAM_V1_OK);
    assert(ael_param_v1_decode(bytes, sizeof(bytes), &p) == AEL_PARAM_V1_OK);
    assert(p.tc_unm == INT32_MIN && p.tl_unm == INT32_MAX);
}

static void test_optional_zero_and_partial_validity(void)
{
    ael_param_payload_v1_t p;
    memset(&p, 0, sizeof(p));
    p.valid_mask = AEL_PARAM_V1_VALID_POLE_PAIRS |
                   AEL_PARAM_V1_VALID_B |
                   AEL_PARAM_V1_VALID_TC |
                   AEL_PARAM_V1_VALID_TL;
    p.pole_pairs = 4u;
    /* zero B, Tc and TL are valid; validity is carried by the mask. */
    assert(ael_param_v1_validate(&p) == AEL_PARAM_V1_OK);
}

static void test_spm_helper_and_overflow(void)
{
    uint32_t kt = 0u;
    assert(ael_param_v1_spm_magnet_kt(7u, 1234u, &kt) == AEL_PARAM_V1_OK);
    assert(kt == 12957u);
    assert(ael_param_v1_spm_magnet_kt(UINT16_MAX, UINT32_MAX, &kt) ==
           AEL_PARAM_V1_ERR_RANGE);
    assert(ael_param_v1_spm_magnet_kt(0u, 1u, &kt) ==
           AEL_PARAM_V1_ERR_ARGUMENT);
}

static uint32_t next_random(uint32_t *state)
{
    *state ^= *state << 13;
    *state ^= *state >> 17;
    *state ^= *state << 5;
    return *state;
}


#define STORE_TEST_SLOT_BYTES 512u
typedef struct {
    uint8_t bytes[AELPS_SLOT_COUNT][STORE_TEST_SLOT_BYTES];
} store_test_flash_t;

static int store_test_read(void *context, unsigned slot, size_t offset,
                           void *destination, size_t length)
{
    store_test_flash_t *flash = (store_test_flash_t *)context;
    if (slot >= AELPS_SLOT_COUNT || offset > STORE_TEST_SLOT_BYTES ||
        length > STORE_TEST_SLOT_BYTES - offset) return -1;
    memcpy(destination, &flash->bytes[slot][offset], length);
    return 0;
}

static int store_test_erase(void *context, unsigned slot)
{
    store_test_flash_t *flash = (store_test_flash_t *)context;
    if (slot >= AELPS_SLOT_COUNT) return -1;
    memset(flash->bytes[slot], 0xFF, STORE_TEST_SLOT_BYTES);
    return 0;
}

static int store_test_program(void *context, unsigned slot, size_t offset,
                              const void *source, size_t length)
{
    store_test_flash_t *flash = (store_test_flash_t *)context;
    const uint8_t *input = (const uint8_t *)source;
    size_t i;
    if (slot >= AELPS_SLOT_COUNT || offset > STORE_TEST_SLOT_BYTES ||
        length > STORE_TEST_SLOT_BYTES - offset) return -1;
    for (i = 0u; i < length; ++i) {
        uint8_t old_value = flash->bytes[slot][offset + i];
        if ((uint8_t)(old_value & input[i]) != input[i]) return -1;
        flash->bytes[slot][offset + i] = input[i];
    }
    return 0;
}

static void test_payload_codec_integrates_with_dual_slot_store(void)
{
    store_test_flash_t flash;
    aelps_store_t store;
    aelps_record_t record;
    ael_param_payload_v1_t source = full_valid();
    ael_param_payload_v1_t decoded;
    uint8_t payload[AEL_PARAM_V1_PAYLOAD_BYTES];
    uint8_t malformed[AEL_PARAM_V1_PAYLOAD_BYTES];

    memset(&flash, 0xFF, sizeof(flash));
    memset(&store, 0, sizeof(store));
    store.flash.context = &flash;
    store.flash.read = store_test_read;
    store.flash.erase = store_test_erase;
    store.flash.program = store_test_program;
    store.slot_size = STORE_TEST_SLOT_BYTES;
    store.schema_version = 1u;
    store.validate = ael_param_v1_storage_validate;
    store.validate_context = NULL;

    assert(ael_param_v1_encode(&source, payload) == AEL_PARAM_V1_OK);
    assert(aelps_commit(&store, payload, (uint16_t)sizeof(payload), &record) == AELPS_OK);
    assert(aelps_load(&store, &record) == AELPS_OK);
    assert(ael_param_v1_decode(record.payload, record.payload_length, &decoded) ==
           AEL_PARAM_V1_OK);
    assert(decoded.valid_mask == source.valid_mask);
    assert(decoded.j_nkg_m2 == source.j_nkg_m2);
    assert(decoded.tc_unm == source.tc_unm && decoded.tl_unm == source.tl_unm);

    memcpy(malformed, payload, sizeof(malformed));
    malformed[1] = (uint8_t)(malformed[1] | 0x40u); /* Unknown valid bit 14. */
    assert(aelps_commit(&store, malformed, (uint16_t)sizeof(malformed), NULL) ==
           AELPS_ERR_PAYLOAD);
}

static void test_deterministic_malformed_input_sweep(void)
{
    uint8_t bytes[AEL_PARAM_V1_PAYLOAD_BYTES];
    uint32_t state = 0xAE100219u;
    unsigned i;
    for (i = 0u; i < 10000u; ++i) {
        ael_param_payload_v1_t decoded;
        size_t j;
        for (j = 0u; j < sizeof(bytes); ++j) {
            bytes[j] = (uint8_t)next_random(&state);
        }
        (void)ael_param_v1_decode(bytes, sizeof(bytes), &decoded);
    }
}

int main(void)
{
    test_round_trip_and_golden_little_endian();
    test_length_and_null_rejection();
    test_mask_unset_and_required_zero_rules();
    test_cross_field_conventions_and_signed_boundaries();
    test_optional_zero_and_partial_validity();
    test_spm_helper_and_overflow();
    test_deterministic_malformed_input_sweep();
    test_payload_codec_integrates_with_dual_slot_store();
    puts("parameter_payload_v1: all host tests passed");
    return 0;
}
