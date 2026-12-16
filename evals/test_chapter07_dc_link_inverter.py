import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]



def simulate_three_phase_rectifier_dc_equivalent(
    capacitance_uF=220.0, phase_resistance_ohm=0.20, phase_inductance_mH=0.50,
    diode_drop_V=1.0, load_power_W=1000.0, line_voltage_V=380.0,
    line_frequency_Hz=50.0, timestep_s=2e-6, cycles=8,
):
    """Ideal six-pulse envelope with a lumped line-pair R-L and constant-power load.

    This is a DC-side equivalent model, not a phase-resolved six-diode commutation model.
    """
    capacitance_F = capacitance_uF * 1e-6
    r_eq = 2.0 * phase_resistance_ohm
    l_eq = 2.0 * phase_inductance_mH * 1e-3
    v_peak = line_voltage_V * math.sqrt(2.0)
    omega = 2.0 * math.pi * line_frequency_Hz
    steps = int(cycles / line_frequency_Hz / timestep_s)
    v_dc = v_peak - 2.0 * diode_drop_V
    i_rect = 0.0
    v_samples, i_samples, i_cap_samples = [], [], []

    for index in range(steps):
        time_s = index * timestep_s
        angle = (omega * time_s + math.pi / 6.0) % (math.pi / 3.0) - math.pi / 6.0
        v_rect = v_peak * math.cos(angle)
        di_dt = (v_rect - v_dc - 2.0 * diode_drop_V - r_eq * i_rect) / l_eq
        if i_rect <= 0.0 and di_dt < 0.0:
            di_dt = 0.0
        i_next = max(0.0, i_rect + timestep_s * di_dt)
        v_next = max(1.0, v_dc + timestep_s * (i_next - load_power_W / max(v_dc, 1.0)) / capacitance_F)
        i_rect, v_dc = i_next, v_next

        if time_s >= (cycles - 1.0) / line_frequency_Hz:
            v_samples.append(v_dc)
            i_samples.append(i_rect)
            i_cap_samples.append(i_rect - load_power_W / v_dc)

    count = len(v_samples)
    rms = lambda values: math.sqrt(sum(value * value for value in values) / count)
    i_rect_rms = rms(i_samples)
    i_cap_rms = rms(i_cap_samples)
    return {
        "v_max": max(v_samples),
        "v_min": min(v_samples),
        "ripple_pp": max(v_samples) - min(v_samples),
        "rectifier_peak_A": max(i_samples),
        "rectifier_rms_A": i_rect_rms,
        "diode_rms_A": i_rect_rms / math.sqrt(3.0),
        "line_phase_rms_A": i_rect_rms * math.sqrt(2.0 / 3.0),
        "capacitor_rms_A": i_cap_rms,
        "esr_loss_W": i_cap_rms * i_cap_rms * 0.020,
        "rectifier_average_A": sum(i_samples) / count,
    }


def simulate_three_phase_rectifier_phase_resolved(
    dc_current_A=1.889, phase_resistance_ohm=0.20, phase_inductance_mH=0.50,
    diode_drop_V=1.0, line_voltage_V=380.0, line_frequency_Hz=50.0,
    timestep_s=2e-6, cycles=4, reverse_recovery_charge_C=0.0,
    reverse_recovery_time_s=4e-6,
):
    """Continuous-DC-current six-diode bridge with phase R/L and explicit overlap.

    The DC choke holds Idc approximately constant. During a commutation, two
    diodes in one bridge group conduct and transfer current between phases.
    Reverse recovery is a separate triangular Qrr pulse approximation, not a
    semiconductor charge-control model. It is not the capacitor-input model.
    """
    if dc_current_A <= 0 or phase_inductance_mH <= 0 or timestep_s <= 0:
        raise ValueError("Idc, phase inductance and timestep must be positive")
    if reverse_recovery_charge_C < 0 or reverse_recovery_time_s <= 0:
        raise ValueError("Qrr must be nonnegative and trr positive")

    inductance_H = phase_inductance_mH * 1e-3
    omega = 2.0 * math.pi * line_frequency_Hz
    phase_peak_V = math.sqrt(2.0 / 3.0) * line_voltage_V
    steps = int(round(cycles / line_frequency_Hz / timestep_s))
    upper_phase, lower_phase = 2, 1  # at t=0: phase C is max, B is min
    overlap = None
    overlap_durations = []
    recovery_events = []
    samples = []

    def phase_voltages(time_s):
        return [
            phase_peak_V * math.sin(omega * time_s + phase)
            for phase in (0.0, -2.0 * math.pi / 3.0, 2.0 * math.pi / 3.0)
        ]

    def transfer_slope(time_s, x_A, old_phase, new_phase, group):
        e = phase_voltages(time_s)
        delta_V = (
            e[new_phase] - e[old_phase]
            if group == "upper"
            else e[old_phase] - e[new_phase]
        )
        return (
            delta_V - phase_resistance_ohm * (2.0 * x_A - dc_current_A)
        ) / (2.0 * inductance_H)

    def recovery_current(time_s, start_s):
        if reverse_recovery_charge_C == 0.0:
            return 0.0
        elapsed = time_s - start_s
        if elapsed < 0.0 or elapsed >= reverse_recovery_time_s:
            return 0.0
        peak_A = 2.0 * reverse_recovery_charge_C / reverse_recovery_time_s
        fraction = elapsed / reverse_recovery_time_s
        return peak_A * (2.0 * fraction if fraction <= 0.5 else 2.0 * (1.0 - fraction))

    for index in range(steps):
        time_s = index * timestep_s
        e = phase_voltages(time_s)

        if overlap is None:
            next_upper = max(range(3), key=lambda phase: e[phase])
            next_lower = min(range(3), key=lambda phase: e[phase])
            if next_upper != upper_phase:
                overlap = {
                    "group": "upper", "old": upper_phase, "new": next_upper,
                    "x": 0.0, "start": time_s,
                }
            elif next_lower != lower_phase:
                overlap = {
                    "group": "lower", "old": lower_phase, "new": next_lower,
                    "x": 0.0, "start": time_s,
                }

        if overlap is not None:
            old_phase = overlap["old"]
            new_phase = overlap["new"]
            group = overlap["group"]
            x_A = overlap["x"]
            k1 = transfer_slope(time_s, x_A, old_phase, new_phase, group)
            k2 = transfer_slope(
                time_s + timestep_s / 2.0, x_A + timestep_s * k1 / 2.0,
                old_phase, new_phase, group,
            )
            k3 = transfer_slope(
                time_s + timestep_s / 2.0, x_A + timestep_s * k2 / 2.0,
                old_phase, new_phase, group,
            )
            k4 = transfer_slope(
                time_s + timestep_s, x_A + timestep_s * k3,
                old_phase, new_phase, group,
            )
            next_x = x_A + timestep_s * (k1 + 2*k2 + 2*k3 + k4) / 6.0
            if next_x >= dc_current_A:
                end_s = time_s + timestep_s
                overlap_durations.append((overlap["start"], end_s, group))
                if group == "upper":
                    upper_phase = new_phase
                else:
                    lower_phase = new_phase
                if reverse_recovery_charge_C > 0.0:
                    recovery_events.append((end_s, group, old_phase, new_phase))
                overlap = None
            else:
                overlap["x"] = max(0.0, next_x)

        phase_current = [0.0, 0.0, 0.0]
        upper_diode = [0.0, 0.0, 0.0]
        lower_diode = [0.0, 0.0, 0.0]

        if overlap is None:
            phase_current[upper_phase] = dc_current_A
            phase_current[lower_phase] = -dc_current_A
            upper_diode[upper_phase] = dc_current_A
            lower_diode[lower_phase] = -dc_current_A
            v_rectifier = (
                e[upper_phase] - e[lower_phase]
                - 2.0 * phase_resistance_ohm * dc_current_A
                - 2.0 * diode_drop_V
            )
            is_overlap = False
        elif overlap["group"] == "upper":
            old_phase, new_phase = overlap["old"], overlap["new"]
            x_A = overlap["x"]
            dx_dt = transfer_slope(time_s, x_A, old_phase, new_phase, "upper")
            phase_current[old_phase] = dc_current_A - x_A
            phase_current[new_phase] = x_A
            phase_current[lower_phase] = -dc_current_A
            upper_diode[old_phase] = dc_current_A - x_A
            upper_diode[new_phase] = x_A
            lower_diode[lower_phase] = -dc_current_A
            positive_old = (
                e[old_phase] - phase_resistance_ohm * (dc_current_A - x_A)
                + inductance_H * dx_dt - diode_drop_V
            )
            positive_new = (
                e[new_phase] - phase_resistance_ohm * x_A
                - inductance_H * dx_dt - diode_drop_V
            )
            negative_bus = e[lower_phase] + phase_resistance_ohm * dc_current_A + diode_drop_V
            v_rectifier = (positive_old + positive_new) / 2.0 - negative_bus
            is_overlap = True
        else:
            old_phase, new_phase = overlap["old"], overlap["new"]
            x_A = overlap["x"]
            dx_dt = transfer_slope(time_s, x_A, old_phase, new_phase, "lower")
            phase_current[upper_phase] = dc_current_A
            phase_current[old_phase] = -(dc_current_A - x_A)
            phase_current[new_phase] = -x_A
            upper_diode[upper_phase] = dc_current_A
            lower_diode[old_phase] = -(dc_current_A - x_A)
            lower_diode[new_phase] = -x_A
            positive_bus = e[upper_phase] - phase_resistance_ohm * dc_current_A - diode_drop_V
            negative_old = (
                e[old_phase] + phase_resistance_ohm * (dc_current_A - x_A)
                - inductance_H * dx_dt + diode_drop_V
            )
            negative_new = (
                e[new_phase] + phase_resistance_ohm * x_A
                + inductance_H * dx_dt + diode_drop_V
            )
            v_rectifier = positive_bus - (negative_old + negative_new) / 2.0
            is_overlap = True

        for start_s, group, old_phase, new_phase in recovery_events:
            reverse_A = recovery_current(time_s, start_s)
            if reverse_A:
                if group == "upper":
                    phase_current[old_phase] -= reverse_A
                    phase_current[new_phase] += reverse_A
                    upper_diode[old_phase] -= reverse_A
                    upper_diode[new_phase] += reverse_A
                else:
                    phase_current[old_phase] += reverse_A
                    phase_current[new_phase] -= reverse_A
                    lower_diode[old_phase] += reverse_A
                    lower_diode[new_phase] -= reverse_A

        if time_s >= (cycles - 1.0) / line_frequency_Hz:
            samples.append((
                time_s, v_rectifier, *phase_current, *upper_diode, *lower_diode,
                is_overlap,
            ))

    phase_rms = []
    upper_rms = []
    lower_rms = []
    diode_peak_A = 0.0
    kcl_error_A = 0.0
    for phase in range(3):
        p = [sample[2 + phase] for sample in samples]
        u = [sample[5 + phase] for sample in samples]
        l = [sample[8 + phase] for sample in samples]
        phase_rms.append(math.sqrt(sum(x*x for x in p) / len(p)))
        upper_rms.append(math.sqrt(sum(x*x for x in u) / len(u)))
        lower_rms.append(math.sqrt(sum(x*x for x in l) / len(l)))
        diode_peak_A = max(diode_peak_A, max(abs(x) for x in u), max(abs(x) for x in l))
    kcl_error_A = max(abs(sample[2] + sample[3] + sample[4]) for sample in samples)
    overlap_degrees = [
        (end_s - start_s) * 360.0 * line_frequency_Hz
        for start_s, end_s, _ in overlap_durations
    ]
    final_cycle_overlaps = overlap_degrees[-6:]
    v_values = [sample[1] for sample in samples]
    peak_recovery_A = (
        0.0 if reverse_recovery_charge_C == 0.0
        else 2.0 * reverse_recovery_charge_C / reverse_recovery_time_s
    )
    omega = 2.0 * math.pi * line_frequency_Hz
    overlap_cos = 1.0 - (
        2.0 * omega * inductance_H * dc_current_A
        / (math.sqrt(2.0) * line_voltage_V)
    )
    overlap_cos = max(-1.0, min(1.0, overlap_cos))
    ideal_average_V = (3.0 * math.sqrt(2.0) / math.pi) * line_voltage_V
    average_voltage_estimate_V = (
        ideal_average_V
        - (3.0 * omega * inductance_H / math.pi) * dc_current_A
        - 2.0 * phase_resistance_ohm * dc_current_A
        - 2.0 * diode_drop_V
    )
    return {
        "average_dc_voltage_V": sum(v_values) / len(v_values),
        "minimum_dc_voltage_V": min(v_values),
        "maximum_dc_voltage_V": max(v_values),
        "phase_rms_A": phase_rms,
        "upper_diode_rms_A": upper_rms,
        "lower_diode_rms_A": lower_rms,
        "diode_peak_A": diode_peak_A,
        "overlap_fraction": sum(bool(sample[11]) for sample in samples) / len(samples),
        "overlap_angle_avg_deg": sum(final_cycle_overlaps) / len(final_cycle_overlaps),
        "overlap_angle_analytic_deg": math.degrees(math.acos(overlap_cos)),
        "average_voltage_analytical_V": average_voltage_estimate_V,
        "commutations_per_simulation": len(overlap_durations),
        "overlap_angles_deg": overlap_degrees,
        "phase_kcl_error_A": kcl_error_A,
        "reverse_recovery_peak_A": peak_recovery_A,
        "samples": samples,
    }


def calculate_kolar_pwm_capacitor_rms(
    phase_current_rms_A=5.0, modulation_index=0.8, power_factor_angle_deg=30.0,
):
    """Kolar-Round Eq. (28), with M=Uhat/(0.5*Udc), 0 <= M <= 2/sqrt(3)."""
    phi = math.radians(power_factor_angle_deg)
    m = modulation_index
    factor = 2.0 * m * (
        math.sqrt(3.0) / (4.0 * math.pi)
        + math.cos(phi) ** 2 * (math.sqrt(3.0) / math.pi - 9.0 * m / 16.0)
    )
    if factor < 0.0:
        raise ValueError("Operating point is outside the equation's valid range")
    return phase_current_rms_A * math.sqrt(factor)


def simulate_svpwm_dc_link_ripple(
    modulation_index=0.8, phase_current_rms_A=5.0, power_factor_angle_deg=30.0,
    output_frequency_Hz=50.0, switching_frequency_Hz=6400.0,
    samples_per_carrier=128,
):
    """Ideal center-aligned min/max-injection PWM current waveform and selected FFT bins."""
    carrier_periods = int(round(switching_frequency_Hz / output_frequency_Hz))
    sample_count = carrier_periods * samples_per_carrier
    phase_peak_A = math.sqrt(2.0) * phase_current_rms_A
    phi = math.radians(power_factor_angle_deg)
    inverter_input_current = []
    for index in range(sample_count):
        time_s = index / (sample_count * output_frequency_Hz)
        theta = 2.0 * math.pi * output_frequency_Hz * time_s
        phase_refs = [
            modulation_index * math.sin(theta + phase)
            for phase in (0.0, -2.0 * math.pi / 3.0, 2.0 * math.pi / 3.0)
        ]
        common_mode = -0.5 * (max(phase_refs) + min(phase_refs))
        duties = [0.5 + 0.5 * (reference + common_mode) for reference in phase_refs]
        carrier_phase = (index % samples_per_carrier) / samples_per_carrier
        carrier = 2.0 * carrier_phase if carrier_phase < 0.5 else 2.0 * (1.0 - carrier_phase)
        phase_currents = [
            phase_peak_A * math.sin(theta + phase - phi)
            for phase in (0.0, -2.0 * math.pi / 3.0, 2.0 * math.pi / 3.0)
        ]
        inverter_input_current.append(sum(
            phase_currents[phase] if carrier < duties[phase] else 0.0
            for phase in range(3)
        ))
    mean_current_A = sum(inverter_input_current) / sample_count
    capacitor_current = [value - mean_current_A for value in inverter_input_current]
    pwm_rms_A = math.sqrt(sum(value*value for value in capacitor_current) / sample_count)
    spectrum_bins = []
    for bin_index in (125, 131, 256, 512):
        real = 0.0
        imag = 0.0
        for sample_index, value in enumerate(capacitor_current):
            angle = 2.0 * math.pi * bin_index * sample_index / sample_count
            real += value * math.cos(angle)
            imag -= value * math.sin(angle)
        peak_A = 2.0 * math.hypot(real, imag) / sample_count
        spectrum_bins.append((
            bin_index * output_frequency_Hz,
            peak_A / math.sqrt(2.0),
        ))
    return {
        "mean_dc_current_A": mean_current_A,
        "pwm_capacitor_rms_A": pwm_rms_A,
        "spectrum_rms_A": spectrum_bins,
        "sample_count": sample_count,
    }


def combine_separated_ripple_bands(low_frequency_rms_A, pwm_frequency_rms_A):
    """Quadrature sum, valid when the two ripple spectra do not overlap/correlate."""
    return math.sqrt(low_frequency_rms_A**2 + pwm_frequency_rms_A**2)


def calculate_multifrequency_esr_loss(ripple_components):
    """Sum (I_k,rms squared) times ESR(f_k,T); caller supplies series-specific ESRs."""
    return sum(current_A**2 * esr_ohm for current_A, esr_ohm in ripple_components)



class Chapter07DcLinkInverterContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chapter = (ROOT / "docs/academy/07-dc-link-and-three-phase-inverter.md").read_text(encoding="utf-8")

    def test_equations_are_plain_text_and_reading_cards_are_present(self):
        for token in (chr(92) + "(", chr(92) + ")", chr(92) + "[", chr(92) + "]",
                      chr(92) + "frac", chr(92) + "sqrt", chr(92) + "begin",
                      chr(92) + "end", "$$", "$"):
            with self.subTest(token=token):
                self.assertNotIn(token, self.chapter)
        self.assertEqual(self.chapter.count("**읽기 카드 "), 31)
        self.assertIn("**식:** E_C = ½ × C × V²", self.chapter)
        self.assertIn("**식:** V_LL,rms,max,SVPWM = V_DC / √2", self.chapter)
        self.assertIn("**읽기 카드 18 — 삼상 6펄스 정류 평균 DC 전압**", self.chapter)
        self.assertIn("**읽기 카드 22 — 커패시터 ESR 열손실**", self.chapter)
        self.assertIn("**읽기 카드 23 — 연속전류 6펄스 정류 commutation overlap 각도**", self.chapter)
        self.assertIn("**읽기 카드 24 — 다중 주파수 ESR 발열**", self.chapter)
        self.assertIn("**읽기 카드 25 — 제조사 기준 주파수 리플전류 환산**", self.chapter)
        self.assertIn("**읽기 카드 26 — 리플전류에 따른 코어 온도 상승 근사**", self.chapter)
        self.assertIn("P_ESR,total ≈ Σ_k [ I_C,rms,k² × ESR(f_k,T_core) ]", self.chapter)
        self.assertIn("V_DC,avg=(3√2/π)×V_LL≈1.3505×V_LL", self.chapter)

    def test_separate_ix7_ac_input_variants_and_boostxl_boundary(self):
        for token in ("LS메카피온 iX7 series", "단상 220 VAC 입력 변형", "삼상 380 VAC 입력 변형",
                      "한 SKU가 두 입력을 모두 지원한다고 가정하지 않는다",
                      "12–60 VDC", "24–48 VDC", "NO STACK / NO POWER"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("220 VAC 단상은 약 311 V", self.chapter)
        self.assertIn("380 VAC 선간 삼상은 약 537 V", self.chapter)

    def test_rectifier_topologies_and_ripple_frequencies_are_distinguished(self):
        for token in ("단상 전파 브리지", "삼상 6펄스 브리지", "1.35 × V_LL",
                      "100 Hz", "300 Hz", "PFC", "AFE"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("V_peak,3ph = √2 × V_LL", self.chapter)

    def test_dc_link_sizing_examples_are_reproducible(self):
        for token in ("931 µF", "237 µF", "8.564 ms", "3.333 ms",
                      "295.57 V", "523.97 V", "3.383 A", "1.909 A"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)
        self.assertIn("C ≥ 2 × ΔE / (V_high² − V_low²)", self.chapter)

    def test_two_level_inverter_and_modulation_limits_are_explicit(self):
        for token in ("000", "100", "110", "010", "011", "001", "101", "111",
                      "0.6124 × V_DC", "0.7071 × V_DC", "2 / √3 ≈ 1.1547",
                      "T₁ + T₂ + T₀ = T_s"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)

    def test_deadtime_loss_precharge_discharge_and_regeneration_are_covered(self):
        for token in ("|ΔV_avg| ≈ V_DC × t_dead × f_s", "P_cond", "P_sw",
                      "P_gate", "τ = R × C", "E_charge = ½ × C × V_bus²",
                      "V(t) = V_0 × e^(−t/(R×C))",
                      "ΔE_mech = ½ × J × (ω₁² − ω₂²)",
                      "P_R = V_bus² / R_brake", "SLVAF66"):
            with self.subTest(token=token):
                self.assertIn(token, self.chapter)


    def test_regenerative_dc_link_energy_budget_is_conservative(self):
        capacitance_F = 470e-6
        initial_voltage_V = 500.0
        bus_regen_J = 20.0
        load_J = 0.0
        losses_J = 0.0
        other_sink_J = 0.0
        delta_capacitor_energy_J = bus_regen_J - load_J - losses_J - other_sink_J
        final_voltage_V = math.sqrt(
            initial_voltage_V**2 + 2.0 * delta_capacitor_energy_J / capacitance_F
        )
        allowed_energy_J = 0.5 * capacitance_F * (550.0**2 - initial_voltage_V**2)
        excess_energy_J = bus_regen_J - allowed_energy_J

        self.assertAlmostEqual(0.5 * capacitance_F * initial_voltage_V**2, 58.75, places=9)
        self.assertAlmostEqual(final_voltage_V, 578.8837387, places=6)
        self.assertAlmostEqual(allowed_energy_J, 12.3375, places=9)
        self.assertAlmostEqual(excess_energy_J, 7.6625, places=9)
        net_with_other_paths_J = 20.0 - 4.0 - 3.0 - 2.0
        self.assertLess(net_with_other_paths_J, bus_regen_J)
        for token in (
            "ΔE_C = E_bus,regen − E_load − E_loss − E_other_sink",
            "V₂ = √(V₁² + 2×ΔE_C/C)",
            "문제 7은 이 항목들을 모두 0으로 둔 보수적인 커패시터 단독 흡수 가정이다",
        ):
            with self.subTest(energy_balance=token):
                self.assertIn(token, self.chapter)

    def test_three_phase_rectifier_envelope_capacitor_model(self):
        v_peak = 380.0 * math.sqrt(2.0)
        frequency = 50.0
        power = 1000.0
        dt = 2e-6
        duration = 0.12
        steps = int(duration / dt)

        def ripple_for_capacitance(cap_uF):
            capacitance = cap_uF * 1e-6
            v_cap = v_peak
            v_min = float("inf")
            v_max = 0.0
            for index in range(steps):
                time_s = index * dt
                angle = (2.0 * math.pi * frequency * time_s + math.pi / 6.0) % (math.pi / 3.0) - math.pi / 6.0
                v_rectified = v_peak * math.cos(angle)
                v_discharge = math.sqrt(max(v_cap * v_cap - 2.0 * power * dt / capacitance, 0.0))
                v_cap = max(v_rectified, v_discharge)
                if time_s >= duration - 0.02:
                    v_min = min(v_min, v_cap)
                    v_max = max(v_max, v_cap)
            return (v_max - v_min) / v_max, v_min, v_max

        low, high = 100.0, 220.0
        for _ in range(20):
            middle = (low + high) / 2.0
            ripple, _, _ = ripple_for_capacitance(middle)
            if ripple > 0.05:
                low = middle
            else:
                high = middle

        ripple, v_min, v_max = ripple_for_capacitance(high)
        self.assertAlmostEqual(high, 157.0, delta=0.15)
        self.assertAlmostEqual(ripple, 0.05, delta=1e-5)
        self.assertAlmostEqual(v_max, 537.40, delta=0.02)
        self.assertAlmostEqual(v_min, 510.53, delta=0.05)


    def test_finite_source_impedance_rectifier_model_current_and_esr_metrics(self):
        result = simulate_three_phase_rectifier_dc_equivalent()
        self.assertAlmostEqual(result["v_max"], 538.4293, delta=0.03)
        self.assertAlmostEqual(result["v_min"], 521.0827, delta=0.03)
        self.assertAlmostEqual(result["rectifier_peak_A"], 7.1097, delta=0.03)
        self.assertAlmostEqual(result["rectifier_rms_A"], 3.2189, delta=0.03)
        self.assertAlmostEqual(result["diode_rms_A"], 1.8584, delta=0.03)
        self.assertAlmostEqual(result["line_phase_rms_A"], 2.6282, delta=0.03)
        self.assertAlmostEqual(result["capacitor_rms_A"], 2.6065, delta=0.03)
        self.assertAlmostEqual(result["esr_loss_W"], 0.1359, delta=0.005)

    def test_source_impedance_and_diode_drop_sensitivity(self):
        base = simulate_three_phase_rectifier_dc_equivalent()
        low_inductance = simulate_three_phase_rectifier_dc_equivalent(phase_inductance_mH=0.10)
        high_inductance = simulate_three_phase_rectifier_dc_equivalent(phase_inductance_mH=1.00)
        low_resistance = simulate_three_phase_rectifier_dc_equivalent(phase_resistance_ohm=0.05)
        high_resistance = simulate_three_phase_rectifier_dc_equivalent(phase_resistance_ohm=0.50)
        higher_diode_drop = simulate_three_phase_rectifier_dc_equivalent(diode_drop_V=1.50)

        self.assertGreater(low_inductance["rectifier_peak_A"], base["rectifier_peak_A"])
        self.assertGreater(low_inductance["capacitor_rms_A"], base["capacitor_rms_A"])
        self.assertLess(high_inductance["rectifier_peak_A"], base["rectifier_peak_A"])
        self.assertGreater(low_resistance["rectifier_peak_A"], high_resistance["rectifier_peak_A"])
        self.assertLess(higher_diode_drop["v_max"], base["v_max"])
        self.assertAlmostEqual(3.0 * (2.0 * math.pi * 50.0) * 0.0005 / math.pi * base["rectifier_average_A"], 0.2833, delta=0.005)
        overlap_cos = 1.0 - (2.0 * (2.0 * math.pi * 50.0) * 0.0005 * base["rectifier_average_A"]) / (math.sqrt(2.0) * 380.0)
        overlap_angle_deg = math.degrees(math.acos(overlap_cos))
        self.assertAlmostEqual(overlap_angle_deg, 2.6927, delta=0.01)


    def test_phase_resolved_six_diode_continuous_current_commutation(self):
        result = simulate_three_phase_rectifier_phase_resolved()
        self.assertEqual(result["commutations_per_simulation"], 24)
        self.assertGreater(result["overlap_fraction"], 0.04)
        self.assertAlmostEqual(result["overlap_angle_avg_deg"], 2.688, delta=0.06)
        self.assertAlmostEqual(result["overlap_angle_analytic_deg"], 2.6927, delta=0.01)
        self.assertAlmostEqual(result["average_dc_voltage_V"], 510.1595, delta=0.05)
        self.assertAlmostEqual(result["average_voltage_analytical_V"], 510.1412, delta=0.02)
        self.assertAlmostEqual(result["upper_diode_rms_A"][0], 1.0873, delta=0.01)
        self.assertAlmostEqual(result["lower_diode_rms_A"][1], 1.0873, delta=0.01)
        self.assertLess(result["phase_kcl_error_A"], 1e-9)
        self.assertIn("커패시터 입력", self.chapter)
        self.assertIn("DC 초크", self.chapter)

    def test_phase_resolved_reverse_recovery_qrr_pulse_is_explicitly_illustrative(self):
        ideal = simulate_three_phase_rectifier_phase_resolved()
        recovered = simulate_three_phase_rectifier_phase_resolved(
            reverse_recovery_charge_C=1e-6, reverse_recovery_time_s=4e-6,
        )
        self.assertAlmostEqual(recovered["reverse_recovery_peak_A"], 0.5, delta=1e-12)
        self.assertAlmostEqual(recovered["diode_peak_A"], ideal["diode_peak_A"] + 0.5, delta=0.002)
        self.assertGreater(recovered["upper_diode_rms_A"][0], ideal["upper_diode_rms_A"][0])
        self.assertLess(recovered["phase_kcl_error_A"], 1e-9)
        self.assertIn("Q_rr", self.chapter)
        self.assertIn("부품 선정값이 아니다", self.chapter)

    def test_pwm_band_capacitor_current_matches_kolar_and_fft_bins(self):
        result = simulate_svpwm_dc_link_ripple()
        analytical = calculate_kolar_pwm_capacitor_rms()
        self.assertAlmostEqual(result["mean_dc_current_A"], 3.6814, delta=0.01)
        self.assertAlmostEqual(result["pwm_capacitor_rms_A"], 2.9228, delta=0.01)
        self.assertAlmostEqual(result["pwm_capacitor_rms_A"], analytical, delta=0.01)
        self.assertAlmostEqual(result["spectrum_rms_A"][0][1], 0.4434, delta=0.005)
        self.assertAlmostEqual(result["spectrum_rms_A"][1][1], 0.4443, delta=0.005)
        self.assertAlmostEqual(result["spectrum_rms_A"][2][1], 2.2818, delta=0.01)
        self.assertAlmostEqual(result["spectrum_rms_A"][3][1], 0.9046, delta=0.01)
        combined = combine_separated_ripple_bands(2.6065, result["pwm_capacitor_rms_A"])
        self.assertAlmostEqual(combined, 3.9175, delta=0.01)
        self.assertAlmostEqual(2.6065 + result["pwm_capacitor_rms_A"], 5.5293, delta=0.01)
        self.assertIn("5.529", self.chapter)

    def test_multifrequency_esr_and_frequency_correction_arithmetic(self):
        result = simulate_svpwm_dc_link_ripple()
        pwm_rms = result["pwm_capacitor_rms_A"]
        combined = combine_separated_ripple_bands(2.6065, pwm_rms)
        illustrative_loss = calculate_multifrequency_esr_loss([
            (2.6065, 0.020), (pwm_rms, 0.020),
        ])
        self.assertAlmostEqual(combined, 3.9175, delta=0.01)
        self.assertAlmostEqual(illustrative_loss, combined**2 * 0.020, delta=1e-9)
        # Manufacturer Kf values are deliberately not invented or selected here.
        self.assertIn("K_f", self.chapter)
        self.assertIn("시리즈", self.chapter)
        self.assertIn("T_core≈T_amb+ΔT_core", self.chapter)
        self.assertIn("T_can≈T_amb+P_ESR,total×R_th,can-amb", self.chapter)


    def test_pwm_command_and_independent_hardware_protection_are_separated(self):
        self.assertIn("13.1 MCU PWM", self.chapter)
        self.assertIn("독립 차단 경로", self.chapter)
        self.assertIn("pinmux PASS ≠ electrical interface PASS", self.chapter)
        self.assertIn("Trip Zone", self.chapter)
        self.assertIn("GPIO10", self.chapter)
        self.assertIn("MCAN", self.chapter)

    def test_vendor_examples_are_not_misrepresented_as_ael002_ratings(self):
        self.assertIn("DRV8302는 본 장에서 기능 설명용 저전압 부품 사례일 뿐 iX7 제품 부품 후보가 아니다", self.chapter)
        self.assertIn("AEL-002의 부품 선정값이 아니다", self.chapter)
        self.assertIn("TBD", self.chapter)


    def test_regenerative_energy_headroom_equations_are_plain_text(self):
        section = self.chapter.split("## 07.1 회생 에너지:", 1)[1]
        self.assertIn("E_C = 0.5 × C × V_DC²", section)
        self.assertIn("ΔE_C = 0.5 × C × (V_MAX² − V_INITIAL²)", section)
        self.assertIn("E_REGEN = P × t = 500 J", section)
        self.assertIn("432.5 J", section)
        self.assertIn("700 V는 계산 예시용 sweep 가정", section)


if __name__ == "__main__":
    unittest.main()
