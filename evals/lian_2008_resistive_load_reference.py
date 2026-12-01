"""Lian–Perkins–Lehn (2008) DCM sampled-data reference for a three-phase capacitor-input diode bridge with an equivalent resistive DC load. This reduced one-sixth-line-cycle, two-diode DCM model is separate from the six-branch transient MNA and constant-power models. Per-phase source R/L are converted to the two-phase loop (2R, 2L). Pure-Python RK4 and bisection reproduce the published switching-instant benchmark."""
from __future__ import annotations
import math

def _rk4(t,y,h,*,vpeak,w,r,l,c,rl):
    def f(ts,x):
        i,v=x
        theta=math.pi/6+w*ts
        vs=math.sqrt(3)*vpeak*math.cos(theta-math.pi/3)
        return ((vs-2*r*i-v)/(2*l),(i-v/rl)/c)
    k1=f(t,y)
    k2=f(t+h/2,(y[0]+h*k1[0]/2,y[1]+h*k1[1]/2))
    k3=f(t+h/2,(y[0]+h*k2[0]/2,y[1]+h*k2[1]/2))
    k4=f(t+h,(y[0]+h*k3[0],y[1]+h*k3[1]))
    return (y[0]+h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6,
            y[1]+h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6)

def _segment(v0,*,vll,f,r,l,c,rl,dt,return_waveform=False):
    w=2*math.pi*f; vp=math.sqrt(2/3)*vll; p6=1/(6*f); tau=rl*c
    def gap(t):
        return math.sqrt(3)*vp*math.cos(math.pi/6+w*t-math.pi/3)-v0*math.exp(-t/tau)
    lo=0.0
    hi=None
    previous_t=0.0
    previous_gap=gap(previous_t)
    for j in range(1,1001):
        candidate_t=p6*j/1000.0
        candidate_gap=gap(candidate_t)
        if previous_gap<=0.0 and candidate_gap>=0.0:
            lo,hi=previous_t,candidate_t
            break
        previous_t,previous_gap=candidate_t,candidate_gap
    if hi is None:
        raise ValueError("no diode turn-on crossing exists in the 60-degree interval")
    for _ in range(64):
        m=(lo+hi)/2
        if gap(m)>0: hi=m
        else: lo=m
    ton=(lo+hi)/2; bus=v0*math.exp(-ton/tau); i=0.; t=ton; wave=[]
    if return_waveform:
        n=max(1,math.ceil(ton/dt))
        for j in range(n+1):
            x=ton*j/n; v=v0*math.exp(-x/tau); wave.append((x,v,0.,-v/rl))
    toff=None
    while t<p6:
        h=min(dt,p6-t)
        nxt=_rk4(t,(i,bus),h,vpeak=vp,w=w,r=r,l=l,c=c,rl=rl)
        if i>0 and nxt[0]<=0:
            a,b=0.,h
            for _ in range(40):
                m=(a+b)/2
                trial=_rk4(t,(i,bus),m,vpeak=vp,w=w,r=r,l=l,c=c,rl=rl)
                if trial[0]>0: a=m
                else: b=m
            he=(a+b)/2
            i,bus=_rk4(t,(i,bus),he,vpeak=vp,w=w,r=r,l=l,c=c,rl=rl)
            toff=t+he; i=0.
            if return_waveform: wave.append((toff,bus,0.,-bus/rl))
            break
        i,bus=nxt; t+=h
        if return_waveform: wave.append((t,bus,i,i-bus/rl))
    if toff is None: raise ValueError("current did not extinguish in the 60-degree interval")
    bend=bus*math.exp(-(p6-toff)/tau)
    if return_waveform:
        n=max(1,math.ceil((p6-toff)/dt))
        for j in range(1,n+1):
            x=toff+(p6-toff)*j/n; v=bus*math.exp(-(x-toff)/tau); wave.append((x,v,0.,-v/rl))
    return {"ton":ton,"eta":toff-ton,"toff":toff,"vton":v0*math.exp(-ton/tau),
            "bend":bend,"period6":p6,"wave":wave if return_waveform else None}

def _time_weighted_waveform_metrics(rows):
    """Integrate piecewise-linear waveform samples on their actual nonuniform time grid."""
    if len(rows) < 2:
        raise ValueError("at least two waveform samples are required")
    duration = rows[-1][0] - rows[0][0]
    if duration <= 0.0:
        raise ValueError("waveform timestamps must span a positive duration")
    integrals = [0.0, 0.0, 0.0, 0.0]
    for left, right in zip(rows, rows[1:]):
        dt = right[0] - left[0]
        if dt <= 0.0:
            raise ValueError("waveform timestamps must be strictly increasing")
        for column in range(1, 4):
            a, b = left[column], right[column]
            # Exact integral of y and y^2 for the linear segment joining a and b.
            integrals[column] += dt * (a + b) / 2.0
            integrals[0] += 0.0
    squares = [0.0, 0.0, 0.0]
    for left, right in zip(rows, rows[1:]):
        dt = right[0] - left[0]
        for index, column in enumerate((1, 2, 3)):
            a, b = left[column], right[column]
            squares[index] += dt * (a*a + a*b + b*b) / 3.0
    mean_v = integrals[1] / duration
    return {
        "vdc_mean_V": mean_v,
        "rectifier_rms_A": math.sqrt(squares[1] / duration),
        "capacitor_rms_A": math.sqrt(squares[2] / duration),
        "rectifier_mean_A": integrals[2] / duration,
        "capacitor_mean_A": integrals[3] / duration,
        "waveform_duration_s": duration,
        "waveform_integration": "exact piecewise-linear time-weighted integrals on nonuniform event grid",
    }


def _harmonic_summaries(segment_wave, frequency_Hz, step_s):
    """Reconstruct six 60-degree sectors and extract complex space-vector/DC harmonics."""
    period=1.0/frequency_Hz
    period6=period/6.0
    count=max(6000,int(round(period/step_s)))
    dt=period/count
    times=[row[0] for row in segment_wave]
    bus_values=[row[1] for row in segment_wave]
    current_values=[row[2] for row in segment_wave]
    phase_angles=(0.0,2.0*math.pi/3.0,-2.0*math.pi/3.0)
    pairs=((0,1),(0,2),(1,2),(1,0),(2,0),(2,1))
    factors=[]
    for positive,negative in pairs:
        factors.append((2.0/3.0)*(complex(math.cos(phase_angles[positive]),math.sin(phase_angles[positive]))-
                                  complex(math.cos(phase_angles[negative]),math.sin(phase_angles[negative]))))
    current_orders=(-17,-11,-5,1,7,13,19)
    voltage_orders=(6,12,18)
    current_sums={h:0j for h in current_orders}
    voltage_sums={h:0j for h in voltage_orders}
    voltage_dc=0.0
    pointer=0
    previous_sector=-1
    for index in range(count):
        t=index*dt
        sector=min(5,int(t/period6))
        local=t-sector*period6
        if sector!=previous_sector:
            pointer=0
            previous_sector=sector
        while pointer+1<len(times)-1 and times[pointer+1]<local:
            pointer+=1
        t0,t1=times[pointer],times[pointer+1]
        fraction=0.0 if t1==t0 else (local-t0)/(t1-t0)
        bus=bus_values[pointer]+fraction*(bus_values[pointer+1]-bus_values[pointer])
        current=current_values[pointer]+fraction*(current_values[pointer+1]-current_values[pointer])
        voltage_dc+=bus
        space=factors[sector]*current
        angle=2.0*math.pi*frequency_Hz*t
        for h in current_orders:
            phase=h*angle
            current_sums[h]+=space*complex(math.cos(phase),-math.sin(phase))
        for h in voltage_orders:
            phase=h*angle
            voltage_sums[h]+=bus*complex(math.cos(phase),-math.sin(phase))
    current_harmonics={str(h):abs(total)/count for h,total in current_sums.items()}
    dc_harmonics={"0":voltage_dc/count}
    dc_harmonics.update({str(h):2.0*abs(total)/count for h,total in voltage_sums.items()})
    return {"space_vector_current_harmonics_A":current_harmonics,
            "dc_voltage_harmonics_V":dc_harmonics,
            "full_cycle_sample_count":count,
            "full_cycle_sample_step_s":dt}


def solve_lian_2008_dcm(*,line_voltage_rms_V=120*math.sqrt(3),frequency_Hz=60.,
                        phase_resistance_ohm=.001,phase_inductance_H=.1e-3,
                        capacitance_F=1000e-6,load_resistance_ohm=25.,
                        integration_step_s=.25e-6,return_waveform=False):
    vals=(line_voltage_rms_V,frequency_Hz,capacitance_F,load_resistance_ohm,integration_step_s)
    if any(x<=0 for x in vals) or phase_resistance_ohm<0 or phase_inductance_H<=0:
        raise ValueError("invalid source, capacitor, load or timestep")
    def mp(v):
        return _segment(v,vll=line_voltage_rms_V,f=frequency_Hz,r=phase_resistance_ohm,
                        l=phase_inductance_H,c=capacitance_F,rl=load_resistance_ohm,dt=integration_step_s)
    lo,hi=285.,310.; flo=mp(lo)["bend"]-lo; fhi=mp(hi)["bend"]-hi
    if flo*fhi>=0: raise ValueError("periodic fixed point not bracketed")
    for _ in range(56):
        m=(lo+hi)/2; fm=mp(m)["bend"]-m
        if fm*flo>0: lo,flo=m,fm
        else: hi,fhi=m,fm
    boundary=(lo+hi)/2
    s=_segment(boundary,vll=line_voltage_rms_V,f=frequency_Hz,r=phase_resistance_ohm,
               l=phase_inductance_H,c=capacitance_F,rl=load_resistance_ohm,
               dt=integration_step_s,return_waveform=return_waveform)
    out={"load_model":"equivalent_resistive","line_voltage_rms_V":line_voltage_rms_V,
         "phase_voltage_rms_V":line_voltage_rms_V/math.sqrt(3),"frequency_Hz":frequency_Hz,
         "phase_resistance_ohm":phase_resistance_ohm,"phase_inductance_H":phase_inductance_H,
         "capacitance_F":capacitance_F,"load_resistance_ohm":load_resistance_ohm,
         "periodic_bus_boundary_V":boundary,"turn_on_gamma_s":s["ton"],
         "conduction_eta_s":s["eta"],"turn_off_from_reference_s":s["toff"],
         "bus_at_turn_on_V":s["vton"],"bus_boundary_next_V":s["bend"],
         "periodic_residual_V":s["bend"]-boundary,"sixth_period_s":s["period6"],
         "integration_step_s":integration_step_s,
         "reference":"Lian, Perkins & Lehn, IEEE TPWRD 23(2), 2008, Table I",
         "waveform_scope":"one-sixth-period DCM; two conducting diodes; resistive DC load"}
    if return_waveform:
        out["waveform"]=s["wave"]
        rows=s["wave"]
        out["vdc_min_V"]=min(row[1] for row in rows)
        out["vdc_max_V"]=max(row[1] for row in rows)
        out.update(_time_weighted_waveform_metrics(rows))
        out["vdc_ripple_pp_V"]=out["vdc_max_V"]-out["vdc_min_V"]
        out["rectifier_peak_A"]=max(row[2] for row in rows)
        out.update(_harmonic_summaries(rows,frequency_Hz,integration_step_s))
    return out

def iterate_transient_segments(*,initial_bus_V=285.,max_segments=120,tolerance_V=1e-8,**kw):
    if max_segments<1 or tolerance_V<=0: raise ValueError("invalid convergence controls")
    args={"vll":kw.get("line_voltage_rms_V",120*math.sqrt(3)),
          "f":kw.get("frequency_Hz",60.),"r":kw.get("phase_resistance_ohm",.001),
          "l":kw.get("phase_inductance_H",.1e-3),"c":kw.get("capacitance_F",1000e-6),
          "rl":kw.get("load_resistance_ohm",25.),"dt":kw.get("integration_step_s",.25e-6)}
    bus=float(initial_bus_V)
    for n in range(1,max_segments+1):
        s=_segment(bus,**args); nxt=s["bend"]
        if abs(nxt-bus)<=tolerance_V:
            return {"segments":n,"periodic_bus_boundary_V":nxt,"residual_V":nxt-bus,
                    "turn_on_gamma_s":s["ton"],"conduction_eta_s":s["eta"],
                    "bus_at_turn_on_V":s["vton"]}
        bus=nxt
    raise RuntimeError("periodic DCM transient did not converge")
