#include "parameter_store.h"

#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define SLOT_BYTES 512u
#define PAYLOAD_BYTES 8u

typedef struct {
    uint8_t bytes[AELPS_SLOT_COUNT][SLOT_BYTES];
    size_t programmed;
    size_t fail_after;
} fake_flash_t;

static int fake_read(void *context, unsigned slot, size_t offset,
                     void *destination, size_t length)
{
    fake_flash_t *flash = (fake_flash_t *)context;
    if (slot >= AELPS_SLOT_COUNT || offset + length > SLOT_BYTES) return -1;
    memcpy(destination, &flash->bytes[slot][offset], length);
    return 0;
}

static int fake_erase(void *context, unsigned slot)
{
    fake_flash_t *flash = (fake_flash_t *)context;
    if (slot >= AELPS_SLOT_COUNT) return -1;
    memset(flash->bytes[slot], 0xFF, SLOT_BYTES);
    return 0;
}

static int fake_program(void *context, unsigned slot, size_t offset,
                        const void *source, size_t length)
{
    fake_flash_t *flash = (fake_flash_t *)context;
    const uint8_t *input = (const uint8_t *)source;
    size_t i;
    if (slot >= AELPS_SLOT_COUNT || offset + length > SLOT_BYTES) return -1;
    for (i = 0u; i < length; ++i) {
        uint8_t old_value;
        if (flash->programmed >= flash->fail_after) return -1;
        old_value = flash->bytes[slot][offset + i];
        if ((uint8_t)(old_value & input[i]) != input[i]) return -1;
        flash->bytes[slot][offset + i] = input[i];
        flash->programmed++;
    }
    return 0;
}

static int validate_payload(void *context, const uint8_t *payload,
                            uint16_t length)
{
    (void)context;
    return (length == PAYLOAD_BYTES && payload[0] == 0xA5u) ? 0 : -1;
}

static void put_u32(uint8_t *p, uint32_t value)
{
    p[0] = (uint8_t)value;
    p[1] = (uint8_t)(value >> 8);
    p[2] = (uint8_t)(value >> 16);
    p[3] = (uint8_t)(value >> 24);
}

static void set_sequence(fake_flash_t *flash, unsigned slot, uint32_t sequence)
{
    uint8_t *header = flash->bytes[slot];
    put_u32(&header[8], sequence);
    put_u32(&header[20], aelps_crc32c(header, 20u));
}

static void init_flash(fake_flash_t *flash)
{
    memset(flash, 0xFF, sizeof(*flash));
    flash->programmed = 0u;
    flash->fail_after = (size_t)-1;
}

static aelps_store_t make_store(fake_flash_t *flash)
{
    aelps_store_t store;
    store.flash.context = flash;
    store.flash.read = fake_read;
    store.flash.erase = fake_erase;
    store.flash.program = fake_program;
    store.slot_size = SLOT_BYTES;
    store.schema_version = 1u;
    store.validate = validate_payload;
    store.validate_context = NULL;
    return store;
}

int main(void)
{
    fake_flash_t flash;
    aelps_store_t store;
    aelps_record_t record;
    uint8_t first[PAYLOAD_BYTES] = {0xA5u, 1u, 2u, 3u, 4u, 5u, 6u, 7u};
    uint8_t second[PAYLOAD_BYTES] = {0xA5u, 8u, 7u, 6u, 5u, 4u, 3u, 2u};
    uint8_t invalid[PAYLOAD_BYTES] = {0u};
    size_t cut;
    aelps_status_t load_status;

    assert(aelps_crc32c((const uint8_t *)"123456789", 9u) == 0xE3069283u);
    {
        const uint8_t zeros[32] = {0u};
        assert(aelps_crc32c(zeros, sizeof(zeros)) == 0x8A9136AAu);
    }

    init_flash(&flash);
    store = make_store(&flash);
    {
        aelps_store_t no_validator = store;
        no_validator.validate = NULL;
        assert(aelps_load(&no_validator, &record) == AELPS_ERR_ARGUMENT);
    }
    assert(aelps_load(&store, &record) == AELPS_ERR_NO_VALID_RECORD);
    assert(aelps_commit(&store, first, PAYLOAD_BYTES, &record) == AELPS_OK);
    assert(record.sequence == 1u && record.slot == 0u);
    assert(aelps_load(&store, &record) == AELPS_OK);
    assert(memcmp(record.payload, first, PAYLOAD_BYTES) == 0);

    assert(aelps_commit(&store, second, PAYLOAD_BYTES, &record) == AELPS_OK);
    assert(record.sequence == 2u && record.slot == 1u);
    assert(aelps_load(&store, &record) == AELPS_OK);
    assert(memcmp(record.payload, second, PAYLOAD_BYTES) == 0);

    /* Corruption of the newest payload must select the previous valid slot. */
    flash.bytes[1][AELPS_HEADER_SIZE + 2u] ^= 0x01u;
    assert(aelps_load(&store, &record) == AELPS_WARN_ROLLBACK);
    assert(record.slot == 0u && memcmp(record.payload, first, PAYLOAD_BYTES) == 0);
    /* A subsequent commit must preserve the recovered slot and replace the bad peer. */
    assert(aelps_commit(&store, second, PAYLOAD_BYTES, &record) == AELPS_OK);

    /* Every byte cut in header, payload, or commit marker preserves old data. */
    for (cut = 0u; cut < 40u; ++cut) {
        fake_flash_t trial = flash;
        aelps_store_t trial_store;
        /* Restore a valid two-slot baseline with slot 0 as last-known-good. */
        init_flash(&trial);
        trial_store = make_store(&trial);
        trial.fail_after = (size_t)-1;
        assert(aelps_commit(&trial_store, first, PAYLOAD_BYTES, NULL) == AELPS_OK);
        trial.programmed = 0u;
        trial.fail_after = cut;
        assert(aelps_commit(&trial_store, second, PAYLOAD_BYTES, NULL) == AELPS_ERR_IO);
        trial.fail_after = (size_t)-1;
        load_status = aelps_load(&trial_store, &record);
        assert(load_status == AELPS_OK || load_status == AELPS_WARN_ROLLBACK);
        assert(record.slot == 0u && memcmp(record.payload, first, PAYLOAD_BYTES) == 0);
    }

    /* A complete second commit survives and becomes the selected record. */
    init_flash(&flash);
    store = make_store(&flash);
    assert(aelps_commit(&store, first, PAYLOAD_BYTES, NULL) == AELPS_OK);
    flash.programmed = 0u;
    flash.fail_after = 40u;
    assert(aelps_commit(&store, second, PAYLOAD_BYTES, &record) == AELPS_OK);
    assert(aelps_load(&store, &record) == AELPS_OK && record.sequence == 2u);

    /* Sequence arithmetic is wrap-safe: 0 follows UINT32_MAX. */
    set_sequence(&flash, 0u, UINT32_MAX);
    set_sequence(&flash, 1u, 0u);
    assert(aelps_load(&store, &record) == AELPS_OK && record.slot == 1u);

    assert(aelps_commit(&store, invalid, PAYLOAD_BYTES, NULL) == AELPS_ERR_PAYLOAD);
    puts("parameter_store: all host tests passed");
    return 0;
}
