"""Trace-based semiconductor current and coupled thermal models for AEL-002."""
from __future__ import annotations
import math


def _nn(value: float, name: str) -> None:
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be finite and nonnegative")


def _metrics(values: list[float]) -> dict[str, float]:
    if not values:
        raise ValueError("at least one sample is required")
    return {"rms_A": math.sqrt(sum(x*x for x in values)/len(values)),
            "average_absolute_A": sum(abs(x) for x in values)/len(values),
            "peak_A": max((abs(x) for x in values), default=0.0),
            "conduction_fraction": sum(x != 0 for x in values)/len(values)}


def accumulate_boost_switch_trace(samples: list[dict], sample_period_s: float, histogram_edges_A: list[float] | None = None) -> dict:
    """PWR-01 ideal boost switch/diode partition and gate-edge current extraction."""
    if not math.isfinite(sample_period_s) or sample_period_s <= 0:
        raise ValueError("sample_period_s must be finite and positive")
    if not samples:
        raise ValueError("samples must not be empty")
    sw, diode, events, previous = [], [], [], None
    for index, sample in enumerate(samples):
        current = float(sample["inductor_current_A"])
        _nn(current, "inductor_current_A")
        gate = sample["switch_gate"]
        if not isinstance(gate, bool):
            raise ValueError("switch_gate must be Boolean")
        sw.append(current if gate else 0.0)
        diode.append(current if not gate else 0.0)
        if previous is not None and gate != previous and current > 0:
            events.append({"sample_index": index, "time_s": index*sample_period_s,
                "device": "BOOST_SW", "transition": "turn_on" if gate else "turn_off",
                "event_current_A": current, "source": "trace edge; energy lookup not performed"})
        previous = gate
    result = {"sample_count": len(samples), "window_s": len(samples)*sample_period_s,
            "boost_switch": _metrics(sw), "boost_diode": _metrics(diode),
            "switching_events": events,
            "limitations": ["ideal current partition only", "bridge diodes excluded",
                "Qrr, Coss, deadtime and parasitic commutation excluded"]}
    if histogram_edges_A is not None:
        result["current_histograms"] = {
            "boost_switch": _current_histogram(sw, histogram_edges_A),
            "boost_diode": _current_histogram(diode, histogram_edges_A)}
    return result




def _current_histogram(values_A: list[float], edges_A: list[float]) -> dict:
    if len(edges_A) < 2 or any(not math.isfinite(float(x)) or float(x) < 0 for x in edges_A):
        raise ValueError("histogram edges must contain at least two finite nonnegative values")
    edges = [float(x) for x in edges_A]
    if any(edges[i] >= edges[i+1] for i in range(len(edges)-1)):
        raise ValueError("histogram edges must be strictly increasing")
    counts = [0] * (len(edges)-1)
    underflow = overflow = 0
    for value in values_A:
        current = abs(float(value))
        if current < edges[0]:
            underflow += 1
        elif current > edges[-1]:
            overflow += 1
        else:
            placed = False
            for i in range(len(edges)-1):
                if edges[i] <= current < edges[i+1] or (i == len(edges)-2 and current == edges[i+1]):
                    counts[i] += 1
                    placed = True
                    break
            if not placed:
                overflow += 1
    return {"edges_A": edges, "counts": counts, "underflow_count": underflow,
            "overflow_count": overflow, "sample_count": len(values_A)}


def accumulate_single_phase_bridge_diode_trace(samples: list[dict],
        histogram_edges_A: list[float]) -> dict:
    """Ideal single-phase full-bridge diode allocation.

    line_voltage_V is V(A)-V(B); line_current_A is positive from AC terminal A
    into the bridge. For a passive diode bridge, nonzero current must have the
    same sign as line voltage. D_A_POS and D_B_NEG conduct for positive polarity;
    D_B_POS and D_A_NEG conduct for negative polarity.
    """
    if not samples:
        raise ValueError("samples must not be empty")
    names = ("D_A_POS", "D_B_NEG", "D_B_POS", "D_A_NEG")
    branches = {name: [] for name in names}
    for sample in samples:
        voltage = float(sample["line_voltage_V"])
        current = float(sample["line_current_A"])
        if not math.isfinite(voltage) or not math.isfinite(current):
            raise ValueError("line voltage and current must be finite")
        if current != 0.0 and (voltage == 0.0 or voltage * current <= 0.0):
            raise ValueError("passive bridge current sign must follow line-voltage polarity")
        values = {name: 0.0 for name in names}
        if current > 0:
            values["D_A_POS"] = current
            values["D_B_NEG"] = current
        elif current < 0:
            values["D_B_POS"] = -current
            values["D_A_NEG"] = -current
        for name in names:
            branches[name].append(values[name])
    return {
        "sample_count": len(samples),
        "diode_branches": {name: _metrics(values) for name, values in branches.items()},
        "current_histograms": {name: _current_histogram(values, histogram_edges_A)
                               for name, values in branches.items()},
        "polarity_convention": "Vline=V(A)-V(B); Iline positive A into bridge",
        "limitations": [
            "ideal bridge conduction allocation; commutation overlap and line-inductor dynamics excluded",
            "no reverse recovery for external SiC Schottky is assumed only if exact diode datasheet confirms it",
            "not a thermal or device-rating validation",
        ],
    }

def accumulate_three_phase_leg_currents(samples: list[dict], sample_period_s: float, histogram_edges_A: list[float] | None = None) -> dict:
    """PWR-02 six transistor/six diode separation; positive current is pole-to-AC."""
    if not math.isfinite(sample_period_s) or sample_period_s <= 0:
        raise ValueError("sample_period_s must be finite and positive")
    if not samples:
        raise ValueError("samples must not be empty")
    phases=("U","V","W")
    names=("upper_transistor","upper_diode","lower_transistor","lower_diode")
    branches={f"{p}_{n}":[] for p in phases for n in names}
    phase_values={p:[] for p in phases}
    events=[]; previous=None
    for index,sample in enumerate(samples):
        currents,upper,lower=sample["phase_currents_A"],sample["upper_gates"],sample["lower_gates"]
        if not (len(currents)==len(upper)==len(lower)==3):
            raise ValueError("phase currents and gate arrays must each contain U/V/W")
        for k,p in enumerate(phases):
            current=float(currents[k])
            if not math.isfinite(current): raise ValueError("phase current must be finite")
            ug,lg=upper[k],lower[k]
            if not isinstance(ug,bool) or not isinstance(lg,bool): raise ValueError("gates must be Boolean")
            if ug and lg: raise ValueError(f"shoot-through gate state in {p} leg")
            phase_values[p].append(current)
            values={"upper_transistor":current if ug and current>0 else 0.0,
                    "upper_diode":-current if current<0 and (ug or not lg) else 0.0,
                    "lower_transistor":-current if lg and current<0 else 0.0,
                    "lower_diode":current if current>0 and (lg or not ug) else 0.0}
            for name,value in values.items(): branches[f"{p}_{name}"].append(value)
            if previous is not None:
                pu,pl=previous[0][k],previous[1][k]
                if ug!=pu and current>0:
                    events.append({"sample_index":index,"time_s":index*sample_period_s,
                        "phase":p,"device":"upper_transistor","transition":"turn_on" if ug else "turn_off",
                        "event_current_A":abs(current),"source":"trace edge; energy lookup not performed"})
                if lg!=pl and current<0:
                    events.append({"sample_index":index,"time_s":index*sample_period_s,
                        "phase":p,"device":"lower_transistor","transition":"turn_on" if lg else "turn_off",
                        "event_current_A":abs(current),"source":"trace edge; energy lookup not performed"})
        previous=(list(upper),list(lower))
    result = {"sample_count":len(samples),"window_s":len(samples)*sample_period_s,
        "phase_current_rms_A":{p:_metrics(v)["rms_A"] for p,v in phase_values.items()},
        "device_branches":{n:_metrics(v) for n,v in branches.items()},
        "switching_events":events,
        "limitations":["ideal gate/sign partition; reverse-channel and actual deadtime are device-specific",
            "event current is not Eon/Eoff/Erec/Qrr","driver delay, diode recovery, Coss and parasitics excluded"]}
    if histogram_edges_A is not None:
        result["current_histograms"] = {
            name: _current_histogram(values, histogram_edges_A)
            for name, values in branches.items()
        }
    return result


def simulate_coupled_transient_thermal(power_samples_W: list[list[float]], sample_period_s: float,
        ambient_C: float, r_theta_matrix_K_per_W: list[list[float]], tau_matrix_s: list[list[float]]) -> dict:
    """One-pole N×N source-to-junction thermal transfer matrix; no defaults are supplied."""
    if not math.isfinite(sample_period_s) or sample_period_s<=0: raise ValueError("invalid sample period")
    if not math.isfinite(ambient_C): raise ValueError("ambient_C must be finite")
    if not power_samples_W: raise ValueError("power samples must not be empty")
    n=len(power_samples_W[0])
    if n==0 or any(len(row)!=n for row in power_samples_W): raise ValueError("power matrix must be rectangular")
    if len(r_theta_matrix_K_per_W)!=n or len(tau_matrix_s)!=n: raise ValueError("thermal matrices must match device count")
    if any(len(row)!=n for row in r_theta_matrix_K_per_W+tau_matrix_s): raise ValueError("thermal matrices must be square")
    for row in power_samples_W:
        for x in row: _nn(float(x),"power")
    for i in range(n):
        for j in range(n):
            _nn(float(r_theta_matrix_K_per_W[i][j]),"Rtheta")
            tau=float(tau_matrix_s[i][j])
            if not math.isfinite(tau) or tau<=0: raise ValueError("tau must be finite and positive")
    state=[[0.0]*n for _ in range(n)]; temps=[]
    for powers in power_samples_W:
        row_t=[ambient_C]*n
        for i in range(n):
            rise=0.0
            for j in range(n):
                r=float(r_theta_matrix_K_per_W[i][j]); tau=float(tau_matrix_s[i][j])
                a=math.exp(-sample_period_s/tau)
                state[i][j]=a*state[i][j]+(1-a)*r*float(powers[j])
                rise+=state[i][j]
            row_t[i]=ambient_C+rise
        temps.append(row_t)
    return {"junction_temperature_C":temps,
        "peak_junction_temperature_C":[max(row[i] for row in temps) for i in range(n)],
        "final_junction_temperature_C":temps[-1],"device_count":n,
        "model":"one-pole pairwise coupled thermal response",
        "limitations":["Rtheta/tau are supplied inputs, not inferred properties",
            "one pole per transfer path is reduced order","multi-pole Ztheta, nonlinear interfaces and airflow require refinement"]}


def simulate_coupled_transient_thermal_multipole(power_samples_W: list[list[float]],
        sample_period_s: float, ambient_C: float, transfer_poles: list[list[list[dict]]]) -> dict:
    """N×N source-to-junction thermal transfer with multiple Foster poles per path.

    transfer_poles[i][j] is a nonempty list of {"r_theta_K_per_W", "tau_s"}
    terms describing source-j power to observed junction-i temperature. The
    parameters must come from a documented Ztheta fit / thermal network; no
    default coefficients are supplied. Shared-heatsink cross-paths are included
    only when their measured/fitted transfer terms are explicitly provided.
    """
    if not math.isfinite(sample_period_s) or sample_period_s <= 0:
        raise ValueError("sample_period_s must be finite and positive")
    if not math.isfinite(ambient_C):
        raise ValueError("ambient_C must be finite")
    if not power_samples_W:
        raise ValueError("power samples must not be empty")
    n = len(power_samples_W[0])
    if n == 0 or any(len(row) != n for row in power_samples_W):
        raise ValueError("power samples must be a nonempty rectangular matrix")
    if len(transfer_poles) != n or any(len(row) != n for row in transfer_poles):
        raise ValueError("transfer_poles must be an N×N source-to-junction matrix")
    for row in power_samples_W:
        for power in row:
            _nn(float(power), "power")
    state = []
    for i in range(n):
        state_row = []
        for j in range(n):
            poles = transfer_poles[i][j]
            if not isinstance(poles, list) or not poles:
                raise ValueError("every source-to-junction path needs at least one Foster pole")
            parsed = []
            for pole in poles:
                resistance = float(pole["r_theta_K_per_W"])
                tau = float(pole["tau_s"])
                _nn(resistance, "r_theta_K_per_W")
                if not math.isfinite(tau) or tau <= 0:
                    raise ValueError("tau_s must be finite and positive")
                parsed.append({"r": resistance, "tau": tau, "rise": 0.0})
            state_row.append(parsed)
        state.append(state_row)
    temperatures = []
    for powers in power_samples_W:
        observed = [ambient_C] * n
        for i in range(n):
            rise = 0.0
            for j in range(n):
                for pole in state[i][j]:
                    decay = math.exp(-sample_period_s / pole["tau"])
                    pole["rise"] = decay * pole["rise"] + (1.0 - decay) * pole["r"] * float(powers[j])
                    rise += pole["rise"]
            observed[i] += rise
        temperatures.append(observed)
    return {
        "junction_temperature_C": temperatures,
        "peak_junction_temperature_C": [max(row[i] for row in temperatures) for i in range(n)],
        "final_junction_temperature_C": temperatures[-1],
        "device_count": n,
        "model": "multi-pole N×N Foster source-to-junction transfer",
        "limitations": [
            "all Foster coefficients are caller-supplied; no device defaults",
            "cross-coupling requires measured/fitted shared-heatsink transfer paths",
            "linear thermal superposition assumes fixed material/contact conditions",
            "temperature-dependent semiconductor loss must be iterated externally",
        ],
    }
