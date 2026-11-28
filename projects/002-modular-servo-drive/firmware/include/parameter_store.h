#ifndef AEL_PARAMETER_STORE_H
#define AEL_PARAMETER_STORE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define AELPS_FORMAT_VERSION 1u
#define AELPS_MAX_PAYLOAD 256u
#define AELPS_SLOT_COUNT 2u
#define AELPS_HEADER_SIZE 24u
#define AELPS_COMMIT_SIZE 8u

typedef enum {
    AELPS_OK = 0,
    AELPS_WARN_ROLLBACK = 1,
    AELPS_ERR_ARGUMENT,
    AELPS_ERR_IO,
    AELPS_ERR_NO_VALID_RECORD,
    AELPS_ERR_SCHEMA,
    AELPS_ERR_PAYLOAD,
    AELPS_ERR_AMBIGUOUS_SEQUENCE,
    AELPS_ERR_CAPACITY
} aelps_status_t;

typedef int (*aelps_read_fn)(void *context, unsigned slot, size_t offset,
                             void *destination, size_t length);
typedef int (*aelps_erase_fn)(void *context, unsigned slot);
typedef int (*aelps_program_fn)(void *context, unsigned slot, size_t offset,
                                const void *source, size_t length);
typedef int (*aelps_validate_fn)(void *context, const uint8_t *payload,
                                uint16_t length);

typedef struct {
    void *context;
    aelps_read_fn read;
    aelps_erase_fn erase;
    aelps_program_fn program;
} aelps_flash_ops_t;

typedef struct {
    aelps_flash_ops_t flash;
    size_t slot_size;
    uint16_t schema_version;
    aelps_validate_fn validate;
    void *validate_context;
} aelps_store_t;

typedef struct {
    uint32_t sequence;
    uint16_t schema_version;
    uint16_t payload_length;
    uint8_t slot;
    uint8_t payload[AELPS_MAX_PAYLOAD];
} aelps_record_t;

/* CRC-32C (Castagnoli), reflected polynomial 0x82F63B78. */
uint32_t aelps_crc32c(const uint8_t *data, size_t length);

/* Load the newest fully committed, CRC-valid record with the configured schema.
 * A valid older slot plus a corrupt non-erased peer returns WARN_ROLLBACK.
 * An incompatible committed record causes a fail-closed schema error. */
aelps_status_t aelps_load(const aelps_store_t *store, aelps_record_t *record);

/* Commit to the inactive slot. The old valid slot is never erased by this call.
 * The backend must implement target-specific alignment, ECC and 1->0 rules. */
aelps_status_t aelps_commit(const aelps_store_t *store,
                            const uint8_t *payload, uint16_t payload_length,
                            aelps_record_t *committed_record);

#ifdef __cplusplus
}
#endif

#endif
