#include "parameter_store.h"

#include <string.h>

#define AELPS_MAGIC_0 ((uint8_t)'A')
#define AELPS_MAGIC_1 ((uint8_t)'E')
#define AELPS_MAGIC_2 ((uint8_t)'L')
#define AELPS_MAGIC_3 ((uint8_t)'P')

static const uint8_t commit_marker[AELPS_COMMIT_SIZE] = {
    0xA5u, 0x3Cu, 0xC3u, 0x5Au, 0x96u, 0x69u, 0xF0u, 0x0Fu
};

static uint16_t get_u16(const uint8_t *p)
{
    return (uint16_t)((uint16_t)p[0] | ((uint16_t)p[1] << 8));
}

static uint32_t get_u32(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) |
           ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

static void put_u16(uint8_t *p, uint16_t value)
{
    p[0] = (uint8_t)value;
    p[1] = (uint8_t)(value >> 8);
}

static void put_u32(uint8_t *p, uint32_t value)
{
    p[0] = (uint8_t)value;
    p[1] = (uint8_t)(value >> 8);
    p[2] = (uint8_t)(value >> 16);
    p[3] = (uint8_t)(value >> 24);
}

uint32_t aelps_crc32c(const uint8_t *data, size_t length)
{
    uint32_t crc = 0xFFFFFFFFu;
    size_t i;
    unsigned bit;

    if (data == NULL && length != 0u) {
        return 0u;
    }
    for (i = 0u; i < length; ++i) {
        crc ^= data[i];
        for (bit = 0u; bit < 8u; ++bit) {
            crc = (crc >> 1) ^ ((crc & 1u) ? 0x82F63B78u : 0u);
        }
    }
    return ~crc;
}

static int store_is_valid(const aelps_store_t *store)
{
    return store != NULL && store->flash.read != NULL &&
           store->flash.erase != NULL && store->flash.program != NULL &&
           store->slot_size >= (AELPS_HEADER_SIZE + AELPS_MAX_PAYLOAD +
                                AELPS_COMMIT_SIZE) &&
           (store->slot_size % AELPS_COMMIT_SIZE) == 0u &&
           store->schema_version != 0u && store->validate != NULL;
}

typedef enum {
    SLOT_INVALID = 0,
    SLOT_EMPTY,
    SLOT_VALID,
    SLOT_INCOMPATIBLE,
    SLOT_IO_ERROR
} slot_state_t;

static int is_erased(const uint8_t *data, size_t length)
{
    size_t i;
    for (i = 0u; i < length; ++i) {
        if (data[i] != 0xFFu) return 0;
    }
    return 1;
}

static slot_state_t read_slot(const aelps_store_t *store, unsigned slot,
                              aelps_record_t *record)
{
    uint8_t header[AELPS_HEADER_SIZE];
    uint8_t marker[AELPS_COMMIT_SIZE];
    uint16_t payload_length;
    uint32_t payload_crc;
    size_t marker_offset;

    if (store->flash.read(store->flash.context, slot, 0u,
                          header, sizeof(header)) != 0) {
        return SLOT_IO_ERROR;
    }
    if (is_erased(header, sizeof(header))) {
        return SLOT_EMPTY;
    }
    if (header[0] != AELPS_MAGIC_0 || header[1] != AELPS_MAGIC_1 ||
        header[2] != AELPS_MAGIC_2 || header[3] != AELPS_MAGIC_3 ||
        get_u16(&header[4]) != AELPS_FORMAT_VERSION ||
        get_u16(&header[14]) != 0u) {
        return SLOT_INVALID;
    }

    payload_length = get_u16(&header[12]);
    if (payload_length == 0u || payload_length > AELPS_MAX_PAYLOAD ||
        (size_t)payload_length + AELPS_HEADER_SIZE >
            store->slot_size - AELPS_COMMIT_SIZE) {
        return SLOT_INVALID;
    }
    if (aelps_crc32c(header, 20u) != get_u32(&header[20])) {
        return SLOT_INVALID;
    }
    if (store->flash.read(store->flash.context, slot, AELPS_HEADER_SIZE,
                          record->payload, payload_length) != 0) {
        return SLOT_IO_ERROR;
    }
    payload_crc = aelps_crc32c(record->payload, payload_length);
    if (payload_crc != get_u32(&header[16])) {
        return SLOT_INVALID;
    }
    marker_offset = store->slot_size - AELPS_COMMIT_SIZE;
    if (store->flash.read(store->flash.context, slot, marker_offset,
                          marker, sizeof(marker)) != 0) {
        return SLOT_IO_ERROR;
    }
    if (memcmp(marker, commit_marker, sizeof(marker)) != 0) {
        return SLOT_INVALID;
    }

    record->sequence = get_u32(&header[8]);
    record->schema_version = get_u16(&header[6]);
    record->payload_length = payload_length;
    record->slot = (uint8_t)slot;
    if (record->schema_version != store->schema_version) {
        return SLOT_INCOMPATIBLE;
    }
    if (store->validate != NULL &&
        store->validate(store->validate_context, record->payload,
                        payload_length) != 0) {
        return SLOT_INVALID;
    }
    return SLOT_VALID;
}

/* RFC-1982-style serial arithmetic. Exactly half-range is intentionally
 * unordered and handled as an ambiguity by the caller. */
static int sequence_compare(uint32_t a, uint32_t b)
{
    uint32_t delta = a - b;
    if (delta == 0u) {
        return 0;
    }
    if (delta == 0x80000000u) {
        return 2;
    }
    return delta < 0x80000000u ? 1 : -1;
}

aelps_status_t aelps_load(const aelps_store_t *store, aelps_record_t *record)
{
    aelps_record_t candidate[2];
    slot_state_t state[2];
    int comparison;

    if (!store_is_valid(store) || record == NULL) {
        return AELPS_ERR_ARGUMENT;
    }
    state[0] = read_slot(store, 0u, &candidate[0]);
    state[1] = read_slot(store, 1u, &candidate[1]);
    if (state[0] == SLOT_IO_ERROR || state[1] == SLOT_IO_ERROR) {
        return AELPS_ERR_IO;
    }
    if (state[0] == SLOT_INCOMPATIBLE || state[1] == SLOT_INCOMPATIBLE) {
        return AELPS_ERR_SCHEMA;
    }
    if (state[0] != SLOT_VALID && state[1] != SLOT_VALID) {
        return AELPS_ERR_NO_VALID_RECORD;
    }
    if (state[0] == SLOT_VALID && state[1] == SLOT_VALID) {
        comparison = sequence_compare(candidate[0].sequence,
                                      candidate[1].sequence);
        if (comparison == 2 || comparison == 0) {
            return AELPS_ERR_AMBIGUOUS_SEQUENCE;
        }
        *record = comparison > 0 ? candidate[0] : candidate[1];
    } else {
        unsigned valid_slot = state[0] == SLOT_VALID ? 0u : 1u;
        unsigned peer_slot = 1u - valid_slot;
        *record = candidate[valid_slot];
        return state[peer_slot] == SLOT_INVALID ? AELPS_WARN_ROLLBACK : AELPS_OK;
    }
    return AELPS_OK;
}

aelps_status_t aelps_commit(const aelps_store_t *store,
                            const uint8_t *payload, uint16_t payload_length,
                            aelps_record_t *committed_record)
{
    aelps_record_t current;
    aelps_record_t verify;
    uint8_t header[AELPS_HEADER_SIZE];
    uint8_t readback[AELPS_HEADER_SIZE + AELPS_MAX_PAYLOAD];
    uint32_t sequence = 1u;
    unsigned target_slot = 0u;
    size_t marker_offset;
    aelps_status_t load_status;

    if (!store_is_valid(store) || payload == NULL || payload_length == 0u ||
        payload_length > AELPS_MAX_PAYLOAD) {
        return AELPS_ERR_ARGUMENT;
    }
    if ((size_t)payload_length + AELPS_HEADER_SIZE >
        store->slot_size - AELPS_COMMIT_SIZE) {
        return AELPS_ERR_CAPACITY;
    }
    if (store->validate != NULL &&
        store->validate(store->validate_context, payload, payload_length) != 0) {
        return AELPS_ERR_PAYLOAD;
    }

    load_status = aelps_load(store, &current);
    if (load_status == AELPS_OK || load_status == AELPS_WARN_ROLLBACK) {
        sequence = current.sequence + 1u;
        target_slot = (unsigned)(1u - current.slot);
    } else if (load_status != AELPS_ERR_NO_VALID_RECORD) {
        return load_status;
    }

    if (store->flash.erase(store->flash.context, target_slot) != 0) {
        return AELPS_ERR_IO;
    }

    memset(header, 0, sizeof(header));
    header[0] = AELPS_MAGIC_0;
    header[1] = AELPS_MAGIC_1;
    header[2] = AELPS_MAGIC_2;
    header[3] = AELPS_MAGIC_3;
    put_u16(&header[4], AELPS_FORMAT_VERSION);
    put_u16(&header[6], store->schema_version);
    put_u32(&header[8], sequence);
    put_u16(&header[12], payload_length);
    put_u16(&header[14], 0u);
    put_u32(&header[16], aelps_crc32c(payload, payload_length));
    put_u32(&header[20], aelps_crc32c(header, 20u));

    if (store->flash.program(store->flash.context, target_slot, 0u,
                             header, sizeof(header)) != 0 ||
        store->flash.program(store->flash.context, target_slot,
                             AELPS_HEADER_SIZE, payload, payload_length) != 0) {
        return AELPS_ERR_IO;
    }

    if (store->flash.read(store->flash.context, target_slot, 0u,
                          readback, AELPS_HEADER_SIZE + payload_length) != 0) {
        return AELPS_ERR_IO;
    }
    if (memcmp(readback, header, sizeof(header)) != 0 ||
        memcmp(&readback[AELPS_HEADER_SIZE], payload, payload_length) != 0) {
        return AELPS_ERR_IO;
    }

    marker_offset = store->slot_size - AELPS_COMMIT_SIZE;
    if (store->flash.program(store->flash.context, target_slot, marker_offset,
                             commit_marker, sizeof(commit_marker)) != 0) {
        return AELPS_ERR_IO;
    }
    if (read_slot(store, target_slot, &verify) != SLOT_VALID) {
        return AELPS_ERR_IO;
    }
    if (committed_record != NULL) {
        *committed_record = verify;
    }
    return AELPS_OK;
}
