"""Deterministic synthetic host tests for Chapter 18; no hardware access."""
import math
import struct
import unittest


def solve_linear(a, b, eps=1e-12):
    n = len(b)
    m = [list(map(float, row)) + [float(rhs)] for row, rhs in zip(a, b)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < eps:
            raise ValueError("rank deficient")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        m[col] = [v / scale for v in m[col]]
        for row in range(n):
            if row == col:
                continue
            factor = m[row][col]
            m[row] = [x - factor * y for x, y in zip(m[row], m[col])]
    return [m[i][-1] for i in range(n)]


def identify_mechanical(samples):
    if len(samples) < 4:
        raise ValueError("insufficient samples")
    x = [[s[1], s[2], (1.0 if s[2] > 0 else -1.0 if s[2] < 0 else 0.0), 1.0]
         for s in samples]
    y = [s[0] for s in samples]
    xtx = [[sum(row[i] * row[j] for row in x) for j in range(4)] for i in range(4)]
    xty = [sum(row[i] * target for row, target in zip(x, y)) for i in range(4)]
    return solve_linear(xtx, xty)


def encoder_scale(ppr, multiplier, ratio=1.0):
    if ppr <= 0 or multiplier not in (1, 2, 4) or ratio <= 0:
        raise ValueError("invalid encoder configuration")
    counts = ppr * multiplier
    return counts, 2.0 * math.pi / counts, counts * ratio


def crc32c(data):
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF


def valid_record(payload, stored_crc, schema_version, supported_schema=1):
    return schema_version == supported_schema and crc32c(payload) == stored_crc


def synthetic_samples():
    rows = []
    for omega, alpha in [
        (2, 10), (4, -5), (7, 12), (10, -8), (15, 4),
        (-2, -9), (-5, 6), (-8, -11), (-12, 7), (-16, 3),
        (3, -13), (-3, 14), (9, 0), (-9, 0), (6, 8), (-6, -7),
    ]:
        sign = 1 if omega > 0 else -1
        torque = 0.045 * alpha + 0.010 * omega + 0.050 * sign + 0.150
        rows.append((torque, alpha, omega))
    return rows


def simulate_reduced_speed_sil(current_limit=2.0, duration_s=20.0):
    """Reduced-order SIL: PI speed loop, first-order current actuator, J/B/Tc/TL plant."""
    dt, inertia, viscous, coulomb, load, kt, current_tau = 0.001, 0.045, 0.010, 0.050, 0.150, 0.600, 0.005
    kp, ki, kaw, reference = 0.750, 0.1666667, 20.0, 10.0
    omega, current, integrator = 0.0, 0.0, 0.0
    peak_current, saturated = 0.0, False
    for _ in range(int(duration_s / dt)):
        error = reference - omega
        raw = kp * error + integrator
        command = max(-current_limit, min(current_limit, raw))
        saturated = saturated or command != raw
        integrator += (ki * error + kaw * (command - raw)) * dt
        current += (command - current) * dt / current_tau
        friction = coulomb if omega > 0 else (-coulomb if omega < 0 else 0.0)
        acceleration = (kt * current - viscous * omega - friction - load) / inertia
        omega += acceleration * dt
        peak_current = max(peak_current, abs(current))
    return omega, peak_current, saturated


class Chapter18HostTests(unittest.TestCase):
    def test_mechanical_parameter_recovery(self):
        j, b, tc, tl = identify_mechanical(synthetic_samples())
        self.assertAlmostEqual(j, 0.045, places=9)
        self.assertAlmostEqual(b, 0.010, places=9)
        self.assertAlmostEqual(tc, 0.050, places=9)
        self.assertAlmostEqual(tl, 0.150, places=9)

    def test_rank_deficiency_is_rejected(self):
        with self.assertRaises(ValueError):
            identify_mechanical([(0.25, 0.0, 5.0)] * 8)

    def test_encoder_x4_scaling_and_load_ratio(self):
        counts, rad_per_count, load_counts = encoder_scale(2500, 4, 5)
        self.assertEqual(counts, 10000)
        self.assertEqual(load_counts, 50000)
        self.assertAlmostEqual(rad_per_count, 2.0 * math.pi / 10000, places=14)

    def test_encoder_invalid_configuration_rejected(self):
        for args in [(0, 4, 1), (2500, 3, 1), (2500, 4, 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                encoder_scale(*args)

    def test_crc32c_check_vector(self):
        self.assertEqual(crc32c(b"123456789"), 0xE3069283)

    def test_corrupted_payload_rejected(self):
        payload = struct.pack("<Iff", 1, 0.045, 0.010)
        crc = crc32c(payload)
        self.assertTrue(valid_record(payload, crc, 1))
        damaged = bytearray(payload)
        damaged[5] ^= 0x04
        self.assertFalse(valid_record(bytes(damaged), crc, 1))

    def test_unknown_schema_rejected(self):
        payload = b"valid bytes"
        self.assertFalse(valid_record(payload, crc32c(payload), 2))

    def test_nonfinite_parameter_rejected(self):
        values = [0.045, 0.010, float("nan"), 0.150]
        self.assertFalse(all(math.isfinite(v) and v >= 0 for v in values))

    def test_reduced_order_speed_loop_sil_tracks_reference(self):
        omega, peak_current, saturated = simulate_reduced_speed_sil()
        self.assertAlmostEqual(omega, 10.0, delta=0.1)
        self.assertLessEqual(peak_current, 2.0 + 1e-9)
        self.assertTrue(saturated)

    def test_reduced_order_sil_current_limit_fault_is_bounded(self):
        omega, peak_current, saturated = simulate_reduced_speed_sil(current_limit=0.25, duration_s=3.0)
        self.assertTrue(math.isfinite(omega))
        self.assertLessEqual(peak_current, 0.25 + 1e-9)
        self.assertTrue(saturated)
        self.assertLess(omega, 10.0)

    def test_temperature_resistance_correction(self):
        self.assertAlmostEqual(0.420 * (1 + 0.00393 * 50), 0.50253, places=8)

    def test_flux_and_torque_constant_convention(self):
        omega_e = 4 * 1200 * 2 * math.pi / 60
        psi = 50.265 / omega_e
        kt_peak = 1.5 * 4 * psi
        self.assertAlmostEqual(psi, 0.1, places=4)
        self.assertAlmostEqual(kt_peak, 0.6, places=4)
        self.assertAlmostEqual(kt_peak * math.sqrt(2), 0.848528, places=5)


if __name__ == "__main__":
    unittest.main()
