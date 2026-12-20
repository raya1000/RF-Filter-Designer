# -*- coding: utf-8 -*-
"""
Created on Sat Nov 15 20:14:34 2025

@author: wb6tpu

RF_filter_LC_designer_rev69.py
12/12/2026 VERSION 69

Developed by Ray Anderson WB6TPU with assistance from Claude.ai
wb6tpu@gmail.com


    Copyright (C) 2026  Raymond E. Anderson

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.



------------------------------------------------------------------------------




Chebychev and Bessel prototype values fixed.
rev45: S21 (dB) axis autoscales down to the lowest point of the curve (was fixed at -60 dB).
rev46: uSimmics .sch notes are written as one Text painting per line (uSimmics does not interpret \\n).
rev47: Step Response tab - step, impulse and carrier-step (RF envelope) responses of S21 / S11 / S22
       from the exact S-parameters, TDR impedance, rise / delay / overshoot / settling, CSV export.
rev48: Legendre (optimum L) and inverse Chebyshev (Chebyshev type II) responses. Custom
       prototypes may also have (L, C) tanks at series positions.
rev49: schematic annotates the notch frequency of every trap / tank (Cauer, inverse Chebyshev),
       as in diplexer.py.
rev50: frequency-response legend goes to the corner / edge that hides the fewest curve points
       (Matplotlib 'best' could put it over the passband of Gaussian / inverse Chebyshev designs).
rev51: element voltages and currents - worst-case (maximum) peak / rms voltage, current and loss
       of every part over the frequency range, for a drive power in W or dBm and a load given
       as the design termination, R + jX or a Touchstone file.
rev52: revision number and date shown in the window title.
rev53: markers can be dragged with the mouse (double-click adds one, right-click removes it), on the
       main plot and on the Monte Carlo plot; Monte Carlo Markers tab with the spread (nominal,
       mean, sigma, min, max) at every marker - the response at a frequency marker, the crossing
       frequency of a level marker - drawn as min-max bars on the plot.
rev54: component table lists the exact, E24, E48 and E96 values of every part; clicking a column
       heading makes those values active (marked with a dot); the schematic shows the active values
       with the E-series tolerance (e.g. 68 nH ±5%).
rev55: the exact value of a part can be typed in (double-click a value in the component table, or
       right-click it); 'Restore calculated' (or right-click > Restore all calculated values)
       returns to the synthesized values. Edited values are marked ✎ and saved in the design file.
rev56: schematic shows the part values (exact or E-series) far more often: the label room is taken
       from the actual drawing, labels of horizontal parts may put name and value on one line, IN /
       OUT sit beside the ports, and the drawing is checked for overlapping labels (largest font
       that fits); names only when values would be smaller than 6 pt.
rev57: markers on the Volts & Amps (element voltage / current) plot: taken from the main window,
       dragged with the mouse, added by double-click, removed by right-click; readout table of
       the peak voltage and current of every plotted part at each marker.
rev58: Smith Chart tab - S11 and / or S22 (selectable), optional admittance grid and VSWR circle,
       markers, frequency range, cursor readout (Γ, return loss, Z, VSWR).
rev59: Group Delay tab (delay vs frequency, S21 on a second axis, markers, delay statistics over the
       pass band or a chosen band); S-Parameter Table tab (S11 S21 S12 S22 in dB / mag / real-imag,
       group delay, VSWR, Zin; chosen range and points; marker rows; copy / CSV / Touchstone).
rev60: schematic moved to its own tab (more room for the response plots on the main tab).
rev61: one part editor for the value and the Q (as in diplexer.py), opened by a double-click
       anywhere on a part's row.
rev62: the Q column of the parts table widens to fit its entries (an edited Q such as "150 *"
       was clipped).
rev63: live plot readout on every plot (as in mergenscope): a dashed cursor line follows the
       mouse and a box lists each trace's value there, with dots on the traces (Smith charts:
       nearest point, with Z and VSWR).  View > Live plot readout turns it off.
rev64: the live readout of the Frequency Response plot lists the traces of all its panels at once
       (S21 and S11 together, plus phase, delay, VSWR, Zin when shown), wherever the mouse is.
rev65: live readout box in every panel at once (Frequency Response and Volts & Amps): the S21 panel's
       box shows only S21 data, the S11 box only S11, the Voltage box the voltages, the Current box
       the currents.
rev66: analysis Start / Stop frequency and Auto moved from the plot settings bar to the Input
       Parameters frame (below Topology).
rev67: marker table: double-click a marker's Freq (MHz) cell to type a new frequency in place
       (Enter applies, Esc cancels); double-clicking Set by edits the marker's setting.
rev68: analysis range as multiples of fc / f0 (user multipliers, default 0.01-10 low/high-pass,
       0.1-10 band) or as start / stop MHz; sweep resolution as a number of points (default
       1001) or a frequency step (MHz, linear spacing). Both are saved with the design.
rev69: "dB scale..." - user dB/division and top level for the S21 and S11 panels (main and Monte
       Carlo plots; 10 divisions); Tune window: arrow keys tune (Up/Down = step, Shift or Page
       Up/Down = 10 steps, Left/Right = previous/next part).
rev44: uSimmics 5.9 / QucsStudio schematic export (.sch), from usimmics_sch.py.
rev43: singly terminated filters (resistor at the source with the output open / shorted, or an
       ideal source driving a resistive load) for every response, ladder and coupled form.
rev42: LTspice .asc export includes an active .net I(RL) V1 directive (S, Y, H and Z parameters).
rev41: SPICE netlist notes the LTspice .net I(RLOAD) V1 directive (S, Y, H and Z parameters).
rev40: limit lines (spec masks, limit-set files, PASS/FAIL on the plots); Monte Carlo statistics
       table, S11 / mask yield and component sensitivity (least-squares), as in diplexer.py.
rev39: plot markers M1-M6 (frequency or level, e.g. S21=-3) with exact readout table, as in
       diplexer.py.
rev38: E96 (1%) standard part values added to the Parts selector.
rev37: LTspice .asc: an inductor that closes a loop of inductors (e.g. shunt L - series L -
       shunt L via ground) gets Rser=1m; Rser=0 there made an over-defined circuit matrix.
rev36: SPICE export can also write a fully wired LTspice schematic (.asc).
rev35: part values exact or nearest E24 (5%) / E48 (2%) for analysis, schematic, netlist and
       Touchstone; exact-value table column and dashed exact-response overlay.
rev34: Monte Carlo tolerance analysis (per-part or global tolerance, uniform / Gaussian,
       S21 / S11 / group delay, all curves or min-max extremes, edge statistics).
rev33: SPICE netlist starts with a comment line (LTspice does not treat line 1 as a title).
rev32: even orders (2-12); even Chebyshev/Cauer with unequal load (exact / type B) or
       equal terminations (modified Chebyshev / Cauer type C); unequal-termination analysis.
rev31: design save / recall (File menu, JSON .lcd file).
rev30: coupled-resonator band-pass forms - nodal capacitor, nodal inductor, mesh capacitor coupled.
rev29: Tune mode - mouse-wheel tuning of part values or design parameters with live plots.
rev28: Smith chart of S11 (selectable).
rev27: start-up placeholder plots laid out like real ones; layout re-applied on window resize.
rev26: input impedance plots autoscale to the data.
rev25: input impedance plots - |Zin|, Zin phase, Re(Zin), Im(Zin).
rev24: band-stop filters; band-edge markers at the exact (geometric) edges.
rev23: finite component Q (global and per part) in the analysis, SPICE and Touchstone.
rev22: selectable plot curves - S21/S11 magnitude and phase, group delay, VSWR.
rev21: Touchstone (.s2p) export of the calculated S-parameters.
rev20: SPICE netlist export of the displayed filter.
rev19: Gaussian, Gaussian to 12 dB and Cauer (elliptic) responses; general
       resonant-arm network model (traps/tanks) for simulation and schematics.
rev18: plot settings - start/stop frequency, log/linear X axis, dB/linear Y axis.
rev17: selectable T (series-first) or Pi (shunt-first) topology.
rev16: component value formatting improved (no pH; prefix keeps 1-999 range).
rev15: schematic drawing rewritten - grid layout, continuous wiring,
       labels kept clear of symbols, auto font size.
"""

import math
import itertools
import json
import os
import datetime
import re
import copy
from dataclasses import dataclass, field
from typing import Optional
import time
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Program revision and date, shown in the window title (update with every revision)
APP_REVISION = "rev69"
APP_DATE = "12/12/2026"


def app_title(design_file=None):
    """Main window title: program name, revision and date (and the open design file)"""
    base = f"RF Filter LC Designer {APP_REVISION} ({APP_DATE})"
    if design_file:
        return f"{base} - {design_file}"
    return (f"{base} with Frequency Response -- developed by Ray Anderson WB6TPU "
            "with assistance from Claude.ai")

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import matplotlib.patches as patches

def calculate_butterworth_prototype(n):
    """
    Calculate Butterworth prototype values for order n
    
    Parameters:
    -----------
    n : int
        Filter order (must be odd: 3, 5, 7, etc.)
    
    Returns:
    --------
    list : Prototype g-values
    """
    g_values = []
    for k in range(1, n + 1):
        g_k = 2 * math.sin((2 * k - 1) * math.pi / (2 * n))
        g_values.append(g_k)
    return g_values

def calculate_chebyshev_prototype(n, ripple_db):
    """
    Calculate Chebyshev prototype values for order n and ripple
    
    Parameters:
    -----------
    n : int
        Filter order (must be odd: 3, 5, 7, etc.)
    ripple_db : float
        Passband ripple in dB (e.g., 0.5, 1.0, 3.0)
    
    Returns:
    --------
    list : Prototype g-values
    """
    # Convert ripple to epsilon
    epsilon = math.sqrt(10**(ripple_db / 10) - 1)
    
    # Calculate beta
    beta = math.sinh(math.asinh(1 / epsilon) / n)
    
    g_values = []
    for k in range(1, n + 1):
        # Calculate a_k and b_k
        theta_k = (2 * k - 1) * math.pi / (2 * n)
        a_k = math.sin(theta_k)
        b_k = beta**2 + math.sin(k * math.pi / n)**2  # b_k = gamma^2 + sin^2(k*pi/n)
        
        if k == 1:
            g_k = 2 * a_k / beta
        else:
            g_prev = g_values[-1]
            g_k = 4 * a_prev * a_k / (b_prev * g_prev)
        
        g_values.append(g_k)
        a_prev = a_k
        b_prev = b_k
    
    return g_values

def calculate_bessel_prototype(n):
    """
    Calculate Bessel (maximally flat delay) prototype values for order n
    
    Parameters:
    -----------
    n : int
        Filter order (must be odd: 3, 5, 7, etc.)
    
    Returns:
    --------
    list : Prototype g-values
    """
    # Bessel prototype values (pre-calculated for common orders)
    # Equal-terminated (Rs = RL = 1 ohm) ladder, normalized to -3 dB at 1 rad/s.
    # Bessel ladders are NOT symmetric; g1 is the element next to the source.
    bessel_values = {
        3:  [2.2034, 0.9705, 0.3374],
        5:  [2.2582, 1.1110, 0.8040, 0.5072, 0.1743],
        7:  [2.2659, 1.1052, 0.8690, 0.7020, 0.5249, 0.3259, 0.1106],
        9:  [2.2649, 1.0863, 0.8639, 0.7407, 0.6306, 0.5108, 0.3770, 0.2313, 0.0780],
        11: [2.2635, 1.0711, 0.8479, 0.7386, 0.6574, 0.5774, 0.4898, 0.3927, 0.2871, 0.1749, 0.0588]
    }
    
    if n in bessel_values:
        return bessel_values[n]
    if 2 <= n <= 12:
        # other orders: synthesized from the Bessel polynomial (reproduces the table above)
        c = [math.factorial(2 * n - k) / (2 ** (n - k) * math.factorial(k) * math.factorial(n - k))
             for k in range(n + 1)]                    # coefficient of s^k of the Bessel polynomial
        return ladder_from_poles(np.roots(c[::-1]))
    raise ValueError(f"Bessel prototype values not available for order {n}. Available orders: 2-12")

# ---------------------------------------------------------------------------
# Ladder synthesis helpers (used for Gaussian, Gaussian to 12 dB and Cauer)
#
# Equal terminations (Rs = RL = 1 ohm). S21 = N(s)/A(s). The reflection
# polynomial F satisfies F(s)F(-s) = A(s)A(-s) - N(s)N(-s) and the input
# impedance of the ladder is Zin = (A + F)/(A - F). Element values are then
# extracted from Zin (continued fraction for all-pole types, zero-shifting
# for Cauer).
# ---------------------------------------------------------------------------

def _poly_neg_s(c):
    """Coefficients (high->low) of p(-s) given those of p(s)"""
    n = len(c) - 1
    return np.array([ci * (-1) ** (n - i) for i, ci in enumerate(c)])


def _trim(c, tol=1e-12):
    """Drop leading (high-order) coefficients that are numerically zero"""
    c = np.atleast_1d(np.array(c, dtype=float))
    scale = max(np.max(np.abs(c)), 1e-300)
    i = 0
    while i < len(c) - 1 and abs(c[i]) < tol * scale:
        i += 1
    return c[i:]


def _lhp_from_y(y):
    """s = -sqrt(y) with Re(s) <= 0"""
    r = np.sqrt(complex(y))
    return -r if r.real > 0 else r


def _reflection_poly_allpole(A, N):
    """
    Reflection polynomial F (F(s)F(-s) = A(s)A(-s) - N(s)N(-s)) for an all-pole
    response, left-half-plane zeros. E is even in s, so its roots are found in
    y = s^2 (half the degree - much better conditioned at high orders); zeros at
    s = 0 are stripped exactly.
    """
    E = np.polysub(np.polymul(A, _poly_neg_s(A)), np.polymul(N, _poly_neg_s(N)))
    E = _trim(E, 1e-13)
    n = len(A) - 1
    Ey = np.array(E[0::2], dtype=float)            # E(s) = Ey(s^2)
    scale = np.max(np.abs(Ey))
    m0 = 0
    while m0 < len(Ey) - 1 and abs(Ey[-1 - m0]) < 1e-12 * scale:
        m0 += 1                                     # y^m0 factor -> s^(2 m0) -> F has s^m0
    Ey = Ey[:len(Ey) - m0]
    ys = np.roots(Ey) if len(Ey) > 1 else np.array([])
    tol = 1e-6 * max(1.0, np.max(np.abs(ys)) if len(ys) else 1.0)
    axis = sorted([y for y in ys if abs(y.imag) < tol and y.real < 0], key=lambda y: y.real)
    other = [y for y in ys if not (abs(y.imag) < tol and y.real < 0)]
    zeros = [_lhp_from_y(y) for y in other] + [_lhp_from_y(axis[i].real) for i in range(0, len(axis), 2)]
    zeros += [0.0] * m0
    if len(zeros) != n:
        raise ValueError("Reflection-zero selection failed")
    return np.real(np.poly(zeros)) * A[0]


def ladder_from_poles(poles):
    """
    Equal-terminated LC ladder g-values (g1 = series L) for the all-pole
    response H(s) = A(0)/A(s), frequency-scaled to -3.01 dB at 1 rad/s.
    """
    A = np.real(np.poly(poles))
    N = np.array([A[-1]])

    # Frequency-scale so that |H(j1)| = 1/sqrt(2)
    def mag2(w):
        return abs(N[0] / np.polyval(A, 1j * w)) ** 2
    lo, hi = 1e-3, 1e3
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if mag2(mid) > 0.5:
            lo = mid
        else:
            hi = mid
    w3 = math.sqrt(lo * hi)
    n = len(A) - 1
    A = np.array([a * w3 ** (n - i) for i, a in enumerate(A)])   # H(s) -> H(s*w3)
    N = np.array([A[-1]])

    F = _reflection_poly_allpole(A, N)
    num, den = _trim(np.polyadd(A, F)), _trim(np.polysub(A, F))
    g = []
    for _ in range(n):
        q, r = np.polydiv(num, den)
        g.append(float(q[0]))
        num, den = den, _trim(r, 1e-9)
    return g


def calculate_gaussian_prototype(n):
    """
    Gaussian prototype (Taylor-series approximation of a Gaussian magnitude,
    |H(jw)|^2 = 1 / sum_{k=0..n} (a w^2)^k / k!), normalized to 3 dB at 1 rad/s.
    """
    # D(s)D(-s) = sum (-s^2)^k / k!  ->  roots in y = s^2, then s = -sqrt(y)
    cy = np.array([(-1) ** k / math.factorial(k) for k in range(n, -1, -1)])
    poles = [_lhp_from_y(y) for y in np.roots(cy)]
    return ladder_from_poles(poles)


# Transitional Gaussian-to-12 dB pole locations (normalized lowpass).
# Source: A. B. Williams / Analog Devices AN-649 tables (as corrected on RF Cafe).
# Each entry: (real part, imaginary part); complex entries stand for a conjugate pair.
GAUSSIAN_12DB_POLES = {
    3: [(-0.9360, 0.0), (-0.9360, 1.2168)],
    5: [(-0.8131, 0.0), (-0.8075, 0.9973), (-0.7153, 2.0532)],
    7: [(-0.6291, 0.0), (-0.6155, 0.7703), (-0.5486, 1.5154), (-0.2905, 2.1468)],
    9: [(-0.5065, 0.0), (-0.4961, 0.6192), (-0.4568, 1.2145), (-0.3592, 1.7429),
        (-0.1489, 2.1003)],
    4: [(-0.9278, 1.6995), (-0.9192, 0.5560)],
    6: [(-0.7019, 0.4322), (-0.6667, 1.2931), (-0.4479, 2.1363)],
    8: [(-0.5441, 0.3358), (-0.5175, 0.9962), (-0.4328, 1.6100), (-0.1978, 2.0703)],
    10: [(-0.4535, 0.2794), (-0.4352, 0.8289), (-0.3886, 1.3448), (-0.2908, 1.7837),
         (-0.1136, 2.0599)],
}


def calculate_gaussian_12db_prototype(n):
    """
    Transitional Gaussian-to-12 dB prototype: Gaussian response down to 12 dB,
    then a steeper roll-off. Normalized to 3 dB at 1 rad/s.
    """
    if n not in GAUSSIAN_12DB_POLES:
        raise ValueError(f"Gaussian to 12 dB values not available for order {n}. "
                         f"Available orders: 3-10")
    poles = []
    for re_, im in GAUSSIAN_12DB_POLES[n]:
        if im == 0:
            poles.append(complex(re_, 0))
        else:
            poles += [complex(re_, im), complex(re_, -im)]
    return ladder_from_poles(poles)


def _poly_sqrt(p):
    """Square root of a polynomial (high->low coefficients) that is a perfect square"""
    p = np.asarray(p, dtype=float)
    m = (len(p) - 1) // 2
    g = np.zeros(m + 1)
    g[0] = math.sqrt(p[0])
    for k in range(1, m + 1):
        acc = sum(g[i] * g[k - i] for i in range(1, k))
        g[k] = (p[k] - acc) / (2 * g[0])
    return g


def _reflection_poly_elliptic(A, N):
    """
    Odd-order elliptic: all reflection zeros lie on the jw axis, so
    E = A A(-s) - N N(-s) = -c^2 s^2 G(s^2)^2 and F = c s G(s^2).
    Taking the polynomial square root avoids ill-conditioned double roots.
    """
    E = np.polysub(np.polymul(A, _poly_neg_s(A)), np.polymul(N, _poly_neg_s(N)))
    n = len(A) - 1
    E = E[-(2 * n + 1):]
    Qx = (-E[:-2])[::2]               # divide by -s^2, then write in x = s^2
    c2 = Qx[0]
    G = _poly_sqrt(Qx / c2)
    c = math.sqrt(c2) * np.sign(A[0])
    F = np.zeros(n + 1)
    for k, gk in enumerate(G):
        F[2 * k] = c * gk
    return F


def _cauer_extract(A, F, zeros):
    """
    Zero-shifting synthesis of the T-form Cauer ladder for a given order of
    transmission zeros. Returns [L1, (Lt2, Ct2), L3, ...] or raises ValueError.
    """
    num = _trim(np.polyadd(A, F))      # Zin = num / den
    den = _trim(np.polysub(A, F))
    proto = []
    for w in zeros:
        s = 1j * w
        La = np.polyval(num, s) / np.polyval(den, s) / s      # partial series L
        if abs(La.imag) > 1e-6 * max(1.0, abs(La.real)):
            raise ValueError("complex series element")
        La = La.real
        n1 = _trim(np.polysub(num, La * np.polymul([1, 0], den)), 1e-11)
        R, rem = np.polydiv(n1, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * np.max(np.abs(n1)):
            raise ValueError("zero not created")
        K2 = np.polyval(den, s) / (s * np.polyval(R, s))      # shunt pole residue (x2)
        if abs(K2.imag) > 1e-6 * max(1.0, abs(K2.real)):
            raise ValueError("complex residue")
        K2 = K2.real
        n2 = _trim(np.polysub(den, K2 * np.polymul([1, 0], R)), 1e-11)
        Q2, rem = np.polydiv(n2, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * max(np.max(np.abs(n2)), 1e-12):
            raise ValueError("pole not removed")
        Lt = 1.0 / K2
        Ct = 1.0 / (Lt * w * w)
        proto.append(float(La))
        proto.append((float(Lt), float(Ct)))
        num, den = _trim(R), _trim(Q2)
    q, r = np.polydiv(num, den)                               # remaining: Ln*s + 1
    if len(q) != 2 or abs(q[1] - 1) > 1e-3:
        raise ValueError("termination mismatch")
    proto.append(float(q[0]))
    return proto


def calculate_cauer_prototype(n, ripple_db, stopband_db):
    """
    Cauer (elliptic) prototype for odd order n, equal terminations.
    Passband edge (ripple edge) at 1 rad/s, like the Chebyshev prototype.

    Returns the T-form element list: series inductors as plain numbers and
    shunt series-resonant traps as (L, C) tuples, e.g. [L1, (L2, C2), L3].
    """
    try:
        from scipy.signal import ellip
    except ImportError:
        raise ValueError("The Cauer (elliptic) response needs SciPy "
                         "(pip install scipy).")
    if n % 2 == 0:
        raise ValueError("Even-order Cauer filters: use calculate_cauer_even_prototype")
    if ripple_db <= 0:
        raise ValueError("Ripple must be greater than 0 dB for a Cauer filter")
    if stopband_db <= ripple_db:
        raise ValueError("Stopband attenuation must be greater than the ripple")

    z, p, k = ellip(n, ripple_db, stopband_db, 1.0, analog=True, output='zpk')
    A = np.real(np.poly(p))
    N = np.real(k * np.poly(z))
    N = N * abs(np.polyval(A, 0) / np.polyval(N, 0))     # |S21(0)| = 1
    F = _reflection_poly_elliptic(A, N)
    wz = sorted({round(abs(zz.imag), 12) for zz in z})

    # Try every order of the transmission zeros; keep a realizable ladder
    # (all elements positive) with the smallest element-value spread.
    best = None
    for order in itertools.permutations(wz):
        try:
            proto = _cauer_extract(A, F, list(order))
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
            continue
        vals = [v for e in proto for v in (e if isinstance(e, tuple) else (e,))]
        if min(vals) <= 0:
            continue
        spread = max(vals) / min(vals)
        if best is None or spread < best[0]:
            best = (spread, proto)
    if best is None:
        raise ValueError("No realizable Cauer ladder for these settings. "
                         "Try a higher stopband attenuation or a lower order.")
    return best[1]


# ---------------------------------------------------------------------------
# Even orders and unequal terminations
#
# Even-order Chebyshev and Cauer responses have |S21(0)| < 1, so with an LC
# ladder the load must differ from the source ("unequal load", exact response).
# Alternatively the response is modified so that |S21(0)| = 1 and the ladder
# works between equal terminations (modified Chebyshev, Cauer type C).
# The load is given as g(n+1) in Matthaei's convention.
# ---------------------------------------------------------------------------

def _x_to_s(px):
    """Polynomial in x = w^2 (high->low)  ->  polynomial in s, with x = -s^2"""
    px = np.atleast_1d(px)
    d = len(px) - 1
    out = np.zeros(2 * d + 1)
    for i, c in enumerate(px):
        k = d - i
        out[2 * d - 2 * k] = c * (-1) ** k
    return out


def _hurwitz_from_even(E):
    """A(s) with A(s)A(-s) = E(s): left-half-plane roots, positive leading coefficient"""
    lhp = [z for z in np.roots(E) if z.real < 0]
    A = np.real(np.poly(lhp))
    return A * math.sqrt(abs(E[0])) / abs(A[0])


def synthesize_ladder(A, N, F, zeros_w):
    """
    General T-form ladder synthesis for S21 = N/A with reflection polynomial F
    (source = 1 ohm): zero-shifting for each finite transmission zero in zeros_w
    (series L + shunt series-resonant trap), then a continued fraction for the
    remaining series-L / shunt-C elements. Whatever is left is the load.
    Returns (prototype list, load resistance R_L / R_S).
    """
    if np.sign(F[0]) != np.sign(A[0]):
        F = -F
    num, den = _trim(np.polyadd(A, F)), _trim(np.polysub(A, F))
    proto = []
    for w in zeros_w:
        s = 1j * w
        La = np.polyval(num, s) / np.polyval(den, s) / s
        if abs(La.imag) > 1e-6 * max(1.0, abs(La.real)):
            raise ValueError("complex series element")
        La = La.real
        n1 = _trim(np.polysub(num, La * np.polymul([1, 0], den)), 1e-11)
        R, rem = np.polydiv(n1, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * np.max(np.abs(n1)):
            raise ValueError("zero not created")
        K2 = np.polyval(den, s) / (s * np.polyval(R, s))
        if abs(K2.imag) > 1e-6 * max(1.0, abs(K2.real)):
            raise ValueError("complex residue")
        K2 = K2.real
        n2 = _trim(np.polysub(den, K2 * np.polymul([1, 0], R)), 1e-11)
        Q2, rem = np.polydiv(n2, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * max(np.max(np.abs(n2)), 1e-12):
            raise ValueError("pole not removed")
        Lt = 1.0 / K2
        proto += [float(La), (float(Lt), float(1.0 / (Lt * w * w)))]
        num, den = _trim(R), _trim(Q2)
    level_z = True                         # num/den is currently an impedance
    for _ in range(40):
        if len(num) == 1 and len(den) == 1:
            c = num[0] / den[0]
            return proto, float(c if level_z else 1 / c)
        if len(num) <= len(den):
            raise ValueError("no pole at infinity")
        q, r = np.polydiv(num, den)
        proto.append(float(q[0]))
        r = _trim(r, 1e-10)
        const = q[1] if len(q) > 1 else 0.0
        if np.max(np.abs(r)) < 1e-9 * max(np.max(np.abs(num)), 1e-300):
            if abs(const) < 1e-12:
                raise ValueError("open or short-circuit termination")
            return proto, float(const if level_z else 1 / const)
        num, den = den, r
        level_z = not level_z
    raise ValueError("synthesis did not terminate")


def load_to_g(n, rl):
    """T-form load resistance R_L/R_S -> g(n+1): resistance after a shunt element (n even),
    conductance after a series element (n odd)"""
    return rl if n % 2 == 0 else 1.0 / rl


def chebyshev_load_g(n, ripple_db):
    """g(n+1) of the standard Chebyshev prototype: 1 for odd n, coth^2(beta/4) for even n"""
    if n % 2:
        return 1.0
    beta = math.log(1 / math.tanh(ripple_db * math.log(10) / 40))
    return 1 / math.tanh(beta / 4) ** 2


def calculate_modified_chebyshev_prototype(n, ripple_db):
    """
    Even-order Chebyshev modified for equal terminations: the frequency mapping
    f^2 = w1^2 + (1 - w1^2) w^2 (w1 = lowest reflection zero) moves that zero to DC,
    so |S21(0)| = 1. Same ripple and passband edge, slightly less selective.
    Returns (prototype, g(n+1)).
    """
    from numpy.polynomial import chebyshev as Ch
    eps = math.sqrt(10 ** (ripple_db / 10) - 1)
    w1 = math.cos((n - 1) * math.pi / (2 * n))
    a, b = 1 - w1 ** 2, w1 ** 2
    pu = Ch.cheb2poly([0] * n + [1])[0::2][::-1]      # T_n(f) as polynomial in u = f^2
    px = np.zeros(1)
    for c in pu:                                       # substitute u = a x + b
        px = np.polyadd(np.polymul(px, [a, b]), [c])
    Fs = _x_to_s(eps * px)
    A = _hurwitz_from_even(np.polyadd(np.polymul(Fs, Fs), [1.0]))
    proto, rl = synthesize_ladder(A, np.array([1.0]), Fs, [])
    return proto, load_to_g(n, rl)


def calculate_cauer_even_prototype(n, ripple_db, stopband_db, equal_terminations):
    """
    Even-order Cauer (elliptic). The standard even-order elliptic function has no
    transmission zero at infinity, so it is modified by a frequency mapping
    x_old = (a x + b)/(c x + d), x = w^2, keeping the passband edge at 1:
      type B (unequal load): highest transmission zero moved to infinity
      type C (equal terminations): additionally lowest reflection zero moved to DC
    Returns (prototype, g(n+1)).
    """
    try:
        from scipy.signal import ellip
    except ImportError:
        raise ValueError("The Cauer (elliptic) response needs SciPy (pip install scipy).")
    if ripple_db <= 0:
        raise ValueError("Ripple must be greater than 0 dB for a Cauer filter")
    if stopband_db <= ripple_db:
        raise ValueError("Stopband attenuation must be greater than the ripple")
    A, Ns, Fs, znew = _cauer_even_polys(n, ripple_db, stopband_db, equal_terminations)
    best = None
    for order in itertools.permutations([math.sqrt(v) for v in znew]):
        try:
            proto, rl = synthesize_ladder(A, Ns, Fs, list(order))
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
            continue
        vals = [v for e in proto for v in (e if isinstance(e, tuple) else (e,))] + [rl]
        if min(vals) <= 0:
            continue
        spread = max(vals) / min(vals)
        if best is None or spread < best[0]:
            best = (spread, proto, rl)
    if best is None:
        raise ValueError("No realizable Cauer ladder for these settings. "
                         "Try a higher stopband attenuation or a lower order.")
    return best[1], load_to_g(n, best[2])


def _cauer_even_polys(n, ripple_db, stopband_db, equal_terminations):
    """Even-order Cauer type B / C: (A, N(s), F(s), transmission zeros in x = w^2)"""
    from scipy.signal import ellip
    z, p, k = ellip(n, ripple_db, stopband_db, 1.0, analog=True, output='zpk')
    eps = math.sqrt(10 ** (ripple_db / 10) - 1)
    zx = sorted({round(abs(zz.imag) ** 2, 12) for zz in z})        # transmission zeros (x)
    A0 = np.real(np.poly(p))
    N0 = np.real(k * np.poly(z))
    E = np.polysub(np.polymul(A0, _poly_neg_s(A0)), np.polymul(N0, _poly_neg_s(N0)))
    Ey = E[0::2]                                                    # even in s -> poly in s^2
    G = _poly_sqrt(Ey / Ey[0])
    rx = sorted((-np.roots(G)).real)                                # reflection zeros (x)
    zmax = zx[-1]
    if equal_terminations:
        c, d = 1.0, (zmax - 1) / (1 - rx[0])
        a, b = zmax, rx[0] * d
    else:
        a, b, c, d = zmax, 0.0, 1.0, zmax - 1
    xnew = lambda xo: (xo * d - b) / (a - xo * c)
    rnew = [xnew(r) for r in rx]
    znew = [xnew(v) for v in zx[:-1]]
    Fx = np.real(np.poly(rnew))
    Nx = np.real(np.poly(znew)) if znew else np.array([1.0])
    Fx = Fx * eps * abs(np.polyval(Nx, 1.0) / np.polyval(Fx, 1.0))  # ripple edge stays at w = 1
    Fs, Ns = _x_to_s(Fx), _x_to_s(Nx)
    A = _hurwitz_from_even(np.polyadd(np.polymul(Fs, Fs), np.polymul(Ns, Ns)))
    return A, Ns, Fs, znew


# ---------------------------------------------------------------------------
# Legendre (Papoulis "optimum L") and inverse Chebyshev (Chebyshev type II)
# ---------------------------------------------------------------------------

def legendre_L_poly(n):
    """
    Papoulis optimum-L polynomial L_n(x), x = w^2, as numpy poly1d (high->low): the
    steepest cut-off of any monotonic all-pole response, |H|^2 = 1 / (1 + L_n(w^2)),
    with L_n(0) = 0 and L_n(1) = 1 (3 dB at 1 rad/s).
      n odd,  k = (n-1)/2:  L = int_-1^(2x-1) [sum_{i=0..k} a_i P_i(t)]^2 dt,
                            a_i = (2i+1) / (sqrt(2) (k+1))
      n even, k = (n-2)/2:  L = int_-1^(2x-1) (t+1) [sum a_i P_i(t)]^2 dt,
                            a_i = (2i+1) / sqrt((k+1)(k+2)) for i = k, k-2, ..., else 0
    """
    from numpy.polynomial import legendre as Lg, polynomial as Pw
    if n % 2:
        k = (n - 1) // 2
        a = [(2 * i + 1) / (math.sqrt(2) * (k + 1)) for i in range(k + 1)]
        v = Lg.leg2poly(a)                                   # sum a_i P_i(t), low->high in t
        sq = Pw.polymul(v, v)
    else:
        k = (n - 2) // 2
        a = [((2 * i + 1) / math.sqrt((k + 1) * (k + 2)) if (k - i) % 2 == 0 else 0.0)
             for i in range(k + 1)]
        v = Lg.leg2poly(a)
        sq = Pw.polymul([1.0, 1.0], Pw.polymul(v, v))
    I = Pw.polyint(sq, lbnd=-1)                              # integral from -1 to t
    # substitute t = 2x - 1
    out = np.zeros(1)
    for c in I[::-1]:                                        # Horner in t, high->low
        out = Pw.polyadd(Pw.polymul(out, [-1.0, 2.0]), [c])
    return np.poly1d(np.asarray(out, dtype=float)[::-1])


def legendre_poles(n):
    """Left-half-plane poles of the Legendre response (3 dB at 1 rad/s)"""
    Lx = legendre_L_poly(n).coeffs
    E = _x_to_s(np.polyadd(Lx, [1.0]))                      # A(s)A(-s) = 1 + L(-s^2)
    return [z for z in np.roots(E) if z.real < 0]


def calculate_legendre_prototype(n):
    """Legendre (optimum L) prototype: monotonic, steepest all-pole roll-off; 3 dB at 1 rad/s"""
    return ladder_from_poles(legendre_poles(n))


def _inverse_chebyshev_polys(n, stopband_db):
    """
    Inverse Chebyshev (Chebyshev type II): maximally flat pass band, equiripple stop band
    with minimum attenuation stopband_db, 3 dB at 1 rad/s.
      |S21|^2 = e^2 T_n^2(ws/w) / (1 + e^2 T_n^2(ws/w)),  e^2 = 1/(10^(As/10) - 1)
    Odd n: one transmission zero at infinity, (n-1)/2 finite pairs. Even n: no zero at
    infinity, which an LC ladder cannot realize, so (as for the Cauer type B) the mapping
    x_old = zmax x / (x + zmax - 1), x = w^2, moves the highest zero to infinity; DC and
    the 3 dB point stay in place and the stop band keeps its equiripple minimum.
    Returns (A, N(s), F(s), transmission zeros in rad/s).
    """
    if stopband_db <= 3.02:
        raise ValueError("Stopband attenuation must be greater than 3 dB")
    eps = 1.0 / math.sqrt(10 ** (stopband_db / 10) - 1)
    ws = math.cosh(math.acosh(1 / eps) / n)                  # stop-band edge (3 dB at w = 1)
    u = [math.cos((2 * k - 1) * math.pi / (2 * n)) for k in range(1, n // 2 + 1)]
    lead = 2 ** (n - 1) * eps * (ws if n % 2 else 1.0)
    if n % 2:
        # N(x) = e 2^(n-1) ws prod (ws^2 - u_k^2 x);  |F|^2 = x^n
        Nx = np.array([lead])
        for uk in u:
            Nx = np.polymul(Nx, [-uk * uk, ws * ws])
        zx = [ws * ws / (uk * uk) for uk in u]
        cF = 1.0
    else:
        zmax = ws * ws / min(u) ** 2
        d = zmax - 1.0
        Nx = np.array([lead])
        zx = []
        for uk in u:
            fac = [ws * ws - uk * uk * zmax, ws * ws * d]    # ws^2 (x + d) - u^2 zmax x
            if abs(fac[0]) < 1e-12 * ws * ws * d:
                fac = [ws * ws * d]
            else:
                zx.append(-fac[1] / fac[0])
            Nx = np.polymul(Nx, fac)
        cF = zmax ** (n / 2)
    Fs = np.zeros(n + 1)
    Fs[0] = cF                                               # F(s) = cF s^n, |F|^2 = cF^2 x^n
    Ns = _x_to_s(Nx)
    E = np.polyadd(np.polymul(Fs, _poly_neg_s(Fs)), np.polymul(Ns, _poly_neg_s(Ns)))
    A = _hurwitz_from_even(_trim(E, 1e-15))
    return A, Ns, Fs, sorted(math.sqrt(v) for v in zx)


def trap_orders(wz):
    """Every extraction order of the finite transmission zeros"""
    return [list(p) for p in itertools.permutations(wz)]


def _proto_values(proto):
    return [v for e in proto for v in (e if isinstance(e, tuple) else (e,))]


def _best_trap_ladder(A, Ns, Fs, wz, what):
    """Doubly terminated ladder with traps: the realizable zero order with the smallest spread"""
    best = None
    for order in trap_orders(wz):
        try:
            proto, rl = synthesize_ladder(A, Ns, Fs, order)
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
            continue
        vals = _proto_values(proto) + [rl]
        if min(vals) <= 0 or len(proto) != len(A) - 1:
            continue
        spread = max(vals) / min(vals)
        if best is None or spread < best[0]:
            best = (spread, proto, rl)
    if best is None:
        raise ValueError(f"No realizable {what} ladder for these settings. "
                         "Try a different stopband attenuation or order.")
    return best[1], best[2]


def calculate_inverse_chebyshev_prototype(n, stopband_db):
    """Inverse Chebyshev prototype (T form; (L, C) = shunt trap, or tank in a series arm).
    Returns (prototype, g(n+1))."""
    A, Ns, Fs, wz = _inverse_chebyshev_polys(n, stopband_db)
    try:
        proto, rl = _best_trap_ladder(A, Ns, Fs, wz, "inverse Chebyshev")
    except ValueError:
        raise ValueError(_inverse_chebyshev_hint(n, stopband_db, single=False)) from None
    return proto, load_to_g(n, rl)


def _inverse_chebyshev_hint(n, stopband_db, single):
    """
    Message for an inverse Chebyshev order / attenuation that has no LC ladder with positive
    elements (with all reflection zeros at DC, the notches crowd towards the band edge at low
    attenuation and high order, and an end inductor turns negative). Finds the smallest
    stopband attenuation (whole dB, up to 150 dB) that works for this order.
    """
    def ok(a):
        try:
            A, Ns, Fs, wz = _inverse_chebyshev_polys(n, a)
            if single:
                _single_spread_pick(A, trap_orders(wz), "inverse Chebyshev")
            else:
                _best_trap_ladder(A, Ns, Fs, wz, "inverse Chebyshev")
            return True
        except ValueError:
            return False
    a = math.floor(stopband_db) + 5
    while a <= 150 and not ok(a):
        a += 5
    kind = "singly terminated " if single else ""
    if a > 150:
        return (f"No realizable {kind}inverse Chebyshev ladder of order {n} up to 150 dB stopband "
                "attenuation. Try a lower order.")
    for b in range(a - 4, a):
        if b > stopband_db and ok(b):
            a = b
            break
    return (f"An order-{n} {kind}inverse Chebyshev ladder with {stopband_db:g} dB stopband "
            f"attenuation needs a negative inductor. It is realizable from about {a} dB "
            f"stopband attenuation (or use a lower order).")


def design_prototype(filter_type, n, ripple_db=0.5, stopband_db=50.0, even_equal=False):
    """
    Prototype for a response type and order 2-12.
    even_equal: for even-order Chebyshev / Cauer, use the equal-termination
    (modified) form instead of the exact response with an unequal load.
    Returns (prototype list, g(n+1)).
    """
    if not 2 <= n <= 12:
        raise ValueError("Order must be between 2 and 12")
    if filter_type == "Butterworth":
        return calculate_butterworth_prototype(n), 1.0
    if filter_type == "Chebyshev":
        if n % 2 == 0 and even_equal:
            return calculate_modified_chebyshev_prototype(n, ripple_db)
        return calculate_chebyshev_prototype(n, ripple_db), chebyshev_load_g(n, ripple_db)
    if filter_type == "Bessel":
        return calculate_bessel_prototype(n), 1.0
    if filter_type == "Gaussian":
        return calculate_gaussian_prototype(n), 1.0
    if filter_type == "Gaussian to 12 dB":
        return calculate_gaussian_12db_prototype(n), 1.0
    if filter_type == "Cauer (Elliptic)":
        if n % 2:
            return calculate_cauer_prototype(n, ripple_db, stopband_db), 1.0
        return calculate_cauer_even_prototype(n, ripple_db, stopband_db, even_equal)
    if filter_type == "Legendre":
        return calculate_legendre_prototype(n), 1.0
    if filter_type == "Inverse Chebyshev":
        return calculate_inverse_chebyshev_prototype(n, stopband_db)
    raise ValueError(f"Unknown filter type {filter_type}")


# ---------------------------------------------------------------------------
# Singly terminated prototypes
#
# One end of the filter has the resistor (1 ohm), the other is an open circuit,
# a short circuit or an ideal source. With source R = 1 and the far end open the
# voltage transfer is T = z21 / (1 + z11). Writing the denominator of the response
# H = N/A as A = m + n (even + odd part) gives z11 = m/n (or n/m) and z21 = N/n, so
# the ladder is the expansion of that LC impedance: a continued fraction for the
# all-pole responses, zero shifting first for the Cauer traps. A is the same
# Hurwitz polynomial as for the doubly terminated design (A A* = N N* + F F*), so
# every response shape is kept exactly. The element values (Matthaei: g0 = 1,
# g(n+1) = infinity) do not depend on whether the far end is open or short (dual
# networks) or on which end the resistor is (reversed network, ideal source).
# ---------------------------------------------------------------------------

def _even_odd_parts(A):
    """Even and odd parts (high->low coefficients) of a polynomial in s"""
    A = np.asarray(A, dtype=float)
    n = len(A) - 1
    ev, od = A.copy(), A.copy()
    for i in range(len(A)):
        if (n - i) % 2:
            ev[i] = 0.0
        else:
            od[i] = 0.0
    return _trim(ev, 1e-14), _trim(od, 1e-14)


def synthesize_single(A, zeros_w=()):
    """
    T-form ladder (element 1 = series L next to the 1-ohm resistor) of the singly
    terminated filter with response denominator A and finite transmission zeros
    zeros_w (rad/s): zero shifting for each zero (series L + shunt series-resonant
    trap), then a continued fraction. Returns the prototype list.
    """
    ev, od = _even_odd_parts(A)
    num, den = (ev, od) if len(ev) > len(od) else (od, ev)     # the one with a pole at infinity
    proto = []
    for w in zeros_w:
        s = 1j * w
        La = np.polyval(num, s) / np.polyval(den, s) / s
        if abs(La.imag) > 1e-6 * max(1.0, abs(La.real)):
            raise ValueError("complex series element")
        La = La.real
        n1 = _trim(np.polysub(num, La * np.polymul([1, 0], den)), 1e-11)
        R, rem = np.polydiv(n1, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * np.max(np.abs(n1)):
            raise ValueError("zero not created")
        K2 = np.polyval(den, s) / (s * np.polyval(R, s))
        if abs(K2.imag) > 1e-6 * max(1.0, abs(K2.real)):
            raise ValueError("complex residue")
        K2 = K2.real
        n2 = _trim(np.polysub(den, K2 * np.polymul([1, 0], R)), 1e-11)
        Q2, rem = np.polydiv(n2, [1, 0, w * w])
        if np.max(np.abs(rem)) > 1e-6 * max(np.max(np.abs(n2)), 1e-12):
            raise ValueError("pole not removed")
        Lt = 1.0 / K2
        proto += [float(La), (float(Lt), float(1.0 / (Lt * w * w)))]
        num, den = _trim(R), _trim(Q2)
    for _ in range(40):
        if np.max(np.abs(den)) < 1e-300:
            break
        if len(num) != len(den) + 1:
            raise ValueError("no pole at infinity")
        q, r = np.polydiv(num, den)
        proto.append(float(q[0]))
        r = _trim(r, 1e-10)
        if np.max(np.abs(r)) < 1e-9 * max(np.max(np.abs(num)), 1e-300) or len(den) == 1:
            return proto
        num, den = den, r
    raise ValueError("synthesis did not terminate")


def _scaled_3db(A):
    """All-pole denominator frequency-scaled so that |A(0)/A(j1)| = 1/sqrt(2)"""
    A = np.real(np.asarray(A, dtype=complex))
    mag2 = lambda w: abs(A[-1] / np.polyval(A, 1j * w)) ** 2
    lo, hi = 1e-3, 1e3
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if mag2(mid) > 0.5:
            lo = mid
        else:
            hi = mid
    w3 = math.sqrt(lo * hi)
    n = len(A) - 1
    return np.array([a * w3 ** (n - i) for i, a in enumerate(A)])


def _single_spread_pick(A, zero_sets, what="Cauer"):
    """Try each order of the transmission zeros; keep the realizable ladder (all
    values positive) with the smallest element-value spread"""
    best = None
    for order in zero_sets:
        try:
            proto = synthesize_single(A, list(order))
        except (ValueError, ZeroDivisionError, np.linalg.LinAlgError):
            continue
        vals = [v for e in proto for v in (e if isinstance(e, tuple) else (e,))]
        if min(vals) <= 0 or len(proto) != len(A) - 1:
            continue
        spread = max(vals) / min(vals)
        if best is None or spread < best[0]:
            best = (spread, proto)
    if best is None:
        raise ValueError(f"No realizable singly terminated {what} ladder for these settings. "
                         "Try a higher stopband attenuation or a lower order.")
    return best[1]


def design_single_prototype(filter_type, n, ripple_db=0.5, stopband_db=50.0):
    """
    Singly terminated prototype (resistor = 1 ohm at element 1, far end open/short),
    for a response type and order 2-12. Even-order Chebyshev is exact; even-order
    Cauer uses the type B response (highest transmission zero moved to infinity).
    Returns the prototype list in T form.
    """
    if not 2 <= n <= 12:
        raise ValueError("Order must be between 2 and 12")
    if filter_type == "Butterworth":
        poles = [np.exp(1j * math.pi * (2 * k + n + 1) / (2 * n)) for k in range(n)]
        return synthesize_single(np.real(np.poly(poles)))
    if filter_type == "Chebyshev":
        if ripple_db <= 0:
            raise ValueError("Ripple must be greater than 0 dB")
        eps = math.sqrt(10 ** (ripple_db / 10) - 1)
        a = math.asinh(1 / eps) / n
        poles = [complex(-math.sinh(a) * math.sin((2 * k - 1) * math.pi / (2 * n)),
                         math.cosh(a) * math.cos((2 * k - 1) * math.pi / (2 * n))) for k in range(1, n + 1)]
        return synthesize_single(np.real(np.poly(poles)))
    if filter_type == "Bessel":
        c = [math.factorial(2 * n - k) / (2 ** (n - k) * math.factorial(k) * math.factorial(n - k))
             for k in range(n + 1)]
        return synthesize_single(_scaled_3db(c[::-1]))
    if filter_type == "Gaussian":
        cy = np.array([(-1) ** k / math.factorial(k) for k in range(n, -1, -1)])
        poles = [_lhp_from_y(y) for y in np.roots(cy)]
        return synthesize_single(_scaled_3db(np.real(np.poly(poles))))
    if filter_type == "Gaussian to 12 dB":
        if n not in GAUSSIAN_12DB_POLES:
            raise ValueError(f"Gaussian to 12 dB values not available for order {n}. "
                             f"Available orders: 3-10")
        poles = []
        for re_, im in GAUSSIAN_12DB_POLES[n]:
            poles += [complex(re_, 0)] if im == 0 else [complex(re_, im), complex(re_, -im)]
        return synthesize_single(_scaled_3db(np.real(np.poly(poles))))
    if filter_type == "Cauer (Elliptic)":
        try:
            from scipy.signal import ellip
        except ImportError:
            raise ValueError("The Cauer (elliptic) response needs SciPy (pip install scipy).")
        if ripple_db <= 0:
            raise ValueError("Ripple must be greater than 0 dB for a Cauer filter")
        if stopband_db <= ripple_db:
            raise ValueError("Stopband attenuation must be greater than the ripple")
        if n % 2:
            z, p, k = ellip(n, ripple_db, stopband_db, 1.0, analog=True, output='zpk')
            A = np.real(np.poly(p))
            wz = sorted({round(abs(zz.imag), 12) for zz in z})
        else:
            A, _Ns, _Fs, znew = _cauer_even_polys(n, ripple_db, stopband_db, False)
            wz = [math.sqrt(v) for v in znew]
        return _single_spread_pick(A, itertools.permutations(wz))
    if filter_type == "Legendre":
        return synthesize_single(np.real(np.poly(legendre_poles(n))))
    if filter_type == "Inverse Chebyshev":
        A, _Ns, _Fs, wz = _inverse_chebyshev_polys(n, stopband_db)
        try:
            return _single_spread_pick(A, trap_orders(wz), "inverse Chebyshev")
        except ValueError:
            raise ValueError(_inverse_chebyshev_hint(n, stopband_db, single=True)) from None
    raise ValueError(f"Unknown filter type {filter_type}")


class SingleTerm:
    """
    Terminations of a singly terminated filter, passed where a load resistance is
    expected (Z_load):
      mode 'src'  : resistor r at port 1 (the source); port 2 'open' (last arm shunt)
                    or 'short' (last arm series)
      mode 'load' : ideal source at port 1 - 'vsrc' (first arm series) or 'isrc'
                    (first arm shunt) - and resistor r at port 2 (the load)
    k scales the transfer so that the ideal pass band peaks at 0 dB.
    """
    def __init__(self, mode, r, far, k=1.0):
        self.mode, self.r, self.far, self.k = mode, float(r), far, float(k)

    def describe(self):
        return {"open": "output open (high-impedance load)", "short": "output short-circuited",
                "vsrc": "ideal voltage source", "isrc": "ideal current source"}[self.far]

    def __repr__(self):
        return f"SingleTerm({self.mode!r}, {self.r:g}, {self.far!r}, k={self.k:.6g})"


def single_term_for(arms, mode, r, k=1.0):
    """The SingleTerm of a network: the far end follows from its first / last arm"""
    if mode == 'src':
        return SingleTerm('src', r, 'open' if arms[-1]['pos'] == 'shunt' else 'short', k)
    return SingleTerm('load', r, 'vsrc' if arms[0]['pos'] == 'series' else 'isrc', k)


def single_peak_gain(proto):
    """Peak |T| of the ideal low-pass prototype over its pass band (0 to 1 rad/s);
    the analysis divides by it so the pass band reads 0 dB at its maximum"""
    arms = build_prototype_arms(proto, 'T')
    for i, arm in enumerate(arms):
        for lf in _leaves(arm['net']):
            lf['name'] = f"P{i}"
    term = single_term_for(arms, 'src', 1.0, 1.0)
    w = np.concatenate([[1e-9], np.linspace(1e-4, 1.0, 4001)])
    t = np.abs(calculate_s_parameters(arms, 1.0, w / (2 * math.pi), term)['S21'])
    return float(np.max(t))


# ---------------------------------------------------------------------------
# Prototype text <-> list
#   Plain numbers are g-values. A pair "(L, C)" is a series-resonant shunt
#   trap of a Cauer prototype (T form). For the Pi topology the dual network
#   is built automatically (trap -> parallel tank in the series arm).
# ---------------------------------------------------------------------------

def format_prototype(proto, g_load=1.0):
    """'g1, g2, (L, C), ...' plus ' | g(n+1)=x' when the load is not equal to the source"""
    parts = []
    for e in proto:
        if isinstance(e, tuple):
            parts.append(f"({e[0]:.4f}, {e[1]:.4f})")
        else:
            parts.append(f"{e:.4f}")
    text = ", ".join(parts)
    if g_load == math.inf:
        text += " | g(n+1)=inf"          # singly terminated (Matthaei: g(n+1) = infinity)
    elif abs(g_load - 1.0) > 5e-5:
        text += f" | g(n+1)={g_load:.4f}"
    return text


def parse_prototype(text, with_load=False):
    """
    Parse '1.0, (0.2, 1.1), 1.5' into [1.0, (0.2, 1.1), 1.5].
    An optional ' | g(n+1)=x' part gives the normalized load g(n+1) (Matthaei
    convention: a resistance after a shunt element, a conductance after a series one).
    with_load=True returns (items, g_load).
    """
    g_load = 1.0
    if '|' in text:
        text, load_txt = text.split('|', 1)
        load_txt = load_txt.strip()
        if '=' in load_txt:
            load_txt = load_txt.split('=', 1)[1]
        if load_txt:
            g_load = float(load_txt)
            if g_load <= 0:
                raise ValueError("g(n+1) must be positive")
    items, buf, depth = [], '', 0
    for ch in text + ',':
        if ch == '(':
            depth += 1
            buf += ch
        elif ch == ')':
            depth -= 1
            buf += ch
        elif ch == ',' and depth == 0:
            tok = buf.strip()
            buf = ''
            if not tok:
                continue
            if tok.startswith('('):
                vals = [float(v) for v in tok.strip('()').split(',')]
                if len(vals) != 2:
                    raise ValueError(f"Resonant pair must have two values (L, C): {tok}")
                items.append(tuple(vals))
            else:
                items.append(float(tok))
        else:
            buf += ch
    if depth != 0:
        raise ValueError("Unbalanced parentheses in prototype values")
    if not items:
        raise ValueError("No prototype values provided")
    for i, e in enumerate(items):
        vals = e if isinstance(e, tuple) else (e,)
        if min(vals) <= 0:
            raise ValueError("Prototype values must be positive")
    return (items, g_load) if with_load else items


def format_value(value, unit):
    """
    Format a component value with an engineering SI prefix.

    - Picks the prefix that puts the number in the 1-999 range
      (e.g. 983.632e-12 H -> 0.9836 nH, 4.918e-9 H -> 4.918 nH).
    - Never goes below a sensible unit for the part type: inductors bottom
      out at nH, capacitors at pF, so tiny values read as 0.xxxx nH / pF
      instead of pH / fF.
    - Shows 3 decimals, or 4 when the number is below 1 to keep precision.
    """
    prefixes = [(1e-12, 'p'), (1e-9, 'n'), (1e-6, '\u00b5'), (1e-3, 'm'), (1.0, '')]
    min_scale = {'H': 1e-9, 'F': 1e-12}.get(unit, 1e-12)
    allowed = [p for p in prefixes if p[0] >= min_scale]

    # Largest prefix whose scale does not exceed the value (else the smallest allowed)
    idx = 0
    for i, (scale, _) in enumerate(allowed):
        if abs(value) >= scale:
            idx = i

    while True:
        scale, prefix = allowed[idx]
        mant = value / scale
        text = f"{mant:.4f}" if round(abs(mant), 3) < 1 else f"{mant:.3f}"
        # Rounding can push e.g. 999.9996 to "1000.000" -> move up one prefix
        if abs(float(text)) >= 1000 and idx < len(allowed) - 1:
            idx += 1
            continue
        return f"{text} {prefix}{unit}"

# ---------------------------------------------------------------------------
# Standard (E-series) part values
# ---------------------------------------------------------------------------

E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
       3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]

E48 = [1.00, 1.05, 1.10, 1.15, 1.21, 1.27, 1.33, 1.40, 1.47, 1.54, 1.62, 1.69,
       1.78, 1.87, 1.96, 2.05, 2.15, 2.26, 2.37, 2.49, 2.61, 2.74, 2.87, 3.01,
       3.16, 3.32, 3.48, 3.65, 3.83, 4.02, 4.22, 4.42, 4.64, 4.87, 5.11, 5.36,
       5.62, 5.90, 6.19, 6.49, 6.81, 7.15, 7.50, 7.87, 8.25, 8.66, 9.09, 9.53]

E96 = [1.00, 1.02, 1.05, 1.07, 1.10, 1.13, 1.15, 1.18, 1.21, 1.24, 1.27, 1.30,
       1.33, 1.37, 1.40, 1.43, 1.47, 1.50, 1.54, 1.58, 1.62, 1.65, 1.69, 1.74,
       1.78, 1.82, 1.87, 1.91, 1.96, 2.00, 2.05, 2.10, 2.15, 2.21, 2.26, 2.32,
       2.37, 2.43, 2.49, 2.55, 2.61, 2.67, 2.74, 2.80, 2.87, 2.94, 3.01, 3.09,
       3.16, 3.24, 3.32, 3.40, 3.48, 3.57, 3.65, 3.74, 3.83, 3.92, 4.02, 4.12,
       4.22, 4.32, 4.42, 4.53, 4.64, 4.75, 4.87, 4.99, 5.11, 5.23, 5.36, 5.49,
       5.62, 5.76, 5.90, 6.04, 6.19, 6.34, 6.49, 6.65, 6.81, 6.98, 7.15, 7.32,
       7.50, 7.68, 7.87, 8.06, 8.25, 8.45, 8.66, 8.87, 9.09, 9.31, 9.53, 9.76]

E_SERIES = {"E24": E24, "E48": E48, "E96": E96}
PART_VALUE_MODES = ("exact", "E24", "E48", "E96")
PART_CHOICES = ["Exact", "E24 (5%)", "E48 (2%)", "E96 (1%)"]
PART_MODE_OF = {"Exact": "exact", "E24 (5%)": "E24", "E48 (2%)": "E48", "E96 (1%)": "E96"}
PART_LABEL_OF = {v: k for k, v in PART_MODE_OF.items()}
SERIES_TOL_PCT = {"E24": 5, "E48": 2, "E96": 1}       # tolerance class of each E-series


def nearest_standard(value, series="E24"):
    """Nearest value from an E-series ("E24" = 5 %, "E48" = 2 %, "E96" = 1 %), any units.
    'Nearest' is judged on a log scale (smallest ratio error)."""
    if series == "exact" or value <= 0:
        return value
    # small epsilon so values that are exactly a series value (e.g. 1e-9) stay in their decade
    decade = 10 ** math.floor(math.log10(value) + 1e-12)
    candidates = [m * decade for m in E_SERIES[series]] + [10 * decade]
    return min(candidates, key=lambda c: abs(math.log(c / value)))


_PART_VALUE = re.compile(r"^\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)\s*"
                         r"(f|p|n|u|µ|μ|m)?\s*([hHfF])?\s*$")


def parse_part_value(text, unit, plain_scale=1.0):
    """
    An inductance / capacitance typed by the user: '12.5n', '12.5 nH', '1.25e-8', '0.33 pF'.
    A plain number (no prefix, no unit, no exponent) is multiplied by plain_scale (the unit
    shown, e.g. nH); a number with an exponent (1.5e-8) is taken in henry / farad.
    Returns the value in H or F; raises ValueError.
    """
    m = _PART_VALUE.match(str(text).replace(',', '.'))
    if not m:
        raise ValueError(f"'{text}' is not a value such as 12.5 n{unit}")
    num, pre, u = float(m.group(1)), m.group(2), m.group(3)
    if u and u.upper() != unit:
        raise ValueError(f"the unit of this part is {unit}")
    if pre:
        scale = {'f': 1e-15, 'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'µ': 1e-6, 'μ': 1e-6, 'm': 1e-3}[pre]
    elif u or re.search(r"[eE]", m.group(1)):
        scale = 1.0                      # '15 H' or '1.5e-8': already in henry / farad
    else:
        scale = plain_scale
    v = num * scale
    if not v > 0:
        raise ValueError("the value must be greater than zero")
    return v


def format_standard_value(value, unit):
    """Like format_value, but with 3 significant digits (standard values: 4.7 nH, 0.39 pF)"""
    text, prefix_unit = format_value(value, unit).split(' ')
    scale = float(text) / value if value else 1.0
    mant = value * scale
    return f"{mant:.3g} {prefix_unit}"

# ---------------------------------------------------------------------------
# Filter network model
#
# A filter is a list of "arms" in signal order. Each arm is
#   {'pos': 'series' | 'shunt', 'num': k, 'net': tree}
# where tree is either a leaf  {'kind': 'L'|'C', 'value': ..., 'name': ..., 'display': ...}
# or a combination           ('ser', [subtrees])  /  ('par', [subtrees]).
# This covers single L/C arms, band-pass resonators and Cauer traps/tanks.
# ---------------------------------------------------------------------------

def _leaf(kind, value):
    return {'kind': kind, 'value': value}


def _combine(op, children):
    """Build a ser/par node, flattening nested nodes of the same type and
    ordering children: L leaf, C leaf, then sub-networks."""
    flat = []
    for c in children:
        if isinstance(c, tuple) and c[0] == op:
            flat.extend(c[1])
        else:
            flat.append(c)
    order = lambda c: (0 if isinstance(c, dict) and c['kind'] == 'L' else
                       1 if isinstance(c, dict) else 2)
    flat.sort(key=order)
    return (op, flat)


def build_prototype_arms(proto, topology='T'):
    """
    Normalized low-pass network (1 ohm, 1 rad/s) from a prototype list.
    T : series arms at positions 1, 3, 5...  (plain g -> series L, shunt C;
        (L, C) pair -> shunt series-resonant trap at a shunt position, parallel
        L-C tank at a series position)
    Pi: the dual network - shunt arms at positions 1, 3, 5...
        (plain g -> shunt C, series L; (L, C) pair -> the dual resonator with
         C = L-value and L = C-value). Same response as the T form.
    """
    arms = []
    for i, e in enumerate(proto):
        series = (i % 2 == 0) if topology == 'T' else (i % 2 == 1)
        if isinstance(e, tuple):
            lt, ct = e if topology == 'T' else e[::-1]
            net = _combine('par' if series else 'ser', [_leaf('L', lt), _leaf('C', ct)])
        else:
            net = _leaf('L' if series else 'C', e)
        arms.append({'pos': 'series' if series else 'shunt', 'num': i + 1, 'net': net})
    return arms


def _transform(tree, response, Z0, wc, w0, wbw):
    """Frequency/impedance transform of a normalized network"""
    if isinstance(tree, tuple):
        return _combine(tree[0], [_transform(c, response, Z0, wc, w0, wbw) for c in tree[1]])
    g, kind = tree['value'], tree['kind']
    if response == 'low_pass':
        return _leaf('L', g * Z0 / wc) if kind == 'L' else _leaf('C', g / (Z0 * wc))
    if response == 'high_pass':
        return _leaf('C', 1 / (g * Z0 * wc)) if kind == 'L' else _leaf('L', Z0 / (g * wc))
    if response == 'band_stop':
        # band_stop: L -> parallel LC (tank), C -> series LC (trap), both resonant at w0
        if kind == 'L':
            C = 1 / (g * Z0 * wbw)
            return _combine('par', [_leaf('L', 1 / (w0 ** 2 * C)), _leaf('C', C)])
        L = Z0 / (g * wbw)
        return _combine('ser', [_leaf('L', L), _leaf('C', 1 / (w0 ** 2 * L))])
    # band_pass: L -> series LC, C -> parallel LC, both resonant at w0
    if kind == 'L':
        L = g * Z0 / wbw
        return _combine('ser', [_leaf('L', L), _leaf('C', 1 / (w0 ** 2 * L))])
    C = g / (Z0 * wbw)
    return _combine('par', [_leaf('L', 1 / (w0 ** 2 * C)), _leaf('C', C)])


def _leaves(tree):
    if isinstance(tree, tuple):
        out = []
        for c in tree[1]:
            out.extend(_leaves(c))
        return out
    return [tree]


COUPLED_TOPOLOGIES = ("Nodal C", "Nodal L", "Mesh C")


def build_coupled_resonator_arms(proto, topology, Z0, w0, wbw, g_load=1.0, single=False):
    """
    Coupled-resonator band-pass filter (narrow-band design, Matthaei/Cohn):

        coupling coefficients  k(i,i+1) = w / sqrt(g_i * g_(i+1)),  w = BW / f0
        end resonators         Qe1 = g0*g1 / w,  Qen = g_n*g_(n+1) / w   (g0 = g_(n+1) = 1)

    The end resonators connect directly to the terminations, which fixes their
    total capacitance (nodal) or inductance (mesh); inner resonators use the same
    value, so all resonator L (nodal C), C (nodal L) or L (mesh C) are equal.
    If that is not realizable, inner resonators are scaled with their g-values.

      'Nodal C' : shunt parallel-LC resonators, series coupling capacitors
                  C(i,j) = k(i,j) * sqrt(Ct_i * Ct_j),  C_i = Ct_i - sum of its coupling C
      'Nodal L' : shunt parallel-LC resonators, series coupling inductors
                  L(i,j) = sqrt(Lt_i * Lt_j) / k(i,j),  1/L_i = 1/Lt_i - sum 1/L(i,j)
      'Mesh C'  : series LC resonators, shunt coupling capacitors to ground
                  C(i,j) = sqrt(Ct_i * Ct_j) / k(i,j),  1/C_i = 1/Ct_i - sum 1/C(i,j)

    Arms are numbered like a ladder: odd = resonators, even = coupling elements.
    """
    if any(isinstance(e, tuple) for e in proto):
        raise ValueError("Coupled-resonator forms need an all-pole prototype (not Cauer or "
                         "inverse Chebyshev). Use the T or Pi ladder for these band-pass filters.")
    n = len(proto)
    w = wbw / w0
    g = list(proto)
    k = [w / math.sqrt(g[i] * g[i + 1]) for i in range(n - 1)]
    nodal = topology in ("Nodal C", "Nodal L")
    corr = [1.0]

    def resonator_values(scale):
        """scale[i] sets resonator i's total C (nodal) or L (mesh) relative to the
        end-resonator value. Returns (resonator (L, C) list, coupling leaves)."""
        if nodal:
            # shunt resonators: Qe = w0 * Ct * R  ->  Ct = g / (w * w0 * R)
            ct = [g[0] / (w * w0 * Z0) * s for s in scale]
            if not single:                              # singly terminated: no output loading
                ct[-1] = g[-1] * g_load / (w * w0 * Z0)     # Qen = g_n g(n+1) / w
            lt = [1 / (w0 ** 2 * c) for c in ct]
        else:
            # series resonators: Qe = w0 * Lt / R  ->  Lt = g * R / (w * w0)
            lt = [g[0] * Z0 / (w * w0) * s for s in scale]
            if not single:
                lt[-1] = g[-1] * g_load * Z0 / (w * w0)
            ct = [1 / (w0 ** 2 * l) for l in lt]
        vals = []
        # singly terminated: the open end resonator is not loaded, so its total C (nodal) or
        # L (mesh) is free; the output voltage (current) then scales by sqrt(actual / natural)
        # against the prototype, natural = g_n / (w w0 Z0) for C, g_n Z0 / (w w0) for L
        corr[0] = (math.sqrt(ct[-1] / (g[-1] / (w * w0 * Z0))) if nodal
                   else math.sqrt(lt[-1] / (g[-1] * Z0 / (w * w0))))
        if topology == "Nodal C":
            cc = [k[i] * math.sqrt(ct[i] * ct[i + 1]) for i in range(n - 1)]
            for i in range(n):
                c_i = ct[i] - (cc[i - 1] if i > 0 else 0) - (cc[i] if i < n - 1 else 0)
                vals.append((lt[i], c_i))
            return vals, [_leaf('C', c) for c in cc]
        if topology == "Nodal L":
            lc = [math.sqrt(lt[i] * lt[i + 1]) / k[i] for i in range(n - 1)]
            for i in range(n):
                inv = 1 / lt[i] - (1 / lc[i - 1] if i > 0 else 0) - (1 / lc[i] if i < n - 1 else 0)
                vals.append((1 / inv if inv > 0 else -1.0, ct[i]))
            return vals, [_leaf('L', l) for l in lc]
        cc = [math.sqrt(ct[i] * ct[i + 1]) / k[i] for i in range(n - 1)]      # Mesh C
        for i in range(n):
            inv = 1 / ct[i] - (1 / cc[i - 1] if i > 0 else 0) - (1 / cc[i] if i < n - 1 else 0)
            vals.append((lt[i], 1 / inv if inv > 0 else -1.0))
        return vals, [_leaf('C', c) for c in cc]

    # First choice: all resonators alike (equal L for nodal C / mesh C, equal C for
    # nodal L). If that is not realizable - e.g. asymmetric prototypes such as Bessel,
    # whose last g is small - scale each resonator with its g-value instead, which
    # makes every coupling element equal and is realizable when all g_i > 2w.
    res_vals, couplers = resonator_values([1.0] * n)
    if min(min(v) for v in res_vals) <= 0:
        res_vals, couplers = resonator_values([gi / g[0] for gi in g])

    if min(min(v) for v in res_vals) <= 0:
        raise ValueError(f"The {topology}-coupled form cannot be realized at this bandwidth "
                         f"(a resonator element would be negative). Use a narrower bandwidth "
                         f"or the T / Pi ladder form.")
    arms = []
    for i in range(n):
        l_i, c_i = res_vals[i]
        if nodal:
            net = _combine('par', [_leaf('L', l_i), _leaf('C', c_i)])
            arms.append({'pos': 'shunt', 'num': 2 * i + 1, 'net': net})
        else:
            net = _combine('ser', [_leaf('L', l_i), _leaf('C', c_i)])
            arms.append({'pos': 'series', 'num': 2 * i + 1, 'net': net})
        if i < n - 1:
            arms.append({'pos': 'series' if nodal else 'shunt', 'num': 2 * i + 2,
                         'net': couplers[i]})
    if single:
        return arms, corr[0]
    return arms


def calculate_filter_values(impedance, cutoff_freq_mhz, prototype_values, filter_response='low_pass',
                            center_freq_mhz=None, bandwidth_mhz=None, topology='T', g_load=1.0,
                            single=None):
    """
    Build the real filter network.

    Parameters:
    -----------
    impedance : float           System impedance (ohms)
    cutoff_freq_mhz : float     Cutoff frequency (low-pass / high-pass)
    prototype_values : list     g-values; (L, C) tuples for Cauer traps
    filter_response : str       'low_pass', 'high_pass', 'band_pass' or 'band_stop'
    center_freq_mhz, bandwidth_mhz : float   band-pass / band-stop center and bandwidth
    topology : str              'T' (series first/last) or 'Pi' (shunt first/last); for
                                band-pass also 'Nodal C', 'Nodal L' or 'Mesh C' (coupled resonators)
    single : None | 'src' | 'load'   singly terminated: resistor at the source (output
                                open or short) or ideal source and resistive load (the
                                network is then reversed); 'load_ohm' is a SingleTerm

    Returns:
    --------
    dict : {'arms': list of arms (see above), 'components': flat table rows}
    """
    Z0 = impedance
    wc = 2 * math.pi * cutoff_freq_mhz * 1e6
    w0 = wbw = None
    if filter_response in ('band_pass', 'band_stop'):
        if not center_freq_mhz or center_freq_mhz <= 0 or not bandwidth_mhz or bandwidth_mhz <= 0:
            raise ValueError("Center frequency and bandwidth must be positive")
        w0 = 2 * math.pi * center_freq_mhz * 1e6
        wbw = 2 * math.pi * bandwidth_mhz * 1e6

    if topology in COUPLED_TOPOLOGIES:
        if filter_response != 'band_pass':
            raise ValueError("Coupled-resonator topologies apply to band-pass filters only")
        arms = build_coupled_resonator_arms(prototype_values, topology, Z0, w0, wbw, g_load,
                                            single=bool(single))
        if single:
            arms, coupled_corr = arms
        load_ohm = Z0          # coupled resonators transform the impedance level: equal terminations
    else:
        build_topo = topology
        if single == 'load' and len(prototype_values) % 2 == 0:
            # the network is reversed below; for an even order use the dual so that the
            # element at the source still matches the T / Pi choice (same response)
            build_topo = 'Pi' if topology == 'T' else 'T'
        arms = build_prototype_arms(prototype_values, build_topo)
        for arm in arms:
            arm['net'] = _transform(arm['net'], filter_response, Z0, wc, w0, wbw)
        # Load: g(n+1) is a resistance after a shunt element, a conductance after a series one
        last_series = arms[-1]['pos'] == 'series'
        load_ohm = Z0 / g_load if last_series or g_load == math.inf else Z0 * g_load
    if single:
        if single == 'load':                 # ideal source at port 1, resistor at port 2
            arms.reverse()
            for i, arm in enumerate(arms):
                arm['num'] = i + 1
        k = 1.0 / single_peak_gain(prototype_values)
        if topology in COUPLED_TOPOLOGIES:
            k *= coupled_corr
        load_ohm = single_term_for(arms, single, Z0, k)

    # Name the parts: L3 / C3 when an arm has one of each kind, L3a / L3b ... otherwise
    components = []
    for arm in arms:
        leaves = _leaves(arm['net'])
        for kind in ('L', 'C'):
            same = [lf for lf in leaves if lf['kind'] == kind]
            for j, lf in enumerate(same):
                suffix = '' if len(same) == 1 else 'abcdefgh'[j]
                lf['name'] = f"{kind}{arm['num']}{suffix}"
        for lf in leaves:
            unit = 'H' if lf['kind'] == 'L' else 'F'
            lf['display'] = format_value(lf['value'], unit)
            components.append({
                'element': lf['name'],
                'type': f"{'Series' if arm['pos'] == 'series' else 'Shunt'} "
                        f"{'Inductor' if lf['kind'] == 'L' else 'Capacitor'}",
                'value': lf['value'],
                'unit': unit,
                'display': lf['display'],
            })
    return {'arms': arms, 'components': components, 'load_ohm': load_ohm}


# ---------------------------------------------------------------------------
# S-parameters (vectorized over frequency, ABCD cascade)
# ---------------------------------------------------------------------------

def _safe_inv(x):
    x = np.where(np.abs(x) < 1e-300, 1e-300, x)
    return 1.0 / x


# Component losses use a constant-Q model (Q independent of frequency):
#   inductor:  Z = jwL + R,  R = wL/Q    (series loss resistance)
#   capacitor: Y = jwC + G,  G = wC/Q    (parallel loss conductance)
# A leaf with 'q' missing or None is ideal.

def _leaf_impedance(leaf, s):
    w = np.abs(s.imag) if np.iscomplexobj(s) else np.abs(s)
    q = leaf.get('q')
    if leaf['kind'] == 'L':
        z = s * leaf['value']
        return z + w * leaf['value'] / q if q else z
    y = s * leaf['value']
    if q:
        y = y + w * leaf['value'] / q
    return _safe_inv(y)


def _leaf_admittance(leaf, s):
    if leaf['kind'] == 'C':
        w = np.abs(s.imag) if np.iscomplexobj(s) else np.abs(s)
        q = leaf.get('q')
        y = s * leaf['value']
        return y + w * leaf['value'] / q if q else y
    return _safe_inv(_leaf_impedance(leaf, s))


def apply_component_q(arms, q_inductor=None, q_capacitor=None, overrides=None):
    """
    Set the Q used in the analysis on every part: an individual override
    (by element name) if given, otherwise the global Q for its kind.
    None / math.inf means ideal (lossless).
    """
    overrides = overrides or {}
    for arm in arms:
        for leaf in _leaves(arm['net']):
            q = overrides.get(leaf['name'], q_inductor if leaf['kind'] == 'L' else q_capacitor)
            leaf['q'] = None if (q is None or q == math.inf) else float(q)
            leaf['q_individual'] = leaf['name'] in overrides


def _impedance(tree, s):
    if isinstance(tree, tuple):
        if tree[0] == 'ser':
            return sum(_impedance(c, s) for c in tree[1])
        return _safe_inv(_admittance(tree, s))
    return _leaf_impedance(tree, s)


def _admittance(tree, s):
    if isinstance(tree, tuple):
        if tree[0] == 'par':
            return sum(_admittance(c, s) for c in tree[1])
        return _safe_inv(_impedance(tree, s))
    return _leaf_admittance(tree, s)


def calculate_s_parameters(arms, Z0, frequencies, Z_load=None):
    """
    Calculate the S-parameters of the ladder between a Z0 source and a Z_load
    termination (Z_load = Z0 if not given). Port 1 is referenced to Z0, port 2 to
    Z_load, so S21 is the transducer gain and S11 the input match.

    Returns dict with 'S11_db', 'S21_db' and linear magnitudes 'S11_mag', 'S21_mag'.
    """
    s = 2j * np.pi * np.asarray(frequencies, dtype=float)
    A = np.ones_like(s)
    B = np.zeros_like(s)
    C = np.zeros_like(s)
    D = np.ones_like(s)
    with np.errstate(all='ignore'):
        for arm in arms:
            if arm['pos'] == 'series':
                Z = _impedance(arm['net'], s)        # [[1, Z], [0, 1]]
                A, B, C, D = A, A * Z + B, C, C * Z + D
            else:
                Y = _admittance(arm['net'], s)       # [[1, 0], [Y, 1]]
                A, B, C, D = A + B * Y, B, C + D * Y, D
        if isinstance(Z_load, SingleTerm):
            # Singly terminated: S21 is the transfer (k-normalized), S11 / S22 are the
            # reflections of the impedances seen at the ports against Z0
            t, R = Z_load, Z_load.r
            if t.mode == 'src':
                if t.far == 'open':
                    T, Zin = 1 / (A + R * C), A / C          # V2 / E
                else:
                    T, Zin = R / (B + R * D), B / D          # R I2 / E
                Zout = (D * R + B) / (C * R + A)
            else:
                if t.far == 'vsrc':
                    T, Zout = 1 / (A + B / R), B / A         # V2 / E
                else:
                    T, Zout = 1 / (R * C + D), D / C         # V2 / (R Is)
                Zin = (A * R + B) / (C * R + D)
            S21 = t.k * T
            S11 = (Zin - Z0) / (Zin + Z0)
            S22 = (Zout - Z0) / (Zout + Z0)
        else:
            R1 = Z0
            R2 = Z0 if Z_load is None else Z_load
            den = A * R2 + B + C * R1 * R2 + D * R1
            S11 = (A * R2 + B - C * R1 * R2 - D * R1) / den
            S21 = 2 * math.sqrt(R1 * R2) / den              # = S12 (reciprocal network)
            S22 = (-A * R2 + B - C * R1 * R2 + D * R1) / den
            Zin = (A * R2 + B) / (C * R2 + D)               # input impedance, output loaded by R2
    S11 = np.nan_to_num(S11, nan=1.0)
    S21 = np.nan_to_num(S21, nan=0.0)
    S22 = np.nan_to_num(S22, nan=1.0)
    S11_mag = np.nan_to_num(np.abs(S11), nan=1.0)
    S21_mag = np.nan_to_num(np.abs(S21), nan=0.0)
    return {
        'S11_db': 20 * np.log10(np.maximum(S11_mag, 1e-12)),
        'S21_db': 20 * np.log10(np.maximum(S21_mag, 1e-12)),
        'S11_mag': S11_mag,
        'S21_mag': S21_mag,
        'S11': S11,                 # complex values, for Touchstone export
        'S21': S21,
        'S12': S21.copy(),
        'S22': S22,
        'Zin': Zin,                 # complex input impedance (ohms); inf/nan at an open circuit
    }


# ---------------------------------------------------------------------------
# Schematic drawing
#
# Each arm's network is laid out recursively along an axis: horizontal for
# series arms (on the signal line) and downward for shunt arms. Series
# combinations are chained along the axis, parallel combinations are placed
# side by side between two bus bars. Every symbol draws its own leads to the
# full span it is given, so all connections are continuous. Each part's label
# gets reserved space beside it so text never overlaps a symbol.
# ---------------------------------------------------------------------------

SCH_LW = 1.2          # wire / symbol line width (points)
SCH_COLOR = 'black'

LEAF_LEN = 1.8        # length of one horizontal L or C symbol incl. leads (grid units)
LEAF_LEN_V = 1.3      # length of one vertical L or C symbol incl. leads
SYM_HALF = 0.3        # half-width of a symbol across its axis
LBL_H = 0.95          # label room across a horizontal part (2 text lines)
LBL_V = 1.9           # label room beside a vertical part
PAR_GAP = 0.25        # gap between parallel branches
PAR_BUS = 0.35        # bus stub length at each end of a parallel group
ARM_PAD = 0.25        # wire added each side of an arm on the signal line
W_PORT = 0.8          # lead from port terminal to first/last arm
SHUNT_DROP = 0.4      # wire from signal line down to a shunt network


def _wire(ax, xs, ys):
    ax.plot(xs, ys, color=SCH_COLOR, linewidth=SCH_LW, solid_capstyle='round')


def _dot(ax, x, y):
    ax.plot([x], [y], 'o', color=SCH_COLOR, markersize=3.5)


def sym_ground(ax, x, y):
    """Ground symbol whose connection point is (x, y)."""
    _wire(ax, [x, x], [y, y - 0.15])
    for i, half in enumerate((0.35, 0.22, 0.09)):
        yy = y - 0.15 - i * 0.12
        _wire(ax, [x - half, x + half], [yy, yy])


def sym_port(ax, x, y, name, side=0):
    """Open-circle port terminal with name: above it (side 0), or beside it on the outside
    (side -1 = left of the input, +1 = right of the output), which keeps the space above the
    first and last part free for their labels."""
    ax.add_patch(patches.Circle((x, y), 0.12, fill=True, facecolor='white',
                                edgecolor=SCH_COLOR, linewidth=SCH_LW, zorder=3))
    if side:
        ax.text(x + side * 0.22, y, name, ha='right' if side < 0 else 'left', va='center',
                fontsize=9, fontweight='bold')
    else:
        ax.text(x, y + 0.35, name, ha='center', va='bottom', fontsize=9, fontweight='bold')


class _Frame:
    """Maps (a = distance along axis, l = lateral offset) to (x, y)."""
    def __init__(self, x0, y0, orient):
        self.x0, self.y0, self.orient = x0, y0, orient

    def pt(self, a, l):
        if self.orient == 'h':
            return self.x0 + a, self.y0 + l
        return self.x0 + l, self.y0 - a

    def line(self, ax, a0, l0, a1, l1):
        x0, y0 = self.pt(a0, l0)
        x1, y1 = self.pt(a1, l1)
        _wire(ax, [x0, x1], [y0, y1])


def _layout(tree, orient, side):
    """Return a layout dict: len (along axis), neg/pos (lateral extent incl. labels)."""
    if isinstance(tree, dict):
        lbl = LBL_H if orient == 'h' else LBL_V
        return {'tree': tree, 'side': side, 'len': LEAF_LEN if orient == 'h' else LEAF_LEN_V,
                'neg': SYM_HALF + (lbl if side < 0 else 0),
                'pos': SYM_HALF + (lbl if side > 0 else 0)}
    op, children = tree
    if op == 'ser':
        kids = [_layout(c, orient, side) for c in children]
        return {'tree': tree, 'kids': kids, 'len': sum(k['len'] for k in kids),
                'neg': max(k['neg'] for k in kids), 'pos': max(k['pos'] for k in kids)}
    # parallel: first branch labelled on the negative side, the rest on the positive side
    kids = [_layout(c, orient, -1 if i == 0 else +1) for i, c in enumerate(children)]
    offs = [0.0]
    for i in range(1, len(kids)):
        offs.append(offs[-1] + kids[i - 1]['pos'] + PAR_GAP + kids[i]['neg'])
    centre = (offs[0] + offs[-1]) / 2
    rel = [o - centre for o in offs]
    return {'tree': tree, 'kids': kids, 'rel': rel,
            'len': max(k['len'] for k in kids) + 2 * PAR_BUS,
            'neg': max(k['neg'] - r for k, r in zip(kids, rel)),
            'pos': max(k['pos'] + r for k, r in zip(kids, rel))}


def _draw_leaf(ax, fr, lay, a0, l0, fs, label):
    leaf = lay['tree']
    length = lay['len']
    a1 = a0 + length
    body = min(1.0, length - 0.4)
    b0, b1 = a0 + (length - body) / 2, a0 + (length + body) / 2
    if leaf['kind'] == 'L':
        fr.line(ax, a0, l0, b0, l0)
        fr.line(ax, b1, l0, a1, l0)
        n_loops = 4
        seg = body / n_loops
        for i in range(n_loops):
            cx, cy = fr.pt(b0 + seg * (i + 0.5), l0)
            if fr.orient == 'h':
                arc = patches.Arc((cx, cy), seg, 0.55, theta1=0, theta2=180,
                                  color=SCH_COLOR, linewidth=SCH_LW)
            else:
                arc = patches.Arc((cx, cy), 0.55, seg, theta1=-90, theta2=90,
                                  color=SCH_COLOR, linewidth=SCH_LW)
            ax.add_patch(arc)
    else:
        gap = 0.18
        am = (a0 + a1) / 2
        p0, p1 = am - gap / 2, am + gap / 2
        fr.line(ax, a0, l0, p0, l0)
        fr.line(ax, p1, l0, a1, l0)
        fr.line(ax, p0, l0 - SYM_HALF, p0, l0 + SYM_HALF)
        fr.line(ax, p1, l0 - SYM_HALF, p1, l0 + SYM_HALF)
    # label
    side = lay['side']
    x, y = fr.pt((a0 + a1) / 2, l0 + side * (SYM_HALF + 0.12))
    if fr.orient == 'h':
        ha, va = 'center', ('bottom' if side > 0 else 'top')
    else:
        ha, va = ('left' if side > 0 else 'right'), 'center'
    hl = leaf.get('highlight')
    txt = label(leaf)
    art = ax.text(x, y, txt, ha=ha, va=va, fontsize=fs, linespacing=1.1,
                  color='#C00000' if hl else 'black', fontweight='bold' if hl else 'normal')
    if not hasattr(ax, 'leaf_texts'):
        ax.leaf_texts = {}
    ax.leaf_texts[leaf['name']] = (art, txt != leaf['name'])    # for fast label updates in Tune mode


def _leaf_anchors(fr, lay, a0, l0, out):
    """Where each part's symbol sits (same walk as _draw): (leaf, orient, x, y, side)"""
    tree = lay['tree']
    if isinstance(tree, dict):
        x, y = fr.pt(a0 + lay['len'] / 2, l0)
        out.append((tree, fr.orient, x, y, lay['side']))
        return
    if tree[0] == 'ser':
        a = a0
        for k in lay['kids']:
            _leaf_anchors(fr, k, a, l0, out)
            a += k['len']
        return
    for k, r in zip(lay['kids'], lay['rel']):
        _leaf_anchors(fr, k, a0 + (lay['len'] - k['len']) / 2, l0 + r, out)


def _label_rooms(anchors, x_min, x_max):
    """
    Width (grid units) available to each part's label. A label above / below a horizontal part
    may reach halfway to the next label on the same side; a label beside a vertical part may
    reach the next vertical part in that direction (or the edge of the drawing), less a gap.
    """
    rooms = []
    for i, (lf, orient, x, y, side) in enumerate(anchors):
        if orient == 'h':
            d = [abs(x2 - x) for j, (_l, o2, x2, y2, s2) in enumerate(anchors)
                 if j != i and o2 == 'h' and s2 == side and abs(y2 - y) < LBL_H]
            rooms.append(min(d) if d else 2 * LEAF_LEN)
        else:
            start = x + side * (SYM_HALF + 0.12)
            d = []
            for j, (_l, o2, x2, y2, s2) in enumerate(anchors):
                if j == i or o2 != 'v' or abs(y2 - y) > LEAF_LEN_V or (x2 - x) * side <= 0:
                    continue
                gap = abs(x2 - start) - SYM_HALF - 0.15
                if s2 == -side:                 # that part's label faces this one: share the gap
                    gap /= 2
                d.append(gap)
            edge = (x_max - start) if side > 0 else (start - x_min)
            rooms.append(max(LBL_V, min(d + [edge])))
    return rooms


def _draw(ax, fr, lay, a0, l0, fs, label):
    tree = lay['tree']
    if isinstance(tree, dict):
        _draw_leaf(ax, fr, lay, a0, l0, fs, label)
        return
    if tree[0] == 'ser':
        a = a0
        for k in lay['kids']:
            _draw(ax, fr, k, a, l0, fs, label)
            a += k['len']
        return
    # parallel
    a1 = a0 + lay['len']
    rel = lay['rel']
    fr.line(ax, a0, l0 + rel[0], a0, l0 + rel[-1])        # input bus
    fr.line(ax, a1, l0 + rel[0], a1, l0 + rel[-1])        # output bus
    for k, r in zip(lay['kids'], rel):
        start = a0 + (lay['len'] - k['len']) / 2
        fr.line(ax, a0, l0 + r, start, l0 + r)
        fr.line(ax, start + k['len'], l0 + r, a1, l0 + r)
        _draw(ax, fr, k, start, l0 + r, fs, label)


def arm_notches(arm, f_lo=1.0, f_hi=1e12, n=24001):
    """
    Finite transmission zeros (Hz) made by one arm: where a shunt arm's impedance is zero
    (series resonance to ground) or a series arm's impedance is infinite (parallel
    resonance in the signal path). Found as the -/+ sign changes of the reactance
    (shunt) or susceptance (series), which rise monotonically between their poles.
    A single L or C, a plain band-pass / band-stop resonator, gives none.
    """
    net = arm['net']
    if not isinstance(net, tuple):
        return []
    f = np.logspace(math.log10(f_lo), math.log10(f_hi), n)
    fn = (_impedance if arm['pos'] == 'shunt' else _admittance)
    with np.errstate(all='ignore'):
        x = np.imag(fn(net, 2j * np.pi * f))
    out = []
    for i in np.nonzero((x[:-1] < 0) & (x[1:] > 0))[0]:
        a, b = f[i], f[i + 1]
        for _ in range(60):
            m = math.sqrt(a * b)
            with np.errstate(all='ignore'):
                xm = float(np.imag(fn(net, np.array([2j * np.pi * m])))[0])
            if xm < 0:
                a = m
            else:
                b = m
        out.append(math.sqrt(a * b))
    return out


def notch_text(freqs_hz):
    """'notch 195.9 MHz' or 'notch 812.3 / 1231 MHz'"""
    return "notch " + " / ".join(f"{fz / 1e6:.4g}" for fz in freqs_hz) + " MHz"


def annotate_notches(arms):
    """
    Notch annotations for the schematic: a shunt arm's notch frequencies go on its last
    capacitor's label (leaf['notch']), a series arm's under the whole arm (arm['notch']).
    An all-pole band-stop filter, whose resonators all simply block at f0, is not annotated.
    """
    found = []
    for arm in arms:
        leaves = _leaves(arm['net'])
        for lf in leaves:
            lf.pop('notch', None)
        arm.pop('notch', None)
        found.append((arm, leaves, arm_notches(arm)))
    every = [nz for _, _, nz in found if nz]
    if (len(every) > 1 and all(len(nz) == 1 for nz in every)
            and max(nz[0] for nz in every) - min(nz[0] for nz in every) < 1e-6 * every[0][0]):
        return
    for arm, leaves, nz in found:
        if not nz:
            continue
        if arm['pos'] == 'series':
            arm['notch'] = notch_text(nz)
        else:
            caps = [lf for lf in leaves if lf['kind'] == 'C'] or leaves
            caps[-1]['notch'] = notch_text(nz)


def leaf_label(leaf, with_value=True, one_line=False):
    """Schematic label of one part: name, value and (for a trap / tank) its notch.
    one_line: name and value side by side (labels of horizontal parts in a low drawing)"""
    if not with_value:
        return leaf['name']
    if one_line:
        return f"{leaf_name_text(leaf)}  {leaf['display']}"
    return (f"{leaf_name_text(leaf)}\n{leaf['display']}"
            + (f"\n{leaf['notch']}" if leaf.get('notch') else ""))


def leaf_name_text(leaf):
    """First label line: the part name, with the E-series tolerance (e.g. 'L1 ±5%') when
    standard values are used (the second line is the active value)"""
    return leaf['name'] + (f" {leaf['series_tag']}" if leaf.get('series_tag') else "")


def _schematic_overlaps(ax):
    """True when any two texts of the schematic (part labels, notch notes, port names)
    overlap on screen. None when no renderer is available (nothing to check)."""
    try:
        renderer = ax.figure.canvas.get_renderer()
    except Exception:
        return None
    ax.apply_aspect()
    boxes = []
    for art in ax.texts:
        if not art.get_visible() or not art.get_text().strip():
            continue
        bb = art.get_window_extent(renderer)
        boxes.append((bb.x0 - 2.5, bb.y0 - 0.5, bb.x1 + 2.5, bb.y1 + 0.5, art.get_text()))
    for i in range(len(boxes)):
        a = boxes[i]
        for b in boxes[i + 1:]:
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                return True
    return False


def draw_schematic(ax, arms, filter_type, topology='T', source_ohm=None, load_ohm=None):
    """
    Draw the schematic with the part values as large as they fit. The label size is first
    estimated from the space around every part; the drawing is then checked for labels that
    overlap, and redrawn with a smaller font (or with name and value on one line beside the
    horizontal parts) until nothing overlaps. Values smaller than 6 pt are not shown: the
    labels are then the part names only.
    """
    auto = _draw_schematic_pass(ax, arms, filter_type, topology, source_ohm, load_ohm)
    if not auto['show_values'] or not _schematic_overlaps(ax):
        return
    def clean(one, fs):
        _draw_schematic_pass(ax, arms, filter_type, topology, source_ohm, load_ohm,
                             force=(True, one, fs))
        return not _schematic_overlaps(ax)

    best = None                                  # (font size, one_line): largest that fits
    for one in ([auto['one_line'], not auto['one_line']] if auto['can_one_line'] else [False]):
        start = min(8.5, auto['fs_one'] if one else auto['fs_two'])
        sizes = [6.0 + 0.5 * k for k in range(int((start - 6.0) / 0.5 + 1e-9) + 1)] if start >= 6 else []
        if best is not None:
            sizes = [s for s in sizes if s > best[0]]
        lo, hi = 0, len(sizes) - 1               # binary search: overlaps shrink with the font
        found = None
        while lo <= hi:
            mid = (lo + hi) // 2
            if clean(one, sizes[mid]):
                found, lo = sizes[mid], mid + 1
            else:
                hi = mid - 1
        if found is not None and (best is None or found > best[0]):
            best = (found, one)
    if best is not None:
        clean(best[1], best[0])                  # redraw the winner (the last pass may differ)
        return
    _draw_schematic_pass(ax, arms, filter_type, topology, source_ohm, load_ohm,
                         force=(False, False, None))


def _draw_schematic_pass(ax, arms, filter_type, topology='T', source_ohm=None, load_ohm=None,
                         force=None):
    """
    Draw a schematic diagram of the filter (one attempt; see draw_schematic).
    force = (show_values, one_line, font size) overrides the automatic choice.

    Parameters:
    -----------
    ax : matplotlib axis
    arms : list            Filter arms from calculate_filter_values()['arms']
    filter_type : str      'Low-Pass', 'High-Pass', 'Band-Pass' or 'Band-Stop' (title)
    topology : str         'T' or 'Pi' (title)
    """
    from matplotlib.textpath import TextPath

    ax.clear()
    ax.axis('off')
    ax.leaf_texts = {}
    annotate_notches(arms)

    # --- layout of every arm -------------------------------------------------
    plan = []
    x = W_PORT
    max_drop = 0.0
    top = 0.9                      # room for port names
    bottom = 0.0
    for arm in arms:
        if arm['pos'] == 'series':
            lay = _layout(arm['net'], 'h', +1)
            width = lay['len'] + 2 * ARM_PAD
            top = max(top, lay['pos'])
            bottom = min(bottom, -lay['neg'] - (0.55 if arm.get('notch') else 0.0))
        else:
            lay = _layout(arm['net'], 'v', +1)
            width = lay['neg'] + lay['pos'] + 2 * ARM_PAD
            max_drop = max(max_drop, lay['len'])
        plan.append((arm, lay, x, width))
        x += width
    x_end = x + W_PORT
    has_shunt = any(a['pos'] == 'shunt' for a in arms)
    y_gnd = -(SHUNT_DROP + max_drop + 0.3) if has_shunt else 0.0
    y_min = min(bottom, y_gnd - 0.6) - 0.2
    y_max = top + 0.3

    # --- label font size from the space available on screen ---------------
    fig = ax.figure
    pos = ax.get_position()
    ax_w_pts = pos.width * fig.get_figwidth() * 72
    ax_h_pts = pos.height * fig.get_figheight() * 72
    pts_per_unit = min(ax_w_pts / (x_end + 1.0), ax_h_pts / (y_max - y_min))

    def text_w_pts(s, size=10):
        return TextPath((0, 0), s, size=size).get_extents().width

    comps = [lf for arm in arms for lf in _leaves(arm['net'])]
    widest_name = max((text_w_pts(leaf_name_text(lf)) for lf in comps), default=20)
    # Room for each label from the actual drawing (a value label may use the free space up to
    # its neighbours, not just a fixed width), so longer exact values still fit
    anchors = []
    for arm, lay, x0, width in plan:
        if arm['pos'] == 'series':
            _leaf_anchors(_Frame(x0 + ARM_PAD, 0.0, 'h'), lay, 0.0, 0.0, anchors)
        else:
            _leaf_anchors(_Frame(x0 + ARM_PAD + lay['neg'], -SHUNT_DROP, 'v'), lay, 0.0, 0.0, anchors)
    rooms = _label_rooms(anchors, -0.6, x_end + 0.6)
    # (notch lines are not counted: they sit beside a shunt part or above / below a tank,
    #  where the next labels are far enough away)
    def fits(lf, room, one_line):
        w = (text_w_pts(f"{leaf_name_text(lf)}  {lf['display']}") if one_line
             else max(text_w_pts(lf['display']), text_w_pts(leaf_name_text(lf))))
        return 10 * 0.85 * room * pts_per_unit / w
    line_room_pts = 0.9 * LBL_H * pts_per_unit            # height for label text
    vert = [fits(a[0], r, False) for a, r in zip(anchors, rooms) if a[1] == 'v']
    horiz = [(a[0], r) for a, r in zip(anchors, rooms) if a[1] == 'h']
    # two-line labels everywhere, or name and value on one line above / below horizontal
    # parts (better when the drawing is low and the horizontal parts have room beside them)
    fs_two = min(vert + [fits(lf, r, False) for lf, r in horiz] + [line_room_pts / 2.4])
    fs_one = min(vert + [fits(lf, r, True) for lf, r in horiz] + [line_room_pts / 1.25])
    one_line = bool(horiz) and fs_one > fs_two + 0.05 and fs_two < 7
    fs_full = fs_one if one_line else fs_two
    if force is not None and force[0]:
        one_line, fs_full = force[1], force[2]
    ax.one_line = {lf['name'] for lf, _r in horiz} if one_line else set()
    if fs_full is not None and fs_full >= 6 and (force is None or force[0]):
        show_values = True
        fs = min(8.5, fs_full)
    else:
        # Too crowded for values: show element names only (values are in the table)
        show_values = False
        room_pts = 0.85 * min(LEAF_LEN, LBL_V) * pts_per_unit
        fs = max(5, min(8.5, 10 * room_pts / widest_name, line_room_pts / 1.25))

    if not show_values:
        ax.one_line = set()

    def label(leaf):
        return leaf_label(leaf, show_values, leaf['name'] in ax.one_line)

    # --- draw ---------------------------------------------------------------
    ax.arm_notch_texts = {}
    sym_port(ax, 0.0, 0.0, 'IN', side=-1)
    _wire(ax, [0.12, W_PORT], [0, 0])
    for arm, lay, x0, width in plan:
        if arm['pos'] == 'series':
            _wire(ax, [x0, x0 + ARM_PAD], [0, 0])
            _wire(ax, [x0 + width - ARM_PAD, x0 + width], [0, 0])
            _draw(ax, _Frame(x0 + ARM_PAD, 0.0, 'h'), lay, 0.0, 0.0, fs, label)
            if show_values and arm.get('notch'):
                ax.arm_notch_texts[arms.index(arm)] = ax.text(
                    x0 + width / 2, -lay['neg'] - 0.1, arm['notch'], ha='center', va='top',
                    fontsize=fs, color='black')
        else:
            xn = x0 + ARM_PAD + lay['neg']                 # node on the signal line
            _wire(ax, [x0, x0 + width], [0, 0])
            _dot(ax, xn, 0)
            _wire(ax, [xn, xn], [0, -SHUNT_DROP])
            _draw(ax, _Frame(xn, -SHUNT_DROP, 'v'), lay, 0.0, 0.0, fs, label)
            y_end = -SHUNT_DROP - lay['len']
            _wire(ax, [xn, xn], [y_end, y_gnd])
            sym_ground(ax, xn, y_gnd)
    _wire(ax, [x_end - W_PORT, x_end - 0.12], [0, 0])
    sym_port(ax, x_end, 0.0, 'OUT', side=+1)
    if isinstance(load_ohm, SingleTerm):
        if load_ohm.mode == 'src':
            labels = ((0.0, f"RS = {load_ohm.r:.4g} Ω"), (x_end, load_ohm.far))
        else:
            labels = ((0.0, "ideal V source" if load_ohm.far == 'vsrc' else "ideal I source"),
                      (x_end, f"RL = {load_ohm.r:.4g} Ω"))
        for xp, txt in labels:
            ax.text(xp, -0.3, txt, ha='center', va='top', fontsize=8, color='#1F4E79',
                    fontweight='bold')
    elif source_ohm and load_ohm and abs(load_ohm - source_ohm) > 1e-6 * source_ohm:
        # unequal terminations: show both resistances under the ports
        for xp, txt in ((0.0, f"RS = {source_ohm:.4g} Ω"), (x_end, f"RL = {load_ohm:.4g} Ω")):
            ax.text(xp, -0.3, txt, ha='center', va='top', fontsize=8, color='#1F4E79',
                    fontweight='bold')

    # --- framing: register the extent, keep 1:1 scaling ---------------------
    ax.update_datalim([(-1.4, y_min), (x_end + 1.6, y_max)])     # room for IN / OUT beside the ports
    ax.margins(0)
    ax.set_aspect('equal', adjustable='datalim')
    ax.autoscale_view()
    title = f'{filter_type} Filter Schematic ({topology} topology)'
    series = next((lf['series'] for lf in comps if lf.get('series_tag')), None)
    if series:
        title += f'  -  {series} values (±{SERIES_TOL_PCT[series]} %)'
    if not show_values:
        title += '  (values in component table)'
    ax.set_title(title, fontsize=11, fontweight='bold')
    return {'show_values': show_values, 'one_line': bool(ax.one_line), 'fs_two': fs_two,
            'fs_one': fs_one, 'can_one_line': bool(horiz)}


# ---------------------------------------------------------------------------
# SPICE netlist export
# ---------------------------------------------------------------------------

def spice_value(value):
    """Format a value with a SPICE scale suffix (f p n u m k meg g), 6 significant digits"""
    if value == 0:
        return "0"
    suffixes = [(1e9, 'g'), (1e6, 'meg'), (1e3, 'k'), (1.0, ''), (1e-3, 'm'),
                (1e-6, 'u'), (1e-9, 'n'), (1e-12, 'p'), (1e-15, 'f')]
    for scale, suf in suffixes:
        if abs(value) >= scale * 0.9999995:
            return f"{value / scale:.6g}{suf}"
    return f"{value:.6e}"


def generate_spice_netlist(arms, impedance, title="LC filter", sweep=None, q_ref_freq=None,
                           load_ohm=None):
    """
    Build a SPICE netlist for the filter shown in the schematic.

    Parameters:
    -----------
    arms : list        Filter arms from calculate_filter_values()['arms']
    impedance : float  Source and load resistance (ohms)
    title : str        Text for the netlist title line
    sweep : dict       Optional AC sweep: {'start': Hz, 'stop': Hz, 'log': bool, 'points': int}
    q_ref_freq : float Frequency (Hz) at which finite component Q is converted to a
                       fixed loss resistor (series R for L, parallel R for C)

    Circuit: V1 (AC 2 V) -> RS -> filter -> RL. With AC 2 the output voltage
    V(out) equals S21 directly (0 dB in the passband).
    Node names: 'in' = filter input, 'out' = filter output, n1, n2 ... =
    junctions between arms, x1, x2 ... = internal nodes inside an arm.
    """
    lines = []
    internal = [0]

    def new_internal():
        internal[0] += 1
        return f"x{internal[0]}"

    lossy = []

    def emit(tree, n1, n2):
        if isinstance(tree, dict):
            name, val, q = tree['name'], tree['value'], tree.get('q')
            if q and q_ref_freq:
                w = 2 * math.pi * q_ref_freq
                if tree['kind'] == 'L':
                    mid = new_internal()
                    lines.append(f"{name:<6} {n1:<5} {mid:<5} {spice_value(val)}")
                    lines.append(f"{'R' + name:<6} {mid:<5} {n2:<5} {spice_value(w * val / q)}"
                                 f"   ; Q={q:g}")
                else:
                    lines.append(f"{name:<6} {n1:<5} {n2:<5} {spice_value(val)}")
                    lines.append(f"{'R' + name:<6} {n1:<5} {n2:<5} {spice_value(q / (w * val))}"
                                 f"   ; Q={q:g}")
                lossy.append(name)
                return
            lines.append(f"{name:<6} {n1:<5} {n2:<5} {spice_value(val)}")
            return
        op, children = tree
        if op == 'par':
            for c in children:
                emit(c, n1, n2)
        else:
            node = n1
            for i, c in enumerate(children):
                nxt = n2 if i == len(children) - 1 else new_internal()
                emit(c, node, nxt)
                node = nxt

    n_series = sum(1 for a in arms if a['pos'] == 'series')
    out_node = 'out' if n_series else 'in'
    node = 'in'
    k = 0
    for arm in arms:
        kind = 'series' if arm['pos'] == 'series' else 'shunt'
        lines.append(f"* arm {arm['num']}: {kind}")
        if arm['pos'] == 'series':
            k += 1
            nxt = 'out' if k == n_series else f"n{k}"
            emit(arm['net'], node, nxt)
            node = nxt
        else:
            emit(arm['net'], node, '0')

    if isinstance(load_ohm, SingleTerm):
        return _spice_single(lines, lossy, out_node, impedance, title, sweep, q_ref_freq, load_ohm)
    r = spice_value(impedance)
    r_load = impedance if load_ohm is None else load_ohm
    # source amplitude 2*sqrt(Rs/RL) makes V(out) equal to S21 also for unequal terminations
    v_ac = 2 * math.sqrt(impedance / r_load)
    head = [
        f"* {title}",
        "* Generated by RF Filter LC Designer",
        ("* V(out) = S21 (AC source is 2 V so the matched passband reads 0 dB)" if r_load == impedance else
         "* V(out) = S21"),
        "*",
        f"V1     src   0     AC {spice_value(v_ac)}",
        f"RSOURCE src  in    {r}",
    ]
    if lossy:
        head[3:3] = [f"* Component Q modelled as fixed loss resistors (R<part>) set for "
                     f"{q_ref_freq / 1e6:g} MHz:",
                     "*   inductor: series R = 2*pi*f*L/Q, capacitor: parallel R = Q/(2*pi*f*C).",
                     "*   The designer itself uses constant Q, so the two agree exactly at that "
                     "frequency only."]
    if abs(r_load - impedance) > 1e-9 * impedance:
        head[3:3] = [f"* Unequal terminations: RS = {impedance:g} ohm, RL = {r_load:.6g} ohm; the AC "
                     f"amplitude 2*sqrt(RS/RL) keeps V(out) = S21."]
    tail = [f"RLOAD  {out_node:<5} 0     {spice_value(r_load)}"]
    if sweep:
        start, stop = sweep['start'], sweep['stop']
        if sweep.get('log', True):
            decades = max(math.log10(stop / start), 1e-6)
            per_dec = max(10, int(round(sweep.get('points', 1001) / decades)))
            tail.append(f".ac dec {per_dec} {spice_value(start)} {spice_value(stop)}")
        else:
            start = max(start, stop * 1e-6)          # SPICE cannot analyze at 0 Hz
            tail.append(f".ac lin {sweep.get('points', 1001)} {spice_value(start)} {spice_value(stop)}")
    tail += ["* LTspice: .net I(RLOAD) V1 calculates S,Y,H and Z parameters",
             "* LTspice: plot V(out) for S21 in dB",
             "* ngspice: plot db(v(out))",
             ".end"]
    # First line is a comment: classic SPICE takes line 1 as the title, LTspice parses it as a
    # statement, and "* ..." is accepted by both.
    return "\n".join(head + lines + tail) + "\n"


def _spice_ac_line(sweep):
    start, stop = sweep['start'], sweep['stop']
    if sweep.get('log', True):
        decades = max(math.log10(stop / start), 1e-6)
        per_dec = max(10, int(round(sweep.get('points', 1001) / decades)))
        return f".ac dec {per_dec} {spice_value(start)} {spice_value(stop)}"
    start = max(start, stop * 1e-6)          # SPICE cannot analyze at 0 Hz
    return f".ac lin {sweep.get('points', 1001)} {spice_value(start)} {spice_value(stop)}"


def _spice_single(lines, lossy, out_node, impedance, title, sweep, q_ref_freq, term):
    """Test bench of a singly terminated filter. The source amplitude k (the pass-band
    normalization) makes the plotted node read S21 = the normalized transfer directly."""
    r = spice_value(term.r)
    amp = spice_value(term.k)
    head = [f"* {title}",
            "* Generated by RF Filter LC Designer",
            f"* Singly terminated: {term.describe()}"]
    if term.mode == 'src':
        head += [f"*   resistor {term.r:g} ohm at the source; AC amplitude {term.k:.6g} V (pass-band "
                 "normalization)", "*"]
        head += [f"V1     src   0     AC {amp}", f"RSOURCE src  in    {r}"]
        if term.far == 'open':
            head.insert(3, "* V(out) = S21 (normalized voltage transfer V(out)/E)")
            tail = [f"RLOAD  {out_node:<5} 0     1G      ; open output (1 Gohm keeps the node defined)"]
            plot = "V(out)"
        else:
            head.insert(3, "* V(s21) = S21 = R x short-circuit output current (normalized)")
            tail = [f"VSENSE {out_node:<5} 0     0       ; short-circuited output (current sense)",
                    f"HS21   s21   0     VSENSE {r}"]
            plot = "V(s21)"
    else:
        head += [f"*   resistor {term.r:g} ohm at the load", "*"]
        if term.far == 'vsrc':
            head.insert(3, "* V(out) = S21 (normalized voltage transfer V(out)/E, ideal voltage source)")
            head += [f"V1     in    0     AC {amp}"]
        else:
            head.insert(3, "* V(out) = S21 (normalized transfer V(out)/(R*Is), ideal current source)")
            head += [f"I1     0     in    AC {spice_value(term.k / term.r)}"]
        tail = [f"RLOAD  {out_node:<5} 0     {r}"]
        plot = "V(out)"
    if lossy:
        head[4:4] = [f"* Component Q modelled as fixed loss resistors (R<part>) set for "
                     f"{q_ref_freq / 1e6:g} MHz:",
                     "*   inductor: series R = 2*pi*f*L/Q, capacitor: parallel R = Q/(2*pi*f*C)."]
    if sweep:
        tail.append(_spice_ac_line(sweep))
    tail += [f"* LTspice: plot {plot} for S21 in dB",
             f"* ngspice: plot db({plot.lower()})",
             ".end"]
    return "\n".join(head + lines + tail) + "\n"


# ---------------------------------------------------------------------------
# LTspice schematic (.asc) export
#
# Same method as diplexer.py: every part is placed from the pin positions of
# LTspice's own symbols, so the wiring is correct by construction. Wires only
# ever meet at their end points (never in the middle of another wire or on a
# pin), which is how LTspice makes a connection.
#   - the signal rail runs left to right: source V1 + RS, then the filter arms,
#     then the load RL;
#   - series arms sit on the rail; parallel branches inside them stack upward;
#   - shunt arms hang down from the rail; parallel branches inside them step
#     to the right; every shunt arm ends on a common ground line.
# ---------------------------------------------------------------------------

ASC_RAIL_Y = 0            # y of the signal rail
ASC_LEAD = 32             # wire either side of a series arm
ASC_PAD = {'v': 16, 'h': 48}   # wire in front of each part inside an arm (room for labels)
ASC_SHUNT_INSET = 48      # rail length before a shunt arm
ASC_SHUNT_DROP = 48       # rail down to the first part of a shunt arm
ASC_SHUNT_EXIT = 128      # rail length after a shunt arm (room for labels)
ASC_GND_CLEAR = 48        # deepest shunt arm to the ground line
ASC_PITCH_V = 160         # spacing of parallel branches in a shunt arm (to the right)
ASC_PITCH_H = 112         # spacing of parallel branches in a series arm (upward)

# Built-in LTspice symbols: pin offsets at orientation R0 (from their .asy files)
ASC_SYMBOLS = {
    "R": ("res", [(16, 16), (16, 96)]),
    "L": ("ind", [(16, 16), (16, 96)]),
    "C": ("cap", [(16, 0), (16, 64)]),
    "V": ("voltage", [(0, 16), (0, 96)]),
}
# Label windows LTspice writes for a part rotated 90 degrees (horizontal part)
ASC_H_WINDOWS = {
    "R": ["WINDOW 0 0 56 VBottom 2", "WINDOW 3 32 56 VTop 2"],
    "L": ["WINDOW 0 0 56 VBottom 2", "WINDOW 3 32 56 VTop 2"],
    "C": ["WINDOW 0 0 32 VBottom 2", "WINDOW 3 32 32 VTop 2"],
}
SPICE_EXPORT_FORMATS = (("cir", "SPICE netlist (.cir)"), ("asc", "LTspice schematic (.asc)"),
                        ("sch", "uSimmics schematic (.sch)"))


def _asc_rotate(x, y, orient):
    """Apply an LTspice orientation (R0/R90/R180/R270, M0/M90/...)"""
    if orient.startswith("M"):
        x = -x
    for _ in range(int(orient[1:]) // 90):
        x, y = -y, x
    return x, y


def _asc_span(kind):
    (_, (a, b)) = ASC_SYMBOLS[kind]
    return abs(b[1] - a[1])


def _asc_eng(v, digits=6):
    """Value with an LTspice suffix: 3.183e-10 -> '318.3p'"""
    if v == 0:
        return "0"
    for scale, suffix in ((1e9, "G"), (1e6, "Meg"), (1e3, "k"), (1.0, ""), (1e-3, "m"),
                          (1e-6, "u"), (1e-9, "n"), (1e-12, "p"), (1e-15, "f")):
        if abs(v) >= scale * 0.9999995:
            return f"{v / scale:.{digits}g}{suffix}"
    return f"{v:.{digits}g}"


def _netlist_nodes(arms):
    """(leaf, node_a, node_b) for every part, with the node names of generate_spice_netlist"""
    out, k_int = [], [0]

    def walk(tree, n1, n2):
        if isinstance(tree, dict):
            out.append((tree, n1, n2))
            return
        op, children = tree
        if op == 'par':
            for c in children:
                walk(c, n1, n2)
        else:
            node = n1
            for i, c in enumerate(children):
                k_int[0] += 1
                nxt = n2 if i == len(children) - 1 else f"x{k_int[0]}"
                walk(c, node, nxt)
                node = nxt
    n_series = sum(1 for a in arms if a['pos'] == 'series')
    node, k = 'in', 0
    for arm in arms:
        if arm['pos'] == 'series':
            k += 1
            nxt = 'out' if k == n_series else f"n{k}"
            walk(arm['net'], node, nxt)
            node = nxt
        else:
            walk(arm['net'], node, '0')
    return out, ('out' if n_series else 'in')


def _dc_floating_caps(arms):
    """Names of capacitors touching a node that has no DC path to ground (through
    inductors, the source or the terminations). SPICE needs a DC path for every
    node; such capacitors get Rpar=1G, which has no effect at RF."""
    parts, out_node = _netlist_nodes(arms)
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        parent[find(a)] = find(b)
    union('in', '0')                 # RS + V1
    union(out_node, '0')             # RL
    for leaf, a, b in parts:
        find(a), find(b)
        if leaf['kind'] == 'L':
            union(a, b)
    floating = {n for n in parent if find(n) != find('0')}
    return {leaf['name'] for leaf, a, b in parts
            if leaf['kind'] == 'C' and (a in floating or b in floating)}


def _inductor_loop_breakers(arms, zero_r_edges=()):
    """Inductors that close a loop made only of inductors (ground counts as one node).
    LTspice rejects such a loop with Rser=0 ("over-defined circuit matrix"), so these -
    and only these - keep a small series resistance."""
    parts, _ = _netlist_nodes(arms)
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    breakers = set()
    for a, b in zero_r_edges:              # ideal voltage sources / shorts at the ports
        parent[find(a)] = find(b)
    # Smallest inductors first, so the loop-closing ones - which get the resistance - are
    # the largest: 1 mOhm then has the least effect (highest Q).
    for leaf, a, b in sorted((p for p in parts if p[0]['kind'] == 'L'), key=lambda p: p[0]['value']):
        ra, rb = find(a), find(b)
        if ra == rb:
            breakers.add(leaf['name'])
        else:
            parent[ra] = rb
    return breakers


ASC_LOOP_RSER = "1m"      # series R for inductors that close an inductor loop (LTspice default)


def _asc_size(tree, orient):
    """(length along the arm, width across it) of a part tree"""
    pitch = ASC_PITCH_V if orient == 'v' else ASC_PITCH_H
    if isinstance(tree, dict):
        return ASC_PAD[orient] + _asc_span(tree['kind']), pitch
    op, children = tree
    sizes = [_asc_size(c, orient) for c in children]
    if op == 'ser':
        return sum(s[0] for s in sizes), max(s[1] for s in sizes)
    return max(s[0] for s in sizes), sum(s[1] for s in sizes)


class _AscSheet:
    """Collects WIRE / FLAG / SYMBOL / TEXT lines"""

    def __init__(self):
        self.wires, self.flags, self.syms, self.texts = [], [], [], []
        self.xmin = self.xmax = self.ymin = self.ymax = 0

    def _grow(self, x, y):
        self.xmin, self.xmax = min(self.xmin, x), max(self.xmax, x)
        self.ymin, self.ymax = min(self.ymin, y), max(self.ymax, y)

    def wire(self, x1, y1, x2, y2):
        if (x1, y1) != (x2, y2):
            self.wires.append(f"WIRE {x1} {y1} {x2} {y2}")
            self._grow(x1, y1)
            self._grow(x2, y2)

    def flag(self, x, y, name):
        self.flags.append(f"FLAG {x} {y} {name}")

    def text(self, x, y, s, align="Left"):
        self.texts.append(f"TEXT {x} {y} {align} 2 {s}")

    def place(self, kind, name, value, spice, orient, pin_idx, target, windows=()):
        """Put a symbol so that its pin pin_idx lands on target. Returns its pin points."""
        sym, pins = ASC_SYMBOLS[kind]
        pts = [_asc_rotate(px, py, orient) for px, py in pins]
        ox, oy = target[0] - pts[pin_idx][0], target[1] - pts[pin_idx][1]
        self.syms.append(f"SYMBOL {sym} {ox} {oy} {orient}")
        self.syms.extend(windows)
        self.syms.append(f"SYMATTR InstName {name}")
        self.syms.append(f"SYMATTR Value {value}")
        if spice:
            self.syms.append(f"SYMATTR SpiceLine {spice}")
        p = [(ox + x, oy + y) for x, y in pts]
        for x, y in p:
            self._grow(x, y)
        return p

    def part(self, kind, name, value, spice, orient, a_pt, b_pt):
        """Part between two points on one vertical ('v') or horizontal ('h') line"""
        if orient == 'v':
            top, bot = self.place(kind, name, value, spice, "R0", 0, a_pt)
            return bot
        pins = [_asc_rotate(px, py, "R90") for px, py in ASC_SYMBOLS[kind][1]]
        idx = min(range(2), key=lambda i: pins[i][0])
        p = self.place(kind, name, value, spice, "R90", idx, a_pt, ASC_H_WINDOWS[kind])
        return p[1 - idx]


def build_ltspice_asc(arms, impedance, title="LC filter", sweep=None, q_ref_freq=None,
                      load_ohm=None):
    """
    A fully wired LTspice schematic (.asc text) of the filter with the same test bench as
    generate_spice_netlist: V1 (AC 2*sqrt(RS/RL)) -> RS -> filter -> RL, so V(out) = S21.
    Finite Q is written into the parts themselves (inductor Rser, capacitor Rpar, set at
    q_ref_freq); ideal inductors get Rser=0 (LTspice's default is 1 mOhm), except one
    inductor in each loop of inductors, which keeps 1 mOhm so the circuit is solvable.
    """
    sh = _AscSheet()
    single = load_ohm if isinstance(load_ohm, SingleTerm) else None
    floating = _dc_floating_caps(arms)
    zero_r = []
    if single is not None:
        _parts, out_node = _netlist_nodes(arms)
        if single.mode == 'load' and single.far == 'vsrc':
            zero_r.append(('in', '0'))           # ideal voltage source
        if single.mode == 'src' and single.far == 'short':
            zero_r.append((out_node, '0'))       # short-circuited output (VOUT = 0 V)
    loop_l = _inductor_loop_breakers(arms, zero_r)
    w_ref = 2 * math.pi * q_ref_freq if q_ref_freq else None
    lossy = []

    def spice_line(leaf):
        q = leaf.get('q')
        if leaf['kind'] == 'L':
            if q and w_ref:
                lossy.append(leaf['name'])
                return f"Rser={_asc_eng(w_ref * leaf['value'] / q)}"
            # Ideal: Rser=0, except where the inductor closes a loop of inductors (e.g. shunt L,
            # series L, shunt L via ground) - LTspice needs some resistance in such a loop.
            return f"Rser={ASC_LOOP_RSER}" if leaf['name'] in loop_l else "Rser=0"
        if q and w_ref:
            lossy.append(leaf['name'])
            return f"Rpar={_asc_eng(q / (w_ref * leaf['value']))}"
        return "Rpar=1G" if leaf['name'] in floating else ""

    def draw(tree, orient, origin, a0, b0, length):
        """Draw tree from axis position a0 to a0+length on line b0"""
        if orient == 'v':
            P = lambda a, b: (origin[0] + b, origin[1] + a)
        else:
            P = lambda a, b: (origin[0] + a, origin[1] - b)
        if isinstance(tree, dict):
            pad = ASC_PAD[orient]
            sh.wire(*P(a0, b0), *P(a0 + pad, b0))
            end = sh.part(tree['kind'], tree['name'], _asc_eng(tree['value']), spice_line(tree),
                          orient, P(a0 + pad, b0), None)
            sh.wire(*end, *P(a0 + length, b0))
            return
        op, children = tree
        sizes = [_asc_size(c, orient) for c in children]
        if op == 'ser':
            a = a0
            for i, (c, (ln, _)) in enumerate(zip(children, sizes)):
                ln = ln if i < len(children) - 1 else a0 + length - a
                draw(c, orient, origin, a, b0, ln)
                a += ln
            return
        # parallel: branches side by side, joined by bus wires at both ends
        offs, b = [], b0
        for _, wd in sizes:
            offs.append(b)
            b += wd
        for i in range(len(offs) - 1):
            sh.wire(*P(a0, offs[i]), *P(a0, offs[i + 1]))
            sh.wire(*P(a0 + length, offs[i]), *P(a0 + length, offs[i + 1]))
        for c, bb in zip(children, offs):
            draw(c, orient, origin, a0, bb, length)

    y = ASC_RAIL_Y
    if single is not None:
        r_load = single.r
        v_ac = single.k
        if single.mode == 'load' and single.far == 'isrc':
            v_ac = single.k * 1e9 / single.r      # current source: V1 behind 1 Gohm
    else:
        r_load = impedance if load_ohm is None else load_ohm
        v_ac = 2 * math.sqrt(impedance / r_load)
    shunt_len = [_asc_size(a['net'], 'v')[0] for a in arms if a['pos'] != 'series']
    v_len = _asc_span('V') + ASC_PAD['v']
    gnd = y + ASC_SHUNT_DROP + max(shunt_len + [v_len, _asc_span('R') + ASC_PAD['v']]) + ASC_GND_CLEAR

    # Source and RS
    sh.wire(0, y, 0, y + ASC_SHUNT_DROP)
    bot = sh.part('V', 'V1', f"AC {_asc_eng(v_ac)}", "", 'v', (0, y + ASC_SHUNT_DROP), None)
    sh.wire(*bot, 0, gnd)
    sh.flag(0, gnd, "0")
    sh.wire(0, y, ASC_LEAD, y)
    if single is not None and single.mode == 'load' and single.far == 'vsrc':
        end = (ASC_LEAD + 80, y)                  # ideal voltage source: no RS
        sh.wire(ASC_LEAD, y, *end)
    else:
        rs_val = "1G" if (single is not None and single.mode == 'load') else _asc_eng(
            single.r if single is not None else impedance)
        end = sh.part('R', 'RS', rs_val, "", 'h', (ASC_LEAD, y), None)
    x = end[0] + ASC_LEAD
    sh.wire(*end, x, y)
    sh.flag(x, y, "in")

    def shunt(x, tree, name_flag=None):
        bx = x + ASC_SHUNT_INSET
        sh.wire(x, y, bx, y)
        ln, wd = _asc_size(tree, 'v')
        sh.wire(bx, y, bx, y + ASC_SHUNT_DROP)
        draw(tree, 'v', (bx, y + ASC_SHUNT_DROP), 0, 0, ln)
        # every branch of the arm ends at its bottom level; one wire from there to ground
        sh.wire(bx, y + ASC_SHUNT_DROP + ln, bx, gnd)
        sh.flag(bx, gnd, "0")
        return bx, wd

    for arm in arms:
        if arm['pos'] == 'series':
            ln, _ = _asc_size(arm['net'], 'h')
            sh.wire(x, y, x + ASC_LEAD, y)
            draw(arm['net'], 'h', (x + ASC_LEAD, y), 0, 0, ln)
            x2 = x + ASC_LEAD + ln
            sh.wire(x2, y, x2 + ASC_LEAD, y)
            x = x2 + ASC_LEAD
        else:
            bx, wd = shunt(x, arm['net'])
            end_x = bx + max(ASC_SHUNT_EXIT, wd)
            sh.wire(bx, y, end_x, y)
            x = end_x
    if single is not None and single.mode == 'src':
        load = ({'kind': 'R', 'name': 'RL', 'value': 1e9} if single.far == 'open'
                else {'kind': 'V', 'name': 'VOUT', 'value': 0.0})
    else:
        load = {'kind': 'R', 'name': 'RL', 'value': r_load}
    bx, _ = shunt(x, load)
    sh.flag(bx, y, "out")

    # Notes and the analysis directive
    ty = gnd + 64
    notes = [f";{title}",
             ";Generated by RF Filter LC Designer"]
    if single is None:
        notes.append(";V(out) = S21: the source amplitude 2*sqrt(RS/RL) gives 0 dB at a lossless "
                     "reflection zero")
    else:
        notes.append(f";Singly terminated: {single.describe()}, {single.r:g} ohm at the "
                     f"{'source' if single.mode == 'src' else 'load'}; the AC amplitude "
                     f"{single.k:.6g} normalizes the pass band to 0 dB")
        if single.mode == 'src' and single.far == 'short':
            notes.append(f";VOUT (0 V) is the short circuit: S21 = I(VOUT)*{single.r:g} - plot "
                         f"I(VOUT)*{single.r:g}")
        elif single.mode == 'src':
            notes.append(";RL = 1G stands for the open output: S21 = V(out)")
        elif single.far == 'isrc':
            notes.append(";Ideal current source: V1 behind RS = 1G; S21 = V(out)")
        else:
            notes.append(";Ideal voltage source V1 (no RS): S21 = V(out)")
    if single is None and abs(r_load - impedance) > 1e-9 * impedance:
        notes.append(f";Unequal terminations: RS = {impedance:g} ohm, RL = {r_load:.6g} ohm")
    if lossy:
        notes.append(f";Part Q as Rser (inductors) / Rpar (capacitors) set for {q_ref_freq / 1e6:g} MHz; "
                     "the designer uses constant Q, so they agree exactly there only")
    if floating:
        notes.append(f";{', '.join(sorted(floating))}: Rpar=1G gives the DC path SPICE needs "
                     "(no effect at RF)")
    notes.append(";Ideal inductors have Rser=0 (LTspice's default is 1 mOhm)")
    if loop_l and not all(n in lossy for n in loop_l):
        notes.append(f";{', '.join(sorted(n for n in loop_l if n not in lossy))}: Rser=1m because each "
                     "closes a loop of inductors, which LTspice cannot solve with zero resistance")
    for line in notes:
        sh.text(0, ty, line)
        ty += 32
    if sweep:
        start, stop = sweep['start'], sweep['stop']
        if sweep.get('log', True):
            decades = max(math.log10(stop / start), 1e-6)
            per_dec = max(10, int(round(sweep.get('points', 1001) / decades)))
            directive = f"!.ac dec {per_dec} {_asc_eng(start)} {_asc_eng(stop)}"
        else:
            start = max(start, stop * 1e-6)
            directive = f"!.ac lin {sweep.get('points', 1001)} {_asc_eng(start)} {_asc_eng(stop)}"
        sh.text(0, ty + 16, directive)
        ty += 48
        # Two-port network parameters (S, Y, H, Z) of the filter, referenced to RS and RL
        if single is None:
            sh.text(0, ty, "!.net I(RL) V1")
            ty += 32
    width = max(sh.xmax + 192, 880)
    height = ty + 64 - min(sh.ymin, 0)
    lines = ["Version 4", f"SHEET 1 {width} {height}"]
    lines += sh.wires + sh.flags + sh.syms + sh.texts
    return "\n".join(lines) + "\n"



# ---------------------------------------------------------------------------
# uSimmics 5.9 / QucsStudio schematic writer (from usimmics_sch.py)
#
# File format (as written by uSimmics 5.9):
#     <QucsStudio Schematic 5.9>
#     <Properties> key=value lines </Properties>
#     <Symbol> </Symbol>
#     <Components>
#       TYPE NAME ACTIVE X Y TEXT_DX TEXT_DY ROTATE "val"vis"val"vis...
#     </Components>
#     <Wires>  X1 Y1 X2 Y2  </Wires>
#     <Diagrams> </Diagrams>
#     <Paintings>  Text X Y SIZE #COLOR ANGLE text-with-\n-escapes  </Paintings>
# Component properties are positional: uSimmics matches them by order, not by
# name. Wires only connect at their end points, so any wire that has a pin or
# another wire's end point in its middle is split automatically.
# ---------------------------------------------------------------------------

USIM_GRID = 10


@dataclass
class ComponentType:
    type: str                     # type keyword in the file, e.g. "L", ".SP"
    prefix: str                   # name prefix for auto-numbering, e.g. "L"
    props: list                   # [(name, default_value, visible), ...]
    ports: list                   # pin offsets at rotation 0: [(dx, dy), ...]
    text: dict                    # rotation -> (text_dx, text_dy)
    fixed_name: Optional[str] = None  # e.g. "*" for GND


# Default label offsets: horizontal parts put the label below, vertical parts to the right
_DEFAULT_TEXT = {0: (-26, 10), 1: (17, -26), 2: (-26, 10), 3: (17, -26)}

LIBRARY: dict = {}               # type keyword -> ComponentType


def register(type_, prefix, props, ports=(), text=None, fixed_name=None):
    """Add or replace a component type in the library"""
    if text is None:
        text = dict(_DEFAULT_TEXT)
    elif isinstance(text, tuple):
        text = {r: text for r in range(4)}
    else:
        text = {**_DEFAULT_TEXT, **text}
    ct = ComponentType(type_, prefix, list(props), list(ports), text, fixed_name)
    LIBRARY[type_] = ct
    return ct


# Types and property lists taken verbatim from a uSimmics 5.9 file.
# Names after the first property are descriptive labels only.
register("Pac", "P",
         [("Num", "1", 1), ("Z", "50", 1), ("P", "0 dBm", 0),
          ("f", "1 GHz", 0), ("Temp", "26.85", 0), ("Symbol", "con_2", 0)],
         ports=[(0, -30), (0, 30)],            # pin 1 (+) on top
         text={0: (18, -26), 2: (18, -26), 1: (-26, 10), 3: (-26, 10)})

register("L", "L",
         [("L", "1 nH", 1), ("I", "0", 0), ("p3", "", 0),
          ("Model", "inductor_1mH", 0)],
         ports=[(-30, 0), (30, 0)],
         text={0: (-26, 10), 1: (17, -26)})

register("C", "C",
         [("C", "1 pF", 1), ("V", "0", 0), ("p3", "", 0),
          ("Polarity", "neutral", 0), ("Package", "SMD0603", 0)],
         ports=[(-30, 0), (30, 0)],
         text={0: (-27, 10), 1: (17, -26)})

register("GND", "GND", [], ports=[(0, 0)], text=(0, 0), fixed_name="*")

register(".SP", "SP",
         [("Type", "log", 1), ("Start", "1MHz", 1), ("Stop", "100MHz", 1),
          ("Points", "500", 1), ("Noise", "no", 0), ("NoiseIP", "1", 0),
          ("NoiseOP", "2", 0), ("Mode", "none", 0)],
         ports=[], text=(0, 9))


_PROP_RE = re.compile(r'"([^"]*)"(\d)')
_COMP_RE = re.compile(
    r'^(\S+) (\S+) (\d) (-?\d+) (-?\d+) (-?\d+) (-?\d+) (-?\d+)\s*(.*)$')


def _parse_props(s: str):
    return [(v, int(f)) for v, f in _PROP_RE.findall(s)]


def register_from_line(line, prop_names=None, ports=(), prefix=None, text=None):
    """Register a component type by pasting its line from a .sch file.
    The values in the line become the defaults for new instances."""
    m = _COMP_RE.match(line.strip())
    if not m:
        raise ValueError(f"not a component line: {line!r}")
    type_, name = m.group(1), m.group(2)
    rot = int(m.group(8))
    vals = _parse_props(m.group(9))
    names = list(prop_names or [])
    names += [f"p{i + 1}" for i in range(len(names), len(vals))]
    props = [(n, v, f) for n, (v, f) in zip(names, vals)]
    if text is None:
        text = {rot: (int(m.group(6)), int(m.group(7)))}
    if prefix is None:
        prefix = re.sub(r"\d+$", "", name) or type_.lstrip(".")
    fixed = name if name == "*" else None
    return register(type_, prefix, props, ports, text, fixed)


def _usim_rotate(dx, dy, r):
    # uSimmics/Qucs rotation: each step maps (x, y) -> (y, -x)
    for _ in range(r % 4):
        dx, dy = dy, -dx
    return dx, dy


@dataclass
class Component:
    ctype: ComponentType
    name: str
    x: int
    y: int
    rotate: int = 0
    active: bool = True
    props: list = field(default_factory=list)   # [[value, visible], ...]
    text_dx: Optional[int] = None
    text_dy: Optional[int] = None

    def pin(self, n: int = 1):
        """Absolute (x, y) of pin n (1-based)"""
        if not self.ctype.ports:
            raise ValueError(f"no pin geometry known for type {self.ctype.type}")
        dx, dy = _usim_rotate(*self.ctype.ports[n - 1], self.rotate)
        return (self.x + dx, self.y + dy)

    @property
    def pins(self):
        return [self.pin(i + 1) for i in range(len(self.ctype.ports))]

    def __getitem__(self, key):
        return self.props[self._idx(key)][0]

    def __setitem__(self, key, value):
        self.props[self._idx(key)][0] = str(value)

    def show(self, key, visible=True):
        self.props[self._idx(key)][1] = int(visible)

    def _idx(self, key):
        if isinstance(key, int):
            return key
        for i, (n, _, _) in enumerate(self.ctype.props):
            if n == key:
                return i
        raise KeyError(key)

    def to_line(self):
        tdx, tdy = self.ctype.text.get(self.rotate % 4, (0, 0))
        if self.text_dx is not None:
            tdx = self.text_dx
        if self.text_dy is not None:
            tdy = self.text_dy
        head = (f"{self.ctype.type} {self.name} {int(self.active)} "
                f"{self.x} {self.y} {tdx} {tdy} {self.rotate}")
        if not self.props:
            return head
        return head + " " + "".join(f'"{v}"{int(f)}' for v, f in self.props)


def _escape_text(s: str) -> str:
    return s.replace("\\", "\\\\").replace("\n", "\\n")


def _unescape_text(s: str) -> str:
    return re.sub(r"\\(\\|n)", lambda m: "\n" if m.group(1) == "n" else "\\", s)


DEFAULT_PROPERTIES = {
    "View": "0,0,1039,800,1,0,0",
    "Grid": "10,10,1",
    "DataSet": "*.dat",
    "DataDisplay": "*.dpl",
    "OpenDisplay": "1",
    "showFrame": "0",
    "FrameText0": r"Title \n @PATH@@FILE@",
    "FrameText1": "Drawn By:",
    "FrameText2": "Date: @DATE@",
    "FrameText3": "Revision:",
}


class Schematic:
    VERSION = "5.9"

    def __init__(self, properties: Optional[dict] = None):
        self.properties = dict(DEFAULT_PROPERTIES)
        if properties:
            self.properties.update(properties)
        self.components = []          # [Component]
        self.wires = []               # [(x1, y1, x2, y2)]
        self.paintings: list = []      # ("Text", x, y, size, color, angle, text) or raw str
        self.symbol = []
        self.diagrams = []
        self.split_wires = True

    def add(self, type_, x, y, *values, name=None, rotate=0, active=True,
            text_offset=None, **kw):
        """Place a component. Positional values fill properties in order;
        keyword values set properties by name (e.g. Z="75")."""
        ct = LIBRARY[type_]
        props = [[str(d), int(v)] for _, d, v in ct.props]
        for i, val in enumerate(values):
            props[i][0] = str(val)
        names = [p[0] for p in ct.props]
        for k, val in kw.items():
            if k not in names:
                raise KeyError(f"{type_} has no property {k!r}; has {names}")
            props[names.index(k)][0] = str(val)
        if name is None:
            name = ct.fixed_name or self._next_name(ct.prefix)
        tdx, tdy = text_offset if text_offset else (None, None)
        c = Component(ct, name, int(x), int(y), rotate, active, props, tdx, tdy)
        self.components.append(c)
        return c

    def gnd(self, x, y=None):
        """Ground symbol at a point: gnd(x, y) or gnd(comp.pin(2))"""
        if y is None:
            x, y = x
        return self.add("GND", x, y)

    def wire(self, *points):
        """Polyline through the given (x, y) points"""
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if (x1, y1) != (x2, y2):
                self.wires.append((int(x1), int(y1), int(x2), int(y2)))

    def connect(self, a, b, route="hv"):
        (x1, y1), (x2, y2) = a, b
        if x1 == x2 or y1 == y2:
            self.wire(a, b)
        elif route == "hv":
            self.wire(a, (x2, y1), b)
        else:
            self.wire(a, (x1, y2), b)

    def text(self, x, y, text, size=12, color="#000000", angle=0):
        # uSimmics shows "\n" literally, so each line becomes its own Text painting
        dy = int(round(size * 1.6))
        for i, line in enumerate(str(text).split("\n")):
            self.paintings.append(("Text", int(x), int(y) + i * dy, size, color, angle, line))

    def _next_name(self, prefix):
        used = {c.name for c in self.components}
        n = 1
        while f"{prefix}{n}" in used:
            n += 1
        return f"{prefix}{n}"

    def _final_wires(self):
        wires = []
        seen = set()
        for w in self.wires:
            key = (min(w[:2], w[2:]), max(w[:2], w[2:]))
            if key not in seen:
                seen.add(key)
                wires.append(w)
        if not self.split_wires:
            return wires
        points = set()
        for x1, y1, x2, y2 in wires:
            points.add((x1, y1))
            points.add((x2, y2))
        for c in self.components:
            if c.ctype.ports:
                points.update(c.pins)
        out = []
        for x1, y1, x2, y2 in wires:
            if x1 == x2:
                lo, hi = sorted((y1, y2))
                cuts = sorted(py for px, py in points if px == x1 and lo < py < hi)
                pts = [(x1, y) for y in [y1] + (cuts if y1 < y2 else cuts[::-1]) + [y2]]
            elif y1 == y2:
                lo, hi = sorted((x1, x2))
                cuts = sorted(px for px, py in points if py == y1 and lo < px < hi)
                pts = [(x, y1) for x in [x1] + (cuts if x1 < x2 else cuts[::-1]) + [x2]]
            else:
                pts = [(x1, y1), (x2, y2)]
            for (a, b), (c_, d) in zip(pts, pts[1:]):
                out.append((a, b, c_, d))
        return out

    def to_string(self, newline="\n"):
        L = [f"<QucsStudio Schematic {self.VERSION}>", "<Properties>"]
        L += [f"{k}={v}" for k, v in self.properties.items()]
        L += ["</Properties>", "<Symbol>", *self.symbol, "</Symbol>",
              "<Components>"]
        L += [c.to_line() for c in self.components]
        L += ["</Components>", "<Wires>"]
        L += [f"{a} {b} {c} {d}" for a, b, c, d in self._final_wires()]
        L += ["</Wires>", "<Diagrams>", *self.diagrams, "</Diagrams>",
              "<Paintings>"]
        for p in self.paintings:
            if isinstance(p, str):
                L.append(p)
            else:
                _, x, y, size, color, angle, text = p
                L.append(f"Text {x} {y} {size} {color} {angle} "
                         f"{_escape_text(text)}")
        L += ["</Paintings>"]
        return newline.join(L) + newline

    def save(self, path, newline="\n"):
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(self.to_string(newline))

    @classmethod
    def load(cls, path):
        """Read a uSimmics .sch file. Unknown component types are registered
        automatically (without pin geometry)."""
        with open(path, encoding="utf-8") as f:
            lines = [ln.rstrip("\r\n") for ln in f]
        sch = cls(properties={})
        sch.properties = {}
        section = None
        for ln in lines:
            s = ln.strip()
            if s.startswith("<QucsStudio Schematic"):
                sch.VERSION = s[len("<QucsStudio Schematic"):].strip(" >")
                continue
            m = re.fullmatch(r"<(/?)(\w+)>", s)
            if m:
                section = None if m.group(1) else m.group(2)
                continue
            if not s:
                continue
            if section == "Properties":
                k, _, v = s.partition("=")
                sch.properties[k] = v
            elif section == "Symbol":
                sch.symbol.append(s)
            elif section == "Components":
                m = _COMP_RE.match(s)
                type_ = m.group(1)
                if type_ not in LIBRARY:
                    register_from_line(s)
                ct = LIBRARY[type_]
                c = Component(ct, m.group(2), int(m.group(4)), int(m.group(5)),
                              int(m.group(8)), m.group(3) == "1",
                              [[v, f] for v, f in _parse_props(m.group(9))],
                              int(m.group(6)), int(m.group(7)))
                sch.components.append(c)
            elif section == "Wires":
                sch.wires.append(tuple(int(t) for t in s.split()[:4]))
            elif section == "Diagrams":
                sch.diagrams.append(s)
            elif section == "Paintings":
                m = re.match(r"Text (-?\d+) (-?\d+) (\d+) (#\w+) (-?\d+) (.*)$", s)
                if m:
                    sch.paintings.append(("Text", int(m.group(1)), int(m.group(2)),
                                          int(m.group(3)), m.group(4),
                                          int(m.group(5)), _unescape_text(m.group(6))))
                else:
                    sch.paintings.append(s)
        return sch


# ---------------------------------------------------------------------------
# Filter -> uSimmics schematic
#
# Same layout method as the LTspice export: the signal rail runs left to right
# between the two power ports (Pac); series arms sit on the rail with parallel
# branches stacked above it, shunt arms hang down from the rail (parallel
# branches step to the right) and end in a ground symbol. An S-parameter
# simulation (.SP) matching the current plot sweep is added.
# ---------------------------------------------------------------------------

USIM_RAIL_Y = 200
USIM_PAD = {'v': 20, 'h': 40}     # wire in front of each part inside an arm
USIM_PITCH = {'v': 120, 'h': 80}  # spacing of parallel branches (shunt: right, series: up)
USIM_PART = 60                    # pin-to-pin length of L / C
USIM_LEAD = 20                    # wire either side of a series arm
USIM_INSET = 40                   # rail before a shunt arm
USIM_DROP = 30                    # rail down to the first part of a shunt arm
USIM_EXIT = 80                    # rail after a shunt arm (room for labels)
USIM_BIG, USIM_SMALL = 1e6, 1e-3  # port impedances standing for open / short / ideal sources


def _usim_value(v, unit):
    """'4.91789 nH' style value for uSimmics"""
    txt = spice_value(v)
    m = re.match(r"^([-+0-9.eE]+)([a-z]*)$", txt)
    num, suf = (m.group(1), m.group(2)) if m else (txt, "")
    suf = {"meg": "M", "g": "G"}.get(suf, suf)
    return f"{num} {suf}{unit}"


def _usim_size(tree, orient):
    if isinstance(tree, dict):
        return USIM_PAD[orient] + USIM_PART, USIM_PITCH[orient]
    op, children = tree
    sizes = [_usim_size(c, orient) for c in children]
    if op == 'ser':
        return sum(s[0] for s in sizes), max(s[1] for s in sizes)
    return max(s[0] for s in sizes), sum(s[1] for s in sizes)


def usimmics_single_ports(term, z0):
    """(port 1 Z, port 2 Z, correction dB) for a singly terminated design: the open / short /
    ideal-source end becomes a port of very high or very low impedance, and
    normalized T (dB) = S21 (dB) + correction"""
    if term.mode == 'src':
        if term.far == 'open':
            p1, p2, ratio = term.r, USIM_BIG, 2 * math.sqrt(term.r / USIM_BIG)
        else:
            p1, p2, ratio = term.r, USIM_SMALL, 2 * math.sqrt(USIM_SMALL / term.r)
    else:
        if term.far == 'vsrc':
            p1, p2, ratio = USIM_SMALL, term.r, 2 * math.sqrt(USIM_SMALL / term.r)
        else:
            p1, p2, ratio = USIM_BIG, term.r, 2 * math.sqrt(term.r / USIM_BIG)
    return p1, p2, 20 * math.log10(term.k / ratio)


def build_usimmics_schematic(arms, impedance, title="LC filter", sweep=None, q_ref_freq=None,
                             load_ohm=None):
    """
    uSimmics 5.9 / QucsStudio schematic of the filter (a Schematic object): power ports
    P1 / P2 with the design terminations, the network with its part names and values, and
    an S-parameter simulation over the current plot sweep. Ideal parts (component Q is
    listed in a note, not modelled).
    """
    sch = Schematic()
    y = USIM_RAIL_Y
    single = load_ohm if isinstance(load_ohm, SingleTerm) else None
    if single is not None:
        z1, z2, corr_db = usimmics_single_ports(single, impedance)
    else:
        z1, z2 = impedance, (impedance if load_ohm is None else load_ohm)
        corr_db = None

    def draw(tree, orient, origin, a0, b0, length):
        """Draw tree from axis position a0 to a0+length on line b0"""
        if orient == 'v':
            P = lambda a, b: (origin[0] + b, origin[1] + a)
        else:
            P = lambda a, b: (origin[0] + a, origin[1] - b)
        if isinstance(tree, dict):
            pad = USIM_PAD[orient]
            sch.wire(P(a0, b0), P(a0 + pad, b0))
            unit = 'H' if tree['kind'] == 'L' else 'F'
            val = _usim_value(tree['value'], unit)
            if orient == 'v':
                x, ya = P(a0 + pad, b0)
                part = sch.add(tree['kind'], x, ya + USIM_PART // 2, val, name=tree['name'], rotate=1)
                end = part.pin(1)                         # rotate 1: pin 2 on top, pin 1 below
            else:
                xa, yy = P(a0 + pad, b0)
                part = sch.add(tree['kind'], xa + USIM_PART // 2, yy, val, name=tree['name'])
                end = part.pin(2)
            sch.wire(end, P(a0 + length, b0))
            return
        op, children = tree
        sizes = [_usim_size(c, orient) for c in children]
        if op == 'ser':
            a = a0
            for i, (c, (ln, _)) in enumerate(zip(children, sizes)):
                ln = ln if i < len(children) - 1 else a0 + length - a
                draw(c, orient, origin, a, b0, ln)
                a += ln
            return
        offs, b = [], b0
        for _, wd in sizes:
            offs.append(b)
            b += wd
        sch.wire(P(a0, offs[0]), P(a0, offs[-1]))
        sch.wire(P(a0 + length, offs[0]), P(a0 + length, offs[-1]))
        for c, bb in zip(children, offs):
            draw(c, orient, origin, a0, bb, length)

    x0 = 100
    p1 = sch.add("Pac", x0, y + 80, Num=1, Z=f"{z1:g}")
    sch.gnd(p1.pin(2))
    sch.wire(p1.pin(1), (x0, y))
    x = x0 + 60                           # room for the port label
    sch.wire((x0, y), (x, y))
    depth = 80 + 30
    for arm in arms:
        if arm['pos'] == 'series':
            ln, _ = _usim_size(arm['net'], 'h')
            sch.wire((x, y), (x + USIM_LEAD, y))
            draw(arm['net'], 'h', (x + USIM_LEAD, y), 0, 0, ln)
            x2 = x + USIM_LEAD + ln
            sch.wire((x2, y), (x2 + USIM_LEAD, y))
            x = x2 + USIM_LEAD
        else:
            bx = x + USIM_INSET
            sch.wire((x, y), (bx, y))
            ln, wd = _usim_size(arm['net'], 'v')
            sch.wire((bx, y), (bx, y + USIM_DROP))
            draw(arm['net'], 'v', (bx, y + USIM_DROP), 0, 0, ln)
            sch.gnd(bx, y + USIM_DROP + ln)
            depth = max(depth, USIM_DROP + ln)
            end_x = bx + max(USIM_EXIT, wd)
            sch.wire((bx, y), (end_x, y))
            x = end_x
    xe = x + 60
    p2 = sch.add("Pac", xe, y + 80, Num=2, Z=f"{z2:g}")
    sch.gnd(p2.pin(2))
    sch.wire((x, y), (xe, y), p2.pin(1))

    # simulation and notes
    ty = y + depth + 80
    if sweep:
        start, stop = sweep['start'], sweep['stop']
        log = sweep.get('log', True)
        if not log:
            start = max(start, stop * 1e-6)
        sch.add(".SP", x0, ty, "log" if log else "lin", _usim_value(start, "Hz").replace(" ", ""),
                _usim_value(stop, "Hz").replace(" ", ""), str(sweep.get('points', 1001)))
    notes = [title, "Generated by RF Filter LC Designer"]
    if single is not None:
        notes.append(f"Singly terminated: {single.describe()}, {single.r:g} ohm at the "
                     f"{'source' if single.mode == 'src' else 'load'}.")
        notes.append(f"Ports: P1 = {z1:g} ohm, P2 = {z2:g} ohm stand for the open / short / ideal source;")
        notes.append(f"normalized transfer T (dB) = dB(S[2,1]) + {corr_db:.3f} dB")
    elif abs(z2 - z1) > 1e-9 * z1:
        notes.append(f"Unequal terminations: P1 = {z1:g} ohm, P2 = {z2:.6g} ohm")
    lossy = [lf['name'] for arm in arms for lf in _leaves(arm['net']) if lf.get('q')]
    if lossy:
        notes.append("Ideal L and C: the component Q set in the designer is not included "
                     f"({len(lossy)} part{'s' if len(lossy) != 1 else ''}).")
    sch.text(x0 + 260, ty - 10, "\n".join(notes), size=12)
    return sch, corr_db


def generate_usimmics_sch(arms, impedance, title="LC filter", sweep=None, q_ref_freq=None,
                          load_ohm=None):
    """uSimmics schematic text (see build_usimmics_schematic)"""
    sch, _ = build_usimmics_schematic(arms, impedance, title, sweep, q_ref_freq, load_ohm)
    return sch.to_string()



def calculate_group_delay(arms, Z0, frequencies, rel_step=1e-6, Z_load=None):
    """
    Group delay of S21 in seconds: tau = -d(phase)/d(omega).
    Evaluated with a small symmetric frequency step around each point using the
    phase of S21(f+df)/S21(f-df), so phase wrapping never causes spikes.
    Undefined (NaN) exactly at transmission zeros.
    """
    f = np.asarray(frequencies, dtype=float)
    df = f * rel_step
    s_plus = calculate_s_parameters(arms, Z0, f + df, Z_load)['S21']
    s_minus = calculate_s_parameters(arms, Z0, f - df, Z_load)['S21']
    with np.errstate(all='ignore'):
        ratio = s_plus / s_minus
        tau = -np.angle(ratio) / (2 * np.pi * 2 * df)
    tau[(np.abs(s_plus) < 1e-12) | (np.abs(s_minus) < 1e-12)] = np.nan
    return tau


def draw_smith_grid(ax):
    """
    Simple impedance Smith chart: unit circle, constant-resistance circles and
    constant-reactance arcs (normalized to Z0), with value labels.
    """
    ax.clear()
    ax.set_aspect('equal', adjustable='box')
    ax.set_xlim(-1.12, 1.12)
    ax.set_ylim(-1.12, 1.12)
    ax.axis('off')
    grid = dict(color='#9AA5B1', linewidth=0.6)
    th = np.linspace(0, 2 * np.pi, 361)
    ax.plot(np.cos(th), np.sin(th), color='#5A6570', linewidth=1.0)        # |Γ| = 1
    ax.plot([-1, 1], [0, 0], **grid)                                        # real axis (X = 0)
    x_sweep = np.concatenate([-np.logspace(3, -3, 300), [0.0], np.logspace(-3, 3, 300)])
    r_sweep = np.concatenate([[0.0], np.logspace(-3, 3, 400)])
    for r in (0.2, 0.5, 1.0, 2.0, 5.0):                                     # constant R circles
        z = r + 1j * x_sweep
        g = (z - 1) / (z + 1)
        ax.plot(g.real, g.imag, **grid)
        gx = (r - 1) / (r + 1)
        ax.text(gx, 0.015, f"{r:g}", fontsize=6.5, color='#5A6570', ha='right', va='bottom')
    for x in (0.2, 0.5, 1.0, 2.0, 5.0):                                     # constant X arcs
        for sx in (x, -x):
            z = r_sweep + 1j * sx
            g = (z - 1) / (z + 1)
            ax.plot(g.real, g.imag, **grid)
            ge = (1j * sx - 1) / (1j * sx + 1)                              # where the arc meets |Γ|=1
            ax.text(1.06 * ge.real, 1.06 * ge.imag, f"{'+' if sx > 0 else '−'}j{x:g}",
                    fontsize=6.5, color='#5A6570', ha='center', va='center')
    ax.plot([0], [0], marker='+', color='#5A6570', markersize=6)


LEGEND_SPOTS = ('upper right', 'lower right', 'upper left', 'lower left',
                'center right', 'center left', 'lower center', 'upper center')


def place_legend(ax, **kw):
    """
    Legend in the corner / edge position that covers the fewest curve points of this
    panel (and of a twin phase axis on top of it). Matplotlib's 'best' may pick the
    middle of the plot, e.g. over a band-pass passband when the stop band sits halfway
    up the panel (Gaussian, inverse Chebyshev).
    """
    fig = ax.figure
    axes = [a for a in fig.axes if a is ax or a.get_position().bounds == ax.get_position().bounds]
    pts = []
    for a in axes:
        to_axes = a.transData + ax.transAxes.inverted()
        for ln in a.get_lines():
            x, y = ln.get_xdata(), ln.get_ydata()
            if len(x) < 3:
                continue                    # reference / marker lines
            xy = np.column_stack([np.asarray(x, float), np.asarray(y, float)])
            xy = xy[np.all(np.isfinite(xy), axis=1)]
            if len(xy):
                pts.append(to_axes.transform(xy))
    pts = np.concatenate(pts) if pts else np.zeros((0, 2))
    if len(pts):
        pts = pts[(pts[:, 0] >= 0) & (pts[:, 0] <= 1) & (pts[:, 1] >= 0) & (pts[:, 1] <= 1)]
    try:
        renderer = fig.canvas.get_renderer()
    except Exception:
        return ax.legend(loc='best', **kw)
    n_items = len(ax.get_legend_handles_labels()[0])
    best = None
    # one row first (short and wide - fits a corner of a low panel), then a column
    for ncol in dict.fromkeys((n_items, 1)):
        for rank, spot in enumerate(LEGEND_SPOTS):
            leg = ax.legend(loc=spot, ncol=ncol, **kw)
            bb = leg.get_window_extent(renderer).transformed(ax.transAxes.inverted())
            if bb.width > 0.98 or bb.height > 0.9:
                continue                     # does not fit this panel
            inside = np.count_nonzero((pts[:, 0] >= bb.x0) & (pts[:, 0] <= bb.x1)
                                      & (pts[:, 1] >= bb.y0) & (pts[:, 1] <= bb.y1)) if len(pts) else 0
            # corners first; the middle of a top / bottom edge is often over the pass band
            score = inside + (0.02 * len(pts) if 'center' in spot else 0) + 1e-6 * rank
            if best is None or score < best[0]:
                best = (score, spot, ncol)
        if best is not None and best[0] < 1:
            break
    if best is None:
        return ax.legend(loc='best', **kw)
    return ax.legend(loc=best[1], ncol=best[2], **kw)


def db_axis_bottom(*curves, default=-60.0, null_db=-200.0):
    """Bottom of a dB axis: the lowest finite point of the curves, rounded down to 10 dB
    with a small margin, but never above default (-60 dB). Points below null_db are
    numerical nulls (a transmission zero landing exactly on a sweep point) and are ignored."""
    vals = [np.asarray(c, dtype=float).ravel() for c in curves if c is not None]
    vals = np.concatenate(vals) if vals else np.array([])
    vals = vals[np.isfinite(vals) & (vals > null_db)]
    if vals.size == 0:
        return default
    return min(default, 10.0 * math.floor((float(vals.min()) - 2.0) / 10.0))


def impedance_axis_limits(data_list, z0, log=False):
    """
    Vertical limits that contain every finite value in data_list, plus a margin,
    always including the reference impedance z0 (and 0 on a linear axis).
    Values are capped at 1e6 * z0 so a near-ideal open circuit (where a lossless
    filter's impedance tends to infinity) cannot squash the rest of the plot.
    """
    vals = np.concatenate([np.asarray(d, dtype=float).ravel() for d in data_list])
    vals = vals[np.isfinite(vals)]
    cap = 1e6 * z0
    if log:
        vals = vals[vals > 0]
        lo = min(vals.min(), z0) if vals.size else z0
        hi = max(vals.max(), z0) if vals.size else z0
        lo, hi = max(lo, z0 / 1e6), min(hi, cap)
        lo, hi = min(lo, z0 / 2), max(hi, z0 * 2)          # at least a factor of 4 span
        return lo / 1.3, hi * 1.3
    lo = min(vals.min(), 0.0) if vals.size else 0.0
    hi = max(vals.max(), z0) if vals.size else z0
    lo, hi = max(lo, -cap), min(hi, cap)
    pad = 0.06 * (hi - lo) or z0
    return lo - pad, hi + pad


def _delay_unit(seconds):
    """Pick a display unit for group delay"""
    for scale, name in ((1e-12, 'ps'), (1e-9, 'ns'), (1e-6, 'µs'), (1e-3, 'ms')):
        if seconds < scale * 1000:
            return scale, name
    return 1.0, 's'


# ---------------------------------------------------------------------------
# Touchstone export
# ---------------------------------------------------------------------------

TOUCHSTONE_UNITS = {'Hz': 1.0, 'kHz': 1e3, 'MHz': 1e6, 'GHz': 1e9}


def generate_touchstone(frequencies, s_params, z0, fmt='DB', freq_unit='MHz', comments=(), z_load=None):
    """
    Build a Touchstone v1 two-port (.s2p) file.

    Parameters:
    -----------
    frequencies : array   Frequencies in Hz
    s_params : dict       From calculate_s_parameters (needs complex 'S11', 'S21', 'S12', 'S22')
    z0 : float            Reference impedance (ohms) of port 1 (and port 2 unless z_load)
    z_load : float        Port-2 reference impedance; when it differs from z0 a
                          Touchstone 2.0 file with a [Reference] line is written
    fmt : str             'DB' (dB / angle), 'MA' (magnitude / angle) or 'RI' (real / imaginary)
    freq_unit : str       'Hz', 'kHz', 'MHz' or 'GHz'
    comments : list       Extra comment lines for the header

    Data line order (Touchstone 2-port): f  S11  S21  S12  S22, angles in degrees.
    """
    fmt = fmt.upper()
    if fmt not in ('DB', 'MA', 'RI'):
        raise ValueError("Touchstone format must be DB, MA or RI")
    scale = TOUCHSTONE_UNITS[freq_unit]
    unequal = z_load is not None and abs(z_load - z0) > 1e-9 * z0
    lines = (["[Version] 2.0"] if unequal else []) + [f"! {c}" for c in comments]
    lines += ["! Generated by RF Filter LC Designer",
              (f"! Port 1 reference {z0:g} ohm, port 2 reference {z_load:.6g} ohm"
               if unequal else f"! Reference impedance {z0:g} ohm") + f", {len(frequencies)} points",
              f"! Columns: freq  S11  S21  S12  S22  ({fmt})",
              f"# {freq_unit} S {fmt} R {z0:g}"]
    if unequal:
        lines += ["[Number of Ports] 2", "[Two-Port Data Order] 21_12",
                  f"[Reference] {z0:.10g} {z_load:.10g}",
                  f"[Number of Frequencies] {len(frequencies)}", "[Network Data]"]

    def pair(z):
        if fmt == 'RI':
            return f"{z.real: .9e} {z.imag: .9e}"
        ang = math.degrees(math.atan2(z.imag, z.real))
        mag = abs(z)
        if fmt == 'DB':
            return f"{20 * math.log10(max(mag, 1e-15)): .6f} {ang: .4f}"
        return f"{mag: .9e} {ang: .4f}"

    keys = ('S11', 'S21', 'S12', 'S22')
    for i, f in enumerate(frequencies):
        vals = "  ".join(pair(complex(s_params[k][i])) for k in keys)
        lines.append(f"{f / scale:.9g}  {vals}")
    if unequal:
        lines.append("[End]")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Limit lines (spec masks), as in diplexer.py
# ---------------------------------------------------------------------------
# A limit line is a dict:
#   name    : text shown on the plot and in the results
#   plot    : "response" (dB) or "gd" (group delay of S21, ns)
#   target  : the S-parameter it tests: S21 or S11 (group delay: S21)
#   type    : "max" (the trace must stay at or below the line) or "min" (at or above)
#   points  : [(f_mhz, level), ...], at least 2; joined by straight segments in
#             frequency and level, and it applies only between its first and last
#             frequency. Two points at the same frequency make a vertical step.
#   color   : any matplotlib color (default red)
#   show    : False hides it and leaves it out of the pass/fail result

LIMIT_PLOTS = (("response", "Response (dB)"), ("gd", "Group delay (ns)"))
LIMIT_TARGETS = ("S21", "S11")
LIMIT_TYPES = ("max", "min")
LIMIT_COLORS = (("Red", "#d00000"), ("Orange", "#ff8c00"), ("Magenta", "#c000c0"),
                ("Blue", "#0050d0"), ("Green", "#008a00"), ("Black", "#000000"),
                ("Gray", "#808080"))
LIMIT_FILE_VERSION = 1
SETTINGS_FILE = os.path.join(os.path.expanduser("~"), ".rf_filter_lc_designer.json")
MAX_RECENT_LIMIT_FILES = 6


def normalize_limit_line(line):
    """A complete, validated copy of a limit-line dict (raises ValueError if unusable)"""
    out = {"name": str(line.get("name") or "Limit"),
           "plot": str(line.get("plot", "response")).lower(),
           "target": str(line.get("target", "S21")).upper(),
           "type": str(line.get("type", "max")).lower(),
           "color": line.get("color", line.get("colour", "#d00000")),
           "show": bool(line.get("show", True))}
    if out["plot"] in ("group delay", "group_delay", "delay"):
        out["plot"] = "gd"
    if out["plot"] not in dict(LIMIT_PLOTS):
        raise ValueError(f"limit line '{out['name']}': plot must be 'response' or 'gd'")
    if out["target"] == "S12":
        out["target"] = "S21"
    if out["target"] not in LIMIT_TARGETS:
        raise ValueError(f"limit line '{out['name']}': target must be one of {LIMIT_TARGETS}")
    if out["plot"] == "gd" and out["target"] != "S21":
        raise ValueError(f"limit line '{out['name']}': group delay lines test S21")
    if out["type"] not in LIMIT_TYPES:
        raise ValueError(f"limit line '{out['name']}': type must be 'max' or 'min'")
    pts = []
    for p in line.get("points", ()):
        f, y = float(p[0]), float(p[1])
        if not (math.isfinite(f) and math.isfinite(y)) or f < 0:
            raise ValueError(f"limit line '{out['name']}': bad point ({p[0]}, {p[1]})")
        pts.append((f, y))
    pts.sort(key=lambda p: p[0])            # stable: equal frequencies keep their order
    if len(pts) < 2 or pts[-1][0] <= pts[0][0]:
        raise ValueError(f"limit line '{out['name']}' needs at least 2 points at different "
                         "frequencies")
    out["points"] = pts
    return out


def limit_values(points, freqs_mhz, limit_type="max"):
    """
    The limit at each frequency: linear interpolation between the points, NaN
    outside the line's span. At a vertical step (two points at one frequency)
    the stricter of the two levels applies at that frequency.
    """
    f = np.asarray(freqs_mhz, dtype=float)
    out = np.full(f.shape, np.nan)
    for (f0, y0), (f1, y1) in zip(points[:-1], points[1:]):
        if f1 == f0:
            at = f == f0
            lev = min(y0, y1) if limit_type == "max" else max(y0, y1)
            out[at] = lev if not np.any(np.isfinite(out[at])) else (
                np.fmin(out[at], lev) if limit_type == "max" else np.fmax(out[at], lev))
            continue
        m = (f >= f0) & (f <= f1)
        v = y0 + (y1 - y0) * (f[m] - f0) / (f1 - f0)
        old = out[m]
        out[m] = np.where(np.isfinite(old), np.fmin(old, v) if limit_type == "max"
                          else np.fmax(old, v), v)
    return out


def limit_trace(plot, target, s_params, gd_ns):
    """The trace a limit line tests: |S| in dB, or the group delay of S21 in ns"""
    if plot == "gd":
        return gd_ns
    return 20 * np.log10(np.maximum(np.abs(s_params[target]), 1e-15))


def check_limit_line(line, freqs_mhz, trace):
    """
    Tests one trace against a limit line at every sweep frequency inside the
    line's span. Returns a dict: passed (True / False, or None if no sweep point
    lies in the span), margin (worst margin: positive = inside the limit, in dB
    or ns), f_worst, n_points, n_fail and fail (bool array over the sweep).
    """
    f = np.asarray(freqs_mhz, dtype=float)
    lim = limit_values(line["points"], f, line["type"])
    y = np.asarray(trace, dtype=float) if trace is not None else np.full(f.shape, np.nan)
    ok = np.isfinite(lim) & np.isfinite(y)
    margin = np.where(ok, (lim - y) if line["type"] == "max" else (y - lim), np.nan)
    fail = ok & (margin < 0)
    if not np.any(ok):
        return {"passed": None, "margin": None, "f_worst": None, "n_points": 0, "n_fail": 0,
                "fail": fail}
    k = int(np.nanargmin(margin))
    return {"passed": not bool(np.any(fail)), "margin": float(margin[k]), "f_worst": float(f[k]),
            "n_points": int(ok.sum()), "n_fail": int(fail.sum()), "fail": fail}


def check_limits(lines, freqs_mhz, s_params, gd_ns=None, plot=None):
    """[(line, result)] for every shown line (of one plot, if plot is given)"""
    out = []
    for line in lines:
        if not line.get("show", True) or (plot and line["plot"] != plot):
            continue
        if line["plot"] == "gd" and gd_ns is None:
            continue
        out.append((line, check_limit_line(line, freqs_mhz,
                                           limit_trace(line["plot"], line["target"], s_params, gd_ns))))
    return out


def limit_result_text(line, res, unit=None):
    unit = unit or ("ns" if line["plot"] == "gd" else "dB")
    head = f"{line['name']} ({'GD ' if line['plot'] == 'gd' else ''}{line['target']} {line['type']})"
    if res["passed"] is None:
        return f"{head}: outside the sweep"
    word = "PASS" if res["passed"] else "FAIL"
    return (f"{head}: {word}, margin {res['margin']:+.2f} {unit} at {res['f_worst']:.4g} MHz"
            + (f" ({res['n_fail']} of {res['n_points']} points over)" if res["n_fail"] else ""))


def draw_limit_lines(ax, lines, freqs_mhz, s_params, gd_ns, plot, target=None, to_axes=None):
    """
    Draws the shown limit lines of one plot ("response" or "gd"; for "response" only
    those testing target) with ticks on the forbidden side, an amber glow under every
    stretch of the trace that violates a line, and the worst violation of each failing
    line with its margin. to_axes converts dB / ns to the panel's units (linear |S|,
    or the delay unit of the panel). The line is drawn through the sweep points as well
    as its own corners, so on a log frequency axis it shows the limit actually tested.
    Returns the check results [(line, result)].
    """
    conv = to_axes or (lambda v: v)
    sel = [l for l in lines if l["plot"] == plot and (target is None or l["target"] == target)]
    results = check_limits(sel, freqs_mhz, s_params, gd_ns, plot)
    f = np.asarray(freqs_mhz, dtype=float)
    for line, res in results:
        draw_limit_shape(ax, line, f, conv)
        if np.any(res["fail"]):
            y = limit_trace(plot, line["target"], s_params, gd_ns)
            yy = np.where(res["fail"], y, np.nan)
            ax.plot(f, conv(yy), color="#ffa000", linewidth=7, alpha=0.55, zorder=1.5,
                    solid_capstyle="round")
    for line, res in results:
        if res["passed"] is False:              # label the worst violation in place
            y = limit_trace(plot, line["target"], s_params, gd_ns)
            k = int(np.argmin(np.abs(f - res["f_worst"])))
            unit = "ns" if plot == "gd" else "dB"
            x_ax = ax.transAxes.inverted().transform(ax.transData.transform((f[k], 0)))[0]
            right = x_ax > 0.7                   # keep the label inside the plot
            yk = float(conv(np.asarray(y[k])))
            note = ax.annotate(f"{line['name']}: {res['margin']:+.2f} {unit}", (f[k], yk),
                               xytext=(-6 if right else 6, 8 if line["type"] == "max" else -8),
                               textcoords="offset points", ha="right" if right else "left",
                               va="bottom" if line["type"] == "max" else "top", fontsize=7.5,
                               color="#b00000", zorder=9, annotation_clip=True,
                               bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#ffa000",
                                         lw=0.8, alpha=0.9))
            note.set_in_layout(False)
            ax.plot(f[k], yk, "x", color="#b00000", ms=7, mew=2, zorder=9)
    return results


def limit_polyline(line, freqs_mhz):
    """Points to draw a limit line through: its corners plus the sweep points inside each
    sloped segment (so on a log frequency axis it shows the limit actually tested)"""
    f = np.asarray(freqs_mhz, dtype=float)
    px, py = [], []
    for (f0, y0), (f1, y1) in zip(line["points"][:-1], line["points"][1:]):
        if f1 == f0:
            px += [f0, f1]
            py += [y0, y1]
            continue
        seg_f = np.concatenate([[f0], f[(f > f0) & (f < f1)], [f1]])
        px += list(seg_f)
        py += list(y0 + (y1 - y0) * (seg_f - f0) / (f1 - f0))
    return np.asarray(px), np.asarray(py)


def draw_limit_shape(ax, line, freqs_mhz, conv=None, zorder=4):
    """One limit line with ticks on the forbidden side (above a max line, below a min line)"""
    from matplotlib import patheffects
    conv = conv or (lambda v: v)
    px, py = limit_polyline(line, freqs_mhz)
    ticks = patheffects.withTickedStroke(spacing=9, length=0.55,
                                         angle=135 if line["type"] == "max" else -135)
    ax.plot(px, conv(py), color=line["color"], linewidth=1.8, zorder=zorder,
            solid_capstyle="butt", path_effects=[ticks, patheffects.Normal()])


def draw_limit_badge(ax, results, text_prefix=""):
    """PASS / FAIL badge (lines passed / tested) above the top right corner of ax"""
    tested = [r for _, r in results if r["passed"] is not None]
    if not tested:
        return
    failed = any(r["passed"] is False for r in tested)
    word, color = ("FAIL", "#d00000") if failed else ("PASS", "#008a00")
    t = ax.text(1.0, 1.012, f"{text_prefix}{word}  {sum(1 for r in tested if r['passed'])}/{len(tested)}",
                transform=ax.transAxes, ha="right", va="bottom", fontsize=9,
                fontweight="bold", color=color, zorder=8,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=color, lw=1.0))
    t.set_in_layout(False)


def save_limit_lines(filename, lines, description=""):
    """Writes limit lines to a JSON file (a "limit set") that load_limit_lines() reads back"""
    data = {"rf_filter_limit_lines": LIMIT_FILE_VERSION,
            "saved": time.strftime("%Y-%m-%d %H:%M"),
            "description": str(description or ""),
            "lines": [dict(normalize_limit_line(l), points=[list(p) for p in l["points"]])
                      for l in lines]}
    tmp = filename + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
    os.replace(tmp, filename)                  # never leaves a half-written file


def load_limit_lines(filename, strict=True, with_info=False):
    """
    Reads a limit set written by save_limit_lines() (or by diplexer.py: lines with
    targets this program cannot test are skipped). A plain JSON list of line dicts is
    accepted too. strict=False skips unusable lines instead of failing. Returns the
    lines, or with with_info=True (lines, info) with description, saved and skipped.
    """
    with open(filename, encoding="utf-8") as fh:
        data = json.load(fh)
    if isinstance(data, dict):
        raw = data.get("lines")
        if raw is None:
            raise ValueError("not a limit-line file (no 'lines' entry)")
        info = {"description": data.get("description", ""), "saved": data.get("saved", "")}
    elif isinstance(data, list):
        raw, info = data, {"description": "", "saved": ""}
    else:
        raise ValueError("not a limit-line file")
    lines, skipped = [], []
    for k, l in enumerate(raw, 1):
        try:
            if not isinstance(l, dict):
                raise ValueError(f"entry {k} is not a limit line")
            lines.append(normalize_limit_line(l))
        except (ValueError, TypeError) as exc:
            if strict:
                raise
            skipped.append(str(exc))
    info["skipped"] = skipped
    return (lines, info) if with_info else lines


def export_limit_points_csv(filename, line):
    """Writes one line's points as CSV: frequency (MHz), level (dB or ns)"""
    import csv
    unit = "ns" if line.get("plot") == "gd" else "dB"
    with open(filename, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["Frequency (MHz)", f"Level ({unit})"])
        for f, y in line["points"]:
            w.writerow([f"{f:g}", f"{y:g}"])


def import_limit_points_csv(filename):
    """
    Reads points from a CSV or text file: two numbers per row (frequency in MHz,
    level), separated by commas, tabs, semicolons or spaces. Header and comment
    rows (anything not starting with two numbers) are skipped.
    """
    pts = []
    with open(filename, encoding="utf-8-sig") as fh:
        for row in fh:
            parts = [p for p in re.split(r"[,\t; ]+", row.strip()) if p]
            if len(parts) < 2:
                continue
            try:
                f, y = float(parts[0]), float(parts[1])
            except ValueError:
                continue
            if math.isfinite(f) and math.isfinite(y) and f >= 0:
                pts.append((f, y))
    if len(pts) < 2:
        raise ValueError("the file needs at least two rows of: frequency (MHz), level")
    return pts


def load_settings():
    try:
        with open(SETTINGS_FILE, encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_settings(settings):
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as fh:
            json.dump(settings, fh, indent=2)
    except OSError:
        pass                                   # settings are a convenience only



# ---------------------------------------------------------------------------
# Monte Carlo tolerance analysis, statistics and component sensitivity
# (the method of diplexer.py, for a two-port filter)
# ---------------------------------------------------------------------------
# Every part gets its own random multiplier (1 + delta) per trial, with delta
# uniform in [-tol, +tol] or Gaussian with sigma = tol/3 clipped at +/-tol. The
# nominal values are the analyzed ones (tuned, exact or E-series, with Q).

MC_MAX_ITERATIONS = 5000
MC_MAX_DRAWN = 1000          # trial curves drawn in 'All curves' mode (extremes use every trial)
MC_MAX_STORED = 4_000_000    # iterations x sweep points kept for plotting
MC_DISTRIBUTIONS = (("uniform", "Uniform (±tol)"), ("gaussian", "Gaussian (tol = 3σ)"))
MC_TRACE_COLORS = {"S21": "#1f4fbf", "S11": "#c0392b", "GD": "#008b8b"}
MC_NOM_COLOR = "#111111"
MC_SENS_MIN_EXTRA = 10       # trials needed beyond the number of parts
_DB3 = -10 * math.log10(2.0)


def _db(x):
    return 20 * np.log10(np.maximum(np.abs(x), 1e-300))


def mc_draw_factors(tol_frac, dist, rng):
    """
    Random multipliers (1 + delta) for one Monte Carlo trial.
    tol_frac : array of tolerances as fractions (0.05 = 5 %)
    dist     : 'uniform'  - delta uniformly distributed in [-tol, +tol]
               'gaussian' - normal with sigma = tol/3, clipped at +/-tol
    """
    tol = np.asarray(tol_frac, dtype=float)
    if dist == 'gaussian':
        d = np.clip(rng.normal(0.0, 1.0, tol.size) * tol / 3.0, -tol, tol)
    else:
        d = rng.uniform(-1.0, 1.0, tol.size) * tol
    return 1.0 + d


def mc_tree_leaves(arms):
    """All part leaves of a network, in ladder order"""
    return [lf for arm in arms for lf in _leaves(arm['net'])]


def mc_part_list(arms):
    """[(name, kind, description, value)] for every part, in ladder order"""
    return [(lf['name'], lf['kind'], f"{arm['pos']} {lf['kind']}", lf['value'])
            for arm in arms for lf in _leaves(arm['net'])]


def mc_edge_specs(response):
    """The -3 dB edges of a response: [(key, label, direction, pick)]
    (direction +1 = S21 rising through -3 dB, -1 = falling; pick 0 = first, -1 = last)"""
    if response == "Low-Pass":
        return [("edge_hi", "−3 dB freq", -1, 0)]
    if response == "High-Pass":
        return [("edge_lo", "−3 dB freq", +1, -1)]
    if response == "Band-Pass":
        return [("edge_lo", "Lower −3 dB", +1, 0), ("edge_hi", "Upper −3 dB", -1, -1)]
    return [("edge_lo", "Lower −3 dB", -1, 0), ("edge_hi", "Upper −3 dB", +1, -1)]


def mc_passband_mask(f_mhz, response, fc=None, f1=None, f2=None):
    """The design pass band(s) on the sweep: low-pass f <= fc, high-pass f >= fc,
    band-pass f1..f2, band-stop below f1 and above f2"""
    f = np.asarray(f_mhz)
    if response == "Low-Pass":
        return f <= fc
    if response == "High-Pass":
        return f >= fc
    if response == "Band-Pass":
        return (f >= f1) & (f <= f2)
    return (f <= f1) | (f >= f2)


def _mc_crossing(f, y, level, direction, pick, refine=None):
    """
    Frequency where y crosses level in the given direction (+1 rising, -1
    falling); pick 0 = first, -1 = last. None if there is none. With refine (a
    function giving y on any frequency array), the bracketing sweep interval is
    re-evaluated on a 33-point grid before interpolating, which makes the
    result independent of the sweep spacing.
    """
    above = y >= level
    idx = np.nonzero(above[1:] != above[:-1])[0]
    hits = [i for i in idx if (y[i + 1] > y[i]) == (direction > 0)]
    if not hits:
        return None
    i = hits[pick]
    if refine is not None:
        ff = np.linspace(f[i], f[i + 1], 33)
        yy = refine(ff)
        sub = _mc_crossing(ff, yy, level, direction, pick)
        if sub is not None:
            return sub
    y0, y1 = y[i], y[i + 1]
    t = 0.0 if y1 == y0 else (level - y0) / (y1 - y0)
    return float(f[i] + t * (f[i + 1] - f[i]))


class FilterMonteCarloRun:
    """
    One Monte Carlo run: nominal analysis plus trials added in batches (so the GUI
    can draw while it runs). Plotted traces are stored as |S| and delay (float32).
    """

    def __init__(self, arms, z0, z_load, freqs_mhz, tolerances_pct, dist="uniform", seed=None,
                 response="Low-Pass", fref=None, ref_label="fc", s11_band=None, s11_band_text="",
                 marker_freqs_mhz=(), marker_labels=(), limits=(), want_gd=False,
                 lines=()):
        self.arms = copy.deepcopy(arms)
        self.leaves = mc_tree_leaves(self.arms)
        self.nom_values = np.array([lf['value'] for lf in self.leaves])
        self.parts = [(n, k, d) for n, k, d, _ in mc_part_list(self.arms)]
        self.z0, self.zl = z0, z_load
        self.f = np.asarray(freqs_mhz, dtype=float)
        tol = np.asarray(tolerances_pct, dtype=float)
        if tol.size != len(self.parts):
            raise ValueError("one tolerance per part is needed")
        if np.any(tol < 0) or np.any(tol >= 100):
            raise ValueError("tolerances must be from 0 to 99 %")
        self.tol = tol / 100.0
        self.dist, self.seed = dist, seed
        self.rng = np.random.default_rng(seed)
        self.response = response
        self.edges = mc_edge_specs(response)
        self.fref, self.ref_label = fref, ref_label
        self.ref_f = np.array(([fref] if fref else []) + list(marker_freqs_mhz), dtype=float)
        self.marker_labels = list(marker_labels)
        self.s11_band = (np.ones(self.f.shape, bool) if s11_band is None
                         else np.asarray(s11_band, dtype=bool))
        self.s11_band_text = s11_band_text
        self.marker_lines = list(lines)        # [(kind, f_mhz)] for the plots
        self.limits = [normalize_limit_line(l) for l in limits if l.get("show", True)]
        self.want_gd = bool(want_gd) or any(l["plot"] == "gd" for l in self.limits)
        s, gd = self._analyze()
        self.nominal = {"S21": np.abs(s["S21"]), "S11": np.abs(s["S11"]),
                        "GD": gd if self.want_gd else None}
        self.nominal_summary = self._summary(s)
        self.nominal_limits = self._limit_margins(s, gd)
        self.runs = {"S21": [], "S11": [], "GD": []}
        self.s11_complex = []            # complex S11 in the S11 band, for its sensitivity
        self.summaries, self.factors, self.limit_margins = [], [], []

    # ---- one circuit
    def _set(self, factors):
        for lf, v in zip(self.leaves, self.nom_values * factors):
            lf['value'] = v

    def _sweep(self, f_mhz):
        return calculate_s_parameters(self.arms, self.z0, np.asarray(f_mhz) * 1e6, self.zl)

    def _analyze(self):
        s = self._sweep(self.f)
        gd = None
        if self.want_gd:
            gd = calculate_group_delay(self.arms, self.z0, self.f * 1e6, Z_load=self.zl) * 1e9
        return s, gd

    def _summary(self, s):
        s21 = _db(s["S21"])
        refine = lambda ff: _db(self._sweep(ff)["S21"])
        out = {}
        no_pass = self.response == "Band-Pass" and np.nanmax(s21) < _DB3
        for key, _label, direction, pick in self.edges:
            out[key] = None if no_pass else _mc_crossing(self.f, s21, _DB3, direction, pick, refine)
        band = self.s11_band
        out["worst_s11"] = float(np.max(_db(s["S11"][band]))) if band.any() else None
        if self.ref_f.size:
            r = self._sweep(self.ref_f)
            out["ref"] = np.stack([_db(r["S21"]), _db(r["S11"])], axis=1)
        else:
            out["ref"] = np.zeros((0, 2))
        return out

    def _limit_margins(self, s, gd):
        """Worst margin of every limit line for one circuit (NaN where a line is not tested)"""
        out = np.full(len(self.limits), np.nan)
        for k, line in enumerate(self.limits):
            res = check_limit_line(line, self.f, limit_trace(line["plot"], line["target"], s, gd))
            if res["passed"] is not None:
                out[k] = res["margin"]
        return out

    @property
    def n(self):
        return len(self.summaries)

    def run(self, count, keep_traces=True):
        """Runs count more trials"""
        for _ in range(count):
            fac = mc_draw_factors(self.tol, self.dist, self.rng)
            self._set(fac)
            s, gd = self._analyze()
            self.summaries.append(self._summary(s))
            self.factors.append(fac)
            self.s11_complex.append(s["S11"][self.s11_band].astype(np.complex64))
            if self.limits:
                self.limit_margins.append(self._limit_margins(s, gd))
            if keep_traces:
                self.runs["S21"].append(np.abs(s["S21"]).astype(np.float32))
                self.runs["S11"].append(np.abs(s["S11"]).astype(np.float32))
                if gd is not None:
                    self.runs["GD"].append(gd.astype(np.float32))
        self._set(np.ones(len(self.leaves)))


    # ---- markers: spread of the response at a frequency, or of a level crossing
    def values_at(self, f_mhz):
        """Exact S21 and S11 (dB) and group delay (ns, when traced) at one frequency, for the
        nominal circuit and every trial: {'S21': (nominal, array), ...}"""
        f = np.array([float(f_mhz)])
        keys = ("S21", "S11") + (("GD",) if self.want_gd else ())

        def one():
            s = self._sweep(f)
            out = {"S21": float(_db(s["S21"])[0]), "S11": float(_db(s["S11"])[0])}
            if self.want_gd:
                out["GD"] = float(calculate_group_delay(self.arms, self.z0, f * 1e6, Z_load=self.zl)[0] * 1e9)
            return out
        self._set(np.ones(len(self.leaves)))
        nom = one()
        vals = {k: [] for k in keys}
        for fac in self.factors:
            self._set(fac)
            r = one()
            for k in keys:
                vals[k].append(r[k])
        self._set(np.ones(len(self.leaves)))
        return {k: (nom[k], np.array(vals[k], dtype=float)) for k in keys}

    def crossing_at(self, key, level_db, n=1):
        """Frequency (MHz) where |key| (S21 or S11) crosses level_db, for the nominal circuit
        (its n-th crossing) and every trial (NaN where a trial does not reach it). A trial uses
        its crossing in the same direction (falling / rising) nearest to the nominal one, so a
        ripple dipping through the level elsewhere does not count. Found on the stored sweep,
        then refined on the exact response (regula falsi)."""
        def refine(fa, fb, ga, gb):
            for _ in range(6):
                fc = fa - ga * (fb - fa) / (gb - ga) if gb != ga else 0.5 * (fa + fb)
                gc = float(_db(self._sweep(np.array([fc]))[key])[0]) - level_db
                if gc == 0:
                    return fc
                if (gc < 0) == (ga < 0):
                    fa, ga = fc, gc
                else:
                    fb, gb = fc, gc
            return fa - ga * (fb - fa) / (gb - ga) if gb != ga else 0.5 * (fa + fb)

        def crossings(trace_db):
            g = trace_db - level_db
            idx = np.nonzero(np.signbit(g[:-1]) != np.signbit(g[1:]))[0]
            return g, idx

        f = self.f
        out = []
        self._set(np.ones(len(self.leaves)))
        g, idx = crossings(_db(self.nominal[key]))
        if len(idx) < n:
            nom, i0, falling = float("nan"), None, None
        else:
            i0 = idx[n - 1]
            falling = g[i0] > g[i0 + 1]
            nom = refine(f[i0], f[i0 + 1], g[i0], g[i0 + 1])
        for fac, tr in zip(self.factors, self.runs[key]):
            g, idx = crossings(_db(tr.astype(float)))
            if i0 is not None:
                idx = [i for i in idx if (g[i] > g[i + 1]) == falling]
            hit = None
            if len(idx):
                i = min(idx, key=lambda i: abs(i - i0)) if i0 is not None else idx[min(n, len(idx)) - 1]
                hit = (i, g[i], g[i + 1])
            if hit is None:
                out.append(float("nan"))
                continue
            self._set(fac)
            out.append(refine(f[hit[0]], f[hit[0] + 1], hit[1], hit[2]))
        self._set(np.ones(len(self.leaves)))
        return nom, np.array(out, dtype=float)

    # ---- results
    def limit_yield(self, s11_spec_db=None):
        """(per-line pass fractions, fraction of trials passing every tested line,
        same with worst S11 <= s11_spec_db as well), or None without limit lines"""
        if not self.limits or not self.limit_margins:
            return None
        m = np.array(self.limit_margins)
        tested = np.isfinite(m)
        ok = ~tested | (m >= 0)
        per_line = [float(np.mean(ok[:, k])) if tested[:, k].any() else None
                    for k in range(m.shape[1])]
        all_ok = ok.all(axis=1)
        both = None
        if s11_spec_db is not None:
            s11_ok = np.array([t["worst_s11"] is not None and t["worst_s11"] <= s11_spec_db
                               for t in self.summaries])
            both = float(np.mean(all_ok & s11_ok))
        return per_line, float(np.mean(all_ok)), both

    def statistics(self, s11_spec_db=None):
        """Text table of the spread of the key results over all trials"""
        if not self.summaries:
            return ""
        nom = self.nominal_summary
        dist = dict(MC_DISTRIBUTIONS)[self.dist]
        tol_txt = (f"±{100 * self.tol[0]:g} % on every part" if np.all(self.tol == self.tol[0])
                   else f"±{100 * self.tol.min():g} to ±{100 * self.tol.max():g} % per part")
        lines = [f"{self.n} trials, {dist}, {tol_txt}"
                 + (f", seed {self.seed}" if self.seed is not None else ""), "",
                 f"{'':24}{'nominal':>10}{'mean':>10}{'σ':>9}{'min':>10}{'max':>10}"]

        def row(name, key, unit, pct=False, idx=None):
            if idx is None:
                vals = np.array([t[key] for t in self.summaries if t[key] is not None], dtype=float)
                n0 = nom[key]
            else:
                vals = np.array([t["ref"][idx] for t in self.summaries], dtype=float)
                n0 = nom["ref"][idx]
            missing = self.n - vals.size
            if vals.size == 0 or n0 is None:
                lines.append(f"{name:24}{'not found in the sweep':>49}")
                return
            fmt = (lambda v: f"{v:10.4g}") if unit == "MHz" else (
                lambda v: f"{'< -100':>10}" if v < -100 else f"{v:10.2f}")
            sd = vals.std(ddof=1) if vals.size > 1 else 0.0
            txt = (f"{name:24}{fmt(n0)}{fmt(vals.mean())}{sd:9.4g}{fmt(vals.min())}"
                   f"{fmt(vals.max())}")
            if pct and n0:
                txt += f"  ({(vals.min() / n0 - 1) * 100:+.2f} / {(vals.max() / n0 - 1) * 100:+.2f} %)"
            lines.append(txt)
            if missing:
                lines.append(f"{'':24}({missing} trial{'s' if missing != 1 else ''} without it, excluded)")

        for key, label, _d, _p in self.edges:
            row(f"{label} (MHz)", key, "MHz", pct=True)
        k = 0
        if self.fref:
            row(f"S21 at {self.ref_label} (dB)", None, "dB", idx=(0, 0))
            row(f"S11 at {self.ref_label} (dB)", None, "dB", idx=(0, 1))
            k = 1
        row("Worst S11 in band (dB)", "worst_s11", "dB")
        if self.s11_band_text:
            lines.append(f"{'':24}(S11 band: {self.s11_band_text})")
        if s11_spec_db is not None:
            ok = sum(1 for t in self.summaries if t["worst_s11"] is not None
                     and t["worst_s11"] <= s11_spec_db)
            nom_ok = ("meets" if nom["worst_s11"] is not None and nom["worst_s11"] <= s11_spec_db
                      else "fails")
            lines += ["", f"Yield: {100 * ok / self.n:.1f} % of trials ({ok} of {self.n}) have "
                          f"worst S11 ≤ {s11_spec_db:g} dB in the band (nominal {nom_ok} it)"]
        ly = self.limit_yield(s11_spec_db)
        if ly is not None:
            per_line, all_ok, both = ly
            m = np.array(self.limit_margins)
            lines += ["", "Limit lines: worst margin per trial (+ = inside the limit)",
                      f"{'':24}{'nominal':>10}{'mean':>10}{'σ':>9}{'min':>10}{'max':>10}"
                      f"{'yield':>9}"]
            for kk, line in enumerate(self.limits):
                unit = "ns" if line["plot"] == "gd" else "dB"
                name = f"{line['name'][:17]} ({unit})"
                col = m[:, kk][np.isfinite(m[:, kk])]
                if col.size == 0 or per_line[kk] is None:
                    lines.append(f"{name:24}{'outside the sweep, not tested':>49}")
                    continue
                sd = col.std(ddof=1) if col.size > 1 else 0.0
                n0 = self.nominal_limits[kk]
                lines.append(f"{name:24}{n0:+10.2f}{col.mean():+10.2f}{sd:9.3f}{col.min():+10.2f}"
                             f"{col.max():+10.2f}{100 * per_line[kk]:8.1f}%")
            nom_ok = bool(np.all(~np.isfinite(self.nominal_limits) | (self.nominal_limits >= 0)))
            n_ok = int(round(all_ok * self.n))
            lines.append(f"Mask yield: {100 * all_ok:.1f} % of trials ({n_ok} of {self.n}) pass "
                         f"every limit line (nominal {'passes' if nom_ok else 'fails'})")
            if both is not None:
                lines.append(f"Mask and worst S11 ≤ {s11_spec_db:g} dB together: {100 * both:.1f} %")
        if self.marker_labels:
            lines += ["", "At the markers (nominal frequencies):"]
            for mm, label in enumerate(self.marker_labels):
                head = f"{label} {self.ref_f[k + mm]:.5g} MHz "
                for c, nm in enumerate(("S21", "S11")):
                    row(f"{head if c == 0 else ' ' * len(head)}{nm} (dB)", None, "dB", idx=(k + mm, c))
        return "\n".join(lines)


def _lsq_metric(X, y, keep):
    """Least-squares fit of y to the part deviations X (rows kept): slope b, variance terms,
    residual, R² and the σ of y"""
    Xk, yk = X[keep], y[keep]
    Xc = Xk - Xk.mean(axis=0)
    yc = yk - yk.mean()
    b, *_ = np.linalg.lstsq(Xc, yc, rcond=None)
    var_y = float(yc @ yc) / (yk.size - 1)
    var_x = (Xc * Xc).sum(axis=0) / (yk.size - 1)
    res = yc - Xc @ b
    r2 = 1.0 - float(res @ res) / float(yc @ yc) if var_y > 0 else 0.0
    # each part's variance term over the modeled total (all terms + the residual): the
    # deviations are independent, so chance correlations in a finite sample are dropped
    terms = b * b * var_x
    total = terms.sum() + float(res @ res) / (yk.size - 1)
    share = terms / total if total > 0 else np.zeros_like(b)
    return b, var_x, share, r2, math.sqrt(var_y), int(yk.size)


def mc_sensitivity(run):
    """
    Component sensitivities from the trials of a Monte Carlo run.

    Each result y (the -3 dB edge frequencies and S21 at fc / f0) is fitted by least
    squares to all the part deviations at once,
        y ≈ y0 + Σ b_i δ_i,      δ_i = x_i / x_i,nominal - 1,
    and each part's share of the spread is b_i² var(δ_i) / (Σ_j b_j² var(δ_j) +
    residual variance). The deviations are drawn independently, so these terms make
    up the variance; the shares add up to about the fit's R². For a frequency the
    slope is normalized, S_i = (∂f/f)/(∂x/x) in %/%; for a level it is dB per +1 %.

    S11 is treated as the complex reflection over the S11 band, not as its worst
    value (a maximum that jumps between ripple peaks and, for a matched design,
    worsens with a deviation of either sign): ΔS11(f) ≈ Σ g_i(f) δ_i is fitted at
    every frequency, and each part's share is Σ_f |g_i|² var(δ_i) / Σ_f E|ΔS11|².
    Its "slope" is the rms |g_i| for +1 % on that part, in dB.

    The worst margin of each limit line is fitted like the other results.
    Returns None if there are too few trials.
    """
    if run is None or run.n < len(run.parts) + MC_SENS_MIN_EXTRA:
        return None
    X = np.array(run.factors, dtype=float) - 1.0                 # (n, parts)
    out = {"parts": list(run.parts), "n": run.n, "metrics": {}}
    nom = run.nominal_summary
    for key, label, _d, _p in run.edges:
        raw = [t[key] for t in run.summaries]
        keep = np.array([v is not None for v in raw])
        y = np.array([v if v is not None else np.nan for v in raw], dtype=float)
        y0 = nom[key]
        if y0 is None or keep.sum() < len(run.parts) + MC_SENS_MIN_EXTRA:
            continue
        b, var_x, share, r2, sig, n = _lsq_metric(X, y, keep)
        slope = b / y0
        out["metrics"][key] = dict(effect=np.abs(b) * np.sqrt(var_x), effect_unit="MHz",
                                   label=label, unit="%/%", slope=slope, share=share, r2=r2,
                                   sigma=sig, n=n, sum_slope=float(slope.sum()), trace="S21")
    if run.fref:
        y = np.array([t["ref"][0, 0] for t in run.summaries], dtype=float)
        keep = np.isfinite(y)
        if keep.sum() >= len(run.parts) + MC_SENS_MIN_EXTRA:
            b, var_x, share, r2, sig, n = _lsq_metric(X, y, keep)
            out["metrics"]["s21_ref"] = dict(effect=np.abs(b) * np.sqrt(var_x), effect_unit="dB",
                                             label=f"S21 at {run.ref_label}", unit="dB/%",
                                             slope=b * 0.01, share=share, r2=r2, sigma=sig, n=n,
                                             sum_slope=None, trace="S21")
    if len(run.s11_complex) == run.n and run.s11_band.any():
        Y = np.array(run.s11_complex, dtype=complex)            # (n, freqs in band)
        Xc = X - X.mean(axis=0)
        Yc = Y - Y.mean(axis=0)
        G, *_ = np.linalg.lstsq(Xc, Yc, rcond=None)              # (parts, freqs)
        var_x = (Xc * Xc).sum(axis=0) / (run.n - 1)
        tot = float(np.sum(np.abs(Yc) ** 2)) / (run.n - 1)
        res = Yc - Xc @ G
        contrib = (np.abs(G) ** 2).sum(axis=1) * var_x
        g_rms = np.sqrt((np.abs(G) ** 2).mean(axis=1))
        eff_lin = np.sqrt(contrib / Y.shape[1])
        out["metrics"]["s11"] = dict(
            effect=20 * np.log10(np.maximum(eff_lin, 1e-12)), effect_unit="dB rms",
            label="S11 in band", unit="dB",
            share=contrib / (contrib.sum() + float(np.sum(np.abs(res) ** 2)) / (run.n - 1))
            if tot > 0 else 0 * contrib,
            slope=20 * np.log10(np.maximum(g_rms * 0.01, 1e-12)),
            r2=1.0 - float(np.sum(np.abs(res) ** 2)) / float(np.sum(np.abs(Yc) ** 2))
            if tot > 0 else 0.0,
            sigma=20 * math.log10(max(math.sqrt(tot / Y.shape[1]), 1e-12)), n=run.n,
            sum_slope=None, trace="S11")
    if run.limits and len(run.limit_margins) == run.n:
        M = np.array(run.limit_margins, dtype=float)
        for k, line in enumerate(run.limits):
            y = M[:, k]
            keep = np.isfinite(y)
            if keep.sum() < len(run.parts) + MC_SENS_MIN_EXTRA:
                continue
            b, var_x, share, r2, sig, n = _lsq_metric(X, y, keep)
            unit = "ns" if line["plot"] == "gd" else "dB"
            out["metrics"][f"lim{k}"] = dict(
                effect=np.abs(b) * np.sqrt(var_x), effect_unit=unit, label=line["name"],
                unit=f"{unit}/%", slope=b * 0.01, share=share, r2=r2, sigma=sig, n=n,
                sum_slope=None, limit=True, color=line["color"], trace=line["target"],
                ltype=line["type"], plot=line["plot"])
    return out


def mc_sensitivity_text(sens):
    """Text table of mc_sensitivity() results (part rows, one column pair per result)"""
    if not sens or not sens["metrics"]:
        return ""
    m = sens["metrics"]
    keys = [k for k in m if not m[k].get("limit")]
    lim_keys = [k for k in m if m[k].get("limit")]
    w = 17
    lines = [f"Component sensitivity, {sens['n']} trials: each result fitted to all part "
             "deviations at once.",
             "slope: %/% for a frequency, dB per +1 % for a level; for S11, the rms reflection "
             "that +1 % adds.",
             "share: the part's fraction of the result's variance (for S11, of the mean square "
             "change in S11).", "",
             f"{'':16}" + "".join(f"{m[k]['label']:>{w}}" for k in keys),
             f"{'Part':16}" + "".join(f"{'slope':>10}{'share':>7}" for k in keys)]
    for p, (ref, kind, desc) in enumerate(sens["parts"]):
        row = f"{ref:6}{desc:10}"
        for k in keys:
            big = m[k]["share"][p] == np.max(m[k]["share"])
            sl = (f"{m[k]['slope'][p]:10.1f}" if k == "s11" else f"{m[k]['slope'][p]:+10.3f}")
            row += f"{sl}{100 * m[k]['share'][p]:6.1f}{'*' if big else ' '}"
        lines.append(row)
    lines.append(f"{'σ of result':16}" + "".join(
        f"{m[k]['sigma']:>10.4g}{'MHz' if m[k]['unit'] == '%/%' else 'dB':>7}" for k in keys))
    lines.append(f"{'Fit R²':16}" + "".join(f"{m[k]['r2']:>10.3f}{'':7}" for k in keys))
    sums = [m[k]["sum_slope"] for k in keys]
    if any(v is not None for v in sums):
        lines.append(f"{'Σ slope':16}" + "".join(
            (f"{v:+10.3f}" if v is not None else f"{'':10}") + f"{'':7}" for v in sums))
    lines.append("")
    lines.append("* = largest contributor. The shares of a result add up to about its R². Σ slope of a")
    lines.append("frequency should be close to −1: all parts 1 % high move every frequency 1 % down.")
    if "s11" in m:
        lines.append("σ of the S11 response is the rms change in S11 over the S11 band, in dB.")
    low = [m[k]["label"] for k in keys if m[k]["r2"] < 0.9]
    if low:
        lines.append(f"R² < 0.9 for {', '.join(low)}: at these tolerances the result is clearly")
        lines.append("non-linear in the part values, so the shares are approximate.")
    if lim_keys:
        lines += ["", "Limit lines: worst margin of each line (slope in dB or ns per +1 % on the "
                      "part; + = more margin)",
                  f"{'':16}" + "".join(f"{m[k]['label'][:15]:>{w}}" for k in lim_keys),
                  f"{'Part':16}" + "".join(f"{'slope':>10}{'share':>7}" for k in lim_keys)]
        for p, (ref, kind, desc) in enumerate(sens["parts"]):
            row = f"{ref:6}{desc:10}"
            for k in lim_keys:
                big = m[k]["share"][p] == np.max(m[k]["share"])
                row += (f"{m[k]['slope'][p]:+10.4f}{100 * m[k]['share'][p]:6.1f}"
                        f"{'*' if big else ' '}")
            lines.append(row)
        lines.append(f"{'σ of margin':16}" + "".join(
            f"{m[k]['sigma']:>10.3f}{m[k]['effect_unit']:>7}" for k in lim_keys))
        lines.append(f"{'Fit R²':16}" + "".join(f"{m[k]['r2']:>10.3f}{'':7}" for k in lim_keys))
        low = [m[k]["label"] for k in lim_keys if m[k]["r2"] < 0.9]
        if low:
            lines.append(f"R² < 0.9 for {', '.join(low)}: the worst point moves along the line "
                         "from trial to trial, so the shares are approximate.")
    top = []
    for k in keys + lim_keys:
        order = np.argsort(m[k]["share"])[::-1][:3]
        top.append(f"{m[k]['label']}{' margin' if m[k].get('limit') else ''}: " + ", ".join(
            f"{sens['parts'][i][0]} {100 * m[k]['share'][i]:.0f} %" for i in order))
    lines += ["", "Largest contributors —"] + [f"  {t}" for t in top]
    return "\n".join(lines)


MC_SENS_VIEWS = (("main", "−3 dB edges + S11"), ("ref", "S21 at fc/f0 + S11"),
                 ("all", "All results"), ("limits", "Limit-line margins"))
MC_SENS_VALUES = (("effect", "Effect (1σ)"), ("share", "Share of variance"),
                  ("slope", "Slope per 1 %"))


def mc_sens_keys(sens, view):
    """The results a sensitivity view shows"""
    if not sens:
        return []
    m = sens["metrics"]
    edges = [k for k in ("edge_lo", "edge_hi") if k in m]
    if view == "limits":
        return [k for k, v in m.items() if v.get("limit")][:6]
    keys = {"main": edges + ["s11"], "ref": ["s21_ref", "s11"],
            "all": edges + ["s21_ref", "s11"]}[view]
    return [k for k in keys if k in m]


def _sens_value_text(m, k, value, v):
    if value == "share":
        return f"{100 * v:.1f} %"
    if value == "slope":
        return f"{v:.0f} dB" if k == "s11" else f"{v:+.3f} {m['unit']}"
    if k == "s11":
        return f"{v:.0f} dB"
    return f"{v:.3g} {m['effect_unit']}"


def mc_draw_sensitivity(fig, sens, title=None, view="main", value="effect"):
    """
    Bar charts of the component sensitivities, one panel per result: a rounded bar
    per part on a light track, scaled to the largest part in that panel, with the
    value at the right.
      value = "effect": the 1σ change of the result that the part causes alone
              (MHz or dB; for S11 the rms change in S11, in dB),
              "share" : its fraction of the result's variance,
              "slope" : the change for +1 % on the part (%/% or dB/%).
    """
    fig.clear()
    if not sens or not sens["metrics"]:
        ax = fig.add_subplot(111)
        ax.axis("off")
        ax.text(0.5, 0.5, "Run more trials to see the sensitivities\n"
                          f"(at least the number of parts + {MC_SENS_MIN_EXTRA}).",
                ha="center", va="center", fontsize=11, color="#555")
        return
    keys = mc_sens_keys(sens, view)
    if not keys:
        ax = fig.add_subplot(111)
        ax.axis("off")
        ax.text(0.5, 0.5, ("No limit lines were tested in this run.\nDefine them with "
                           "Edit… next to Limits in the main window, then run again.") if view == "limits"
                else "Nothing to show for this view.",
                ha="center", va="center", fontsize=11, color="#555")
        return
    axes = fig.subplots(1, len(keys), sharey=True, squeeze=False)[0]
    refs = [p[0] for p in sens["parts"]]
    n = len(refs)
    y = np.arange(n)
    fig_h = fig.get_size_inches()[1] * fig.dpi
    lw = float(np.clip(0.45 * fig_h / (n + 3), 3.0, 11.0))      # bar thickness in points
    for ax, k in zip(axes, keys):
        m = sens["metrics"][k]
        color = m["color"] if m.get("limit") else MC_TRACE_COLORS[m["trace"]]
        raw = np.asarray(m[value], dtype=float)
        mag = 10 ** (raw / 20) if (k == "s11" and value in ("slope", "effect")) else np.abs(raw)
        top = float(mag.max()) or 1.0
        frac = mag / top
        big = int(np.argmax(mag))
        for yi in y:
            ax.plot([0, 1], [yi, yi], color="#e6eaf0", lw=lw, solid_capstyle="round", zorder=1)
            if frac[yi] > 0:
                ax.plot([0, max(frac[yi], 1e-3)], [yi, yi], color=color, lw=lw,
                        solid_capstyle="round", zorder=2, alpha=1.0 if yi == big else 0.8)
            ax.annotate(_sens_value_text(m, k, value, raw[yi]), (1.0, yi),
                        xytext=(lw / 2 + 4, 0), textcoords="offset points", va="center",
                        ha="left", fontsize=7.5, color="#333",
                        fontweight="bold" if yi == big else "normal")
        ax_px = ax.get_position().width * fig.get_size_inches()[0] * fig.dpi
        text_px = 82 + lw
        ax.set_xlim(-lw / max(ax_px - text_px, 40), 1 + text_px / max(ax_px - text_px, 40))
        ax.set_ylim(n - 0.4, -0.6)
        for side in ("top", "right", "bottom", "left"):
            ax.spines[side].set_visible(False)
        ax.set_xticks([])
        ax.tick_params(axis="y", length=0, labelsize=8.5)
        if value == "effect":
            sig = (f"total σ {m['sigma']:.3g} MHz" if m["unit"] == "%/%" else
                   f"total rms ΔS11 {m['sigma']:.1f} dB" if k == "s11" else
                   f"total σ {m['sigma']:.3g} {m['effect_unit']}")
        else:
            sig = f"R² = {m['r2']:.2f}"
        name = ("S11 over the band" if k == "s11" else
                f"{m['label'][:16]}\n{'GD ' if m.get('plot') == 'gd' else ''}{m['trace']} "
                f"{m['ltype']} margin" if m.get("limit") else f"{m['trace']}: {m['label']}")
        ax.set_title(f"{name}\n{sig}", fontsize=8.5 if len(keys) > 3 else 9, color=color,
                     loc="left")
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(refs)
    for lab in axes[0].get_yticklabels():
        lab.set_color("#1f4e9c")
        lab.set_fontweight("bold")
    fig.suptitle((f"{title} — component sensitivity" if title else "Component sensitivity")
                 + f", {sens['n']} trials", fontsize=10)
    notes = {"effect": "Effect: the 1σ change each part causes on its own (S11: the rms change).",
             "share": "Share: each part's fraction of the variance of the result.",
             "slope": "Slope: change for +1 % on the part (S11: the reflection a 1 % error adds)."}
    fig.text(0.5, 0.005, notes[value] + "  Bars: relative to the largest part.",
             ha="center", va="bottom", fontsize=7.5, color="#555")


def mc_add_collection(ax, f, ys, color):
    """Adds trial curves (already in plot units) to an axes as one LineCollection"""
    from matplotlib.collections import LineCollection
    if len(ys) == 0:
        return
    arr = np.asarray(ys, dtype=float)
    segs = np.stack([np.broadcast_to(f, arr.shape), arr], axis=-1)
    ax.add_collection(LineCollection(segs, colors=color, linewidths=0.6, alpha=0.35, zorder=3),
                      autolim=False)


# ---------------------------------------------------------------------------
# Plot markers (as in diplexer.py): up to six markers, each set by a frequency
# in MHz ("145") or by a level on a trace ("S21=-3", "S11=-20:2" = 2nd crossing).
# Marker readings are computed exactly at the marker frequency, not snapped to
# the sweep grid; level crossings are refined by bisection.
# ---------------------------------------------------------------------------

MAX_MARKERS = 6
MARKER_COLORS = ("#111111", "#e07b00", "#8e44ad", "#00838f", "#c2185b", "#5d6d00")
MARKER_TRACES = ("S21", "S11", "S22")          # traces a level marker can use (S12 = S21)

_LEVEL_SPEC = re.compile(
    r"^\s*S\s*([12])\s*([12])\s*[=@]\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+))\s*(?:dB)?"
    r"\s*(?:[:#]\s*(\d+))?\s*$", re.IGNORECASE)


def parse_marker_spec(text):
    """
    A marker is either a frequency in MHz ("145") or a level on a trace:
    "S21=-3" places it where |S21| crosses -3 dB; "S11=-20:2" picks the second
    crossing (counting up in frequency). '@' may replace '=', a trailing "dB" is
    allowed, and S12 is the same as S21. Returns a dict; raises ValueError.
    """
    txt = str(text).strip()
    try:
        f = float(txt)
    except ValueError:
        m = _LEVEL_SPEC.match(txt)
        if not m:
            raise ValueError(f"'{txt}' is neither a frequency in MHz nor a level such as S21=-3")
        name = f"S{m.group(1)}{m.group(2)}"
        key = 'S21' if name in ('S21', 'S12') else name
        n = int(m.group(4)) if m.group(4) else None
        if n is not None and n < 1:
            raise ValueError("the crossing number after ':' starts at 1")
        return {"kind": "level", "key": key, "name": name, "level": float(m.group(3)), "n": n}
    if f <= 0:
        raise ValueError("frequency must be positive")
    return {"kind": "freq", "f": f}


def s_at(arms, z0, f_mhz, z_load=None):
    """Exact S-parameters (dict of scalars) at one frequency in MHz"""
    sp = calculate_s_parameters(arms, z0, np.array([f_mhz * 1e6]), z_load)
    return {k: v[0] for k, v in sp.items()}


def marker_level_crossings(arms, z0, z_load, key, level_db, freqs_mhz, grid_complex):
    """
    Frequencies (MHz, ascending) within the sweep where |S_key| crosses level_db.
    Sign changes on the sweep grid are refined by bisection on the exact
    S-parameters (crossings closer together than one sweep step can be missed).
    """
    freqs = np.asarray(freqs_mhz, dtype=float)
    g = 20 * np.log10(np.maximum(np.abs(grid_complex), 1e-300)) - level_db

    def exact(f):
        return 20 * math.log10(max(abs(s_at(arms, z0, f, z_load)[key]), 1e-300)) - level_db

    out = []
    for k in range(len(freqs) - 1):
        a, b = g[k], g[k + 1]
        if a == 0:
            out.append(float(freqs[k]))
        elif a * b < 0:
            lo, hi, glo = freqs[k], freqs[k + 1], a
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                gm = exact(mid)
                if gm == 0:
                    lo = hi = mid
                    break
                if (gm < 0) == (glo < 0):
                    lo, glo = mid, gm
                else:
                    hi = mid
            out.append(float(0.5 * (lo + hi)))
    if len(g) and g[-1] == 0:
        out.append(float(freqs[-1]))
    return out


def resolve_marker_specs(texts, arms, z0, z_load, freqs_mhz, s_params):
    """
    Turns up to MAX_MARKERS marker entries into frequencies. Returns one item per
    slot: None for a blank slot, else a dict with label, colour, spec, desc (what
    defines it), f (MHz, or None if a level is not reached) and note.
    Raises ValueError naming the slot for bad input.
    """
    out, cache = [], {}
    for k, text in enumerate(list(texts)[:MAX_MARKERS]):
        if text is None or str(text).strip() == "":
            out.append(None)
            continue
        label = f"M{k + 1}"
        try:
            spec = parse_marker_spec(text)
        except ValueError as exc:
            raise ValueError(f"Marker {label}: {exc}.")
        item = {"label": label, "colour": MARKER_COLORS[k % len(MARKER_COLORS)],
                "spec": spec, "note": "", "k": k}
        if spec["kind"] == "freq":
            item.update(f=spec["f"], desc=f"{spec['f']:g} MHz")
        else:
            ck = (spec["key"], spec["level"])
            if ck not in cache:
                cache[ck] = marker_level_crossings(arms, z0, z_load, spec["key"], spec["level"],
                                                   freqs_mhz, s_params[spec["key"]])
            hits = cache[ck]
            n = spec["n"] or 1
            desc = f"{spec['name']} = {spec['level']:g} dB"
            if spec["n"] or len(hits) > 1:
                desc += f" #{n}"
            item["desc"] = desc
            if n <= len(hits):
                item["f"] = hits[n - 1]
            else:
                item["f"] = None
                item["note"] = ("not reached in sweep" if not hits
                                else f"only {len(hits)} crossing{'s' if len(hits) > 1 else ''}")
        out.append(item)
    return out


def db_text(z, decimals=3, floor_db=-200.0):
    """|z| in dB as text; values below floor_db (numerical nulls) shown as '< floor'"""
    db = 20 * math.log10(max(abs(z), 1e-300))
    return f"< {floor_db:g}" if db < floor_db else f"{db:.{decimals}f}"


def zin_text(z):
    if not np.isfinite(z) or abs(z) > 1e12:
        return "open"
    return f"{z.real:.2f} {'+' if z.imag >= 0 else '−'} j{abs(z.imag):.2f}"


# ---------------------------------------------------------------------------
# Time-domain responses: step, impulse and carrier-step envelope
#
# The S-parameters are calculated exactly (ABCD) on a uniform frequency grid
# that starts at DC, so no extrapolation is needed:
#   1. S(f) on 0..fmax (DC from the real part at a vanishingly small frequency)
#   2. a frequency-domain window limits the ringing from the cut-off at fmax
#   3. zero padding, inverse real FFT  -> impulse response h(t)
#   4. step response = running sum of h(t)
# The record length T = 1/df is chosen from the peak group delay and doubled
# until the impulse response has died away (no time aliasing).
#
# Carrier step: the input is cos(2 pi f0 t) u(t). The output is exactly
# y(t) = Re{exp(j 2 pi f0 t) g(t)}, with g(t) the complex envelope of the analytic
# (Hilbert) output signal, whose spectrum is H(f0 + x) [U(x) + U(x + 2 f0)] for
# f0 + x > 0 (U = spectrum of the unit step). |g(t)| is the RF envelope; it
# settles to |S21(f0)|.
# ---------------------------------------------------------------------------

TD_WINDOWS = ("none", "hann", "kaiser", "blackman")
TD_MAX_POINTS = 2 ** 19          # frequency points on the positive (or one-sided) grid
TD_TAIL = 1e-4                   # impulse tail level (re the peak) that counts as "died away"


def td_window(name, n, beta=6.0):
    """Half window of n points: 1 at DC (or the carrier), tapering towards 0 at the band edge"""
    if name == "none":
        return np.ones(n)
    if name == "kaiser":
        return np.kaiser(2 * n - 1, beta)[n - 1:]
    if name == "hann":
        return np.hanning(2 * n + 1)[n:-1]
    if name == "blackman":
        return np.blackman(2 * n + 1)[n:-1]
    raise ValueError(f"unknown window '{name}'")


def td_sparams(arms, z0, z_load, f, keys):
    """Complex S-parameters at frequencies f (Hz, may be negative or 0: H(-f) = conj H(f))"""
    f = np.asarray(f, dtype=float)
    fa = np.abs(f)
    tiny = max(float(fa.max()), 1.0) * 1e-12
    fa = np.where(fa < tiny, tiny, fa)
    s = calculate_s_parameters(arms, z0, fa, z_load)
    out = {}
    for k in keys:
        v = np.asarray(s[k], dtype=complex)
        v = np.where(f < 0, np.conj(v), v)
        v = np.where(np.abs(f) < tiny, v.real + 0j, v)    # a real network's DC response is real
        out[k] = v
    return out


def td_band(response, fc=None, f1=None, f2=None):
    """(lowest edge, highest edge, characteristic bandwidth) in Hz"""
    if response in ("Band-Pass", "Band-Stop"):
        return f1, f2, f2 - f1
    return fc, fc, fc


def td_auto_record(arms, z0, z_load, response, f_lo, f_hi, bw, f_top):
    """First guess for the record length (s): 8 x the largest pass-band group delay"""
    grids = [np.logspace(np.log10(f_lo / 100), np.log10(f_top), 3000)]
    if response in ("Band-Pass", "Band-Stop"):
        grids.append(np.linspace(max(f_lo - bw, f_lo * 0.05), f_hi + bw, 3000))
    else:
        grids.append(np.linspace(0.5 * f_lo, 1.5 * f_hi, 2000))
    f = np.unique(np.concatenate(grids))
    gd = np.abs(calculate_group_delay(arms, z0, f, Z_load=z_load))
    mag = np.abs(calculate_s_parameters(arms, z0, f, z_load)['S21'])
    gd[mag < 0.1 * np.max(mag)] = np.nan      # skip the stop band (phase jumps at transmission zeros)
    gd_peak = float(np.nanmax(gd)) if np.any(np.isfinite(gd)) else 0.0
    return max(8 * gd_peak, 10.0 / bw)


def time_response(arms, z0, z_load, response, fc=None, f1=None, f2=None, mode="step",
                  keys=("S21", "S11"), f0=None, window="hann", beta=6.0, upsample=2,
                  record=None, pre=0.05, max_points=TD_MAX_POINTS):
    """
    Time-domain response of the filter between its terminations.

    mode     'step' / 'impulse' (baseband input) or 'carrier' (cos(2 pi f0 t) step, envelope)
    record   record length in seconds (None = automatic, extended until the response settles)
    Returns {'t': seconds, 'traces': {key: {'step', 'impulse', 'final'}}, 'fmax', 'df',
             'record', 'limited', 'tail', 'mode', 'f0'}
    'step' is the step response (complex g(t) in carrier mode), 'impulse' is h(t) in 1/s,
    'final' the exact settled value (S at DC, or S at f0 in carrier mode).
    """
    f_lo, f_hi, bw = td_band(response, fc, f1, f2)
    carrier = mode == "carrier"
    if carrier:
        if not f0 or f0 <= 0:
            raise ValueError("Carrier frequency must be positive")
        top = min(10.0 * bw, f0)              # one-sided span around the carrier (above DC)
        f_top = f0 + top
    else:
        # High-pass and band-stop pass the edge of the step straight through: a wide grid
        # resolves that fast initial transient. Narrowed when a long record needs it.
        top_pref = {"Band-Pass": 4.0, "Low-Pass": 20.0}.get(response, 100.0) * f_hi
        top_min = (4.0 if response == "Band-Pass" else 10.0) * f_hi
        top = f_top = top_pref
    auto = record is None
    T = td_auto_record(arms, z0, z_load, response, f_lo, f_hi, bw, f_top) if auto else float(record)
    limited = False
    upsample = max(1, int(upsample))
    for attempt in range(8):
        if not carrier:
            top = f_top = min(top_pref, max(top_min, max_points / T))
        n = int(math.ceil(top * T - 1e-6))
        if n > max_points:
            n, limited = max_points, True
        n = max(n, 64)
        df = top / n
        if carrier:
            kneg = min(n, int(math.floor(f0 / df)))     # the envelope spectrum stops at f = 0
            k = np.arange(-kneg, n + 1)
            H = td_sparams(arms, z0, z_load, f0 + k * df, keys)
            w = td_window(window, n + 1, beta)[np.abs(k)]
            L = 2 * n * upsample
            nfft = L
        else:
            fg = np.arange(n + 1) * df
            H = td_sparams(arms, z0, z_load, fg, keys)
            w = td_window(window, n + 1, beta)
            nfft = 2 * n * upsample
        dt = 1.0 / (nfft * df)
        nroll = int(pre * nfft)
        traces, tail = {}, 0.0
        for key in keys:
            h = H[key] * w
            if carrier:
                G = np.zeros(nfft, dtype=complex)
                G[k % nfft] = h
                imp = np.fft.ifft(G)
                # Image term: the analytic output spectrum is H(f0+x)[U(x) + U(x + 2 f0)];
                # U(x) is handled by the running sum, U(x + 2 f0) = 1/(j 2 pi (x + 2 f0)) here
                G[k % nfft] = h / (2j * np.pi * (k * df + 2 * f0))
                image = np.fft.ifft(G) / dt
                final = complex(td_sparams(arms, z0, z_load, [f0], [key])[key][0])
            else:
                hp = np.zeros(nfft // 2 + 1, dtype=complex)
                hp[:n + 1] = h
                imp = np.fft.irfft(hp, n=nfft)
                final = float(H[key][0].real)
            # Settling check on a Hann-windowed copy, so that the ringing caused by the
            # cut-off at the top of the grid (window 'none') is not taken for a slow decay
            hw = H[key] * td_window("hann", n + 1)[np.abs(k)] if carrier else H[key] * td_window("hann", n + 1)
            if carrier:
                Gw = np.zeros(nfft, dtype=complex)
                Gw[k % nfft] = hw
                chk = np.fft.ifft(Gw)
            else:
                hpw = np.zeros(nfft // 2 + 1, dtype=complex)
                hpw[:n + 1] = hw
                chk = np.fft.irfft(hpw, n=nfft)
            peak = float(np.max(np.abs(chk)))
            if peak > 0:
                a, b = int(0.80 * nfft), int((1 - pre) * nfft) - 1
                tail = max(tail, float(np.max(np.abs(chk[a:b]))) / peak)
            imp = np.roll(imp, nroll)
            step = np.cumsum(imp) - 0.5 * imp          # trapezoidal running sum
            if carrier:
                step = step + np.roll(image, nroll)
            traces[key] = {'step': step, 'impulse': imp / dt, 'final': final}
        if not auto or limited or tail < TD_TAIL:
            break
        T *= 2
    t = (np.arange(nfft) - nroll) * dt
    return {'t': t, 'traces': traces, 'fmax': f_top, 'df': df, 'record': 1.0 / df,
            'limited': limited, 'tail': tail, 'mode': mode, 'f0': f0, 'dt': dt}


def td_settle_time(t, y, final, tol):
    """Time after which y stays within +-tol*|final| of final (None if never inside the record)"""
    out = np.nonzero(np.abs(y - final) > tol * abs(final))[0]
    if out.size == 0:
        return float(t[0])
    i = out[-1]
    if i >= y.size - 2:
        return None
    return float(t[i + 1])


def td_metrics(t, y, final, settle_tol=0.01):
    """
    Edge figures of a step (y real, or an envelope): 10-90 % rise, 50 % delay, overshoot,
    settling time. When the step settles to ~0 (high-pass / band-pass), the peak instead.
    """
    pos = t >= 0
    ymax = float(np.max(np.abs(y))) if y.size else 0.0
    if ymax == 0:
        return None
    if abs(final) < 1e-3 * ymax:
        i = int(np.argmax(np.abs(np.where(pos, y, 0))))
        return {'kind': 'peak', 'peak': float(y[i]), 't_peak': float(t[i]),
                'final': final}
    yn = y / final
    tp, yp = t[pos], yn[pos]

    def cross(level):
        idx = np.nonzero(yp >= level)[0]
        if idx.size == 0:
            return None
        i = idx[0]
        if i == 0:
            return float(tp[0])
        return float(np.interp(level, [yp[i - 1], yp[i]], [tp[i - 1], tp[i]]))

    t10, t50, t90 = cross(0.1), cross(0.5), cross(0.9)
    i_pk = int(np.argmax(yp))
    return {'kind': 'edge', 'final': final,
            'delay': t50,
            'rise': (t90 - t10) if (t10 is not None and t90 is not None) else None,
            'overshoot': max(0.0, float(yp[i_pk]) - 1.0) * 100.0, 't_peak': float(tp[i_pk]),
            'settle': td_settle_time(tp, yp, 1.0, settle_tol)}


def fmt_time(x):
    if x is None:
        return "—"
    if x == 0:
        return "0 s"
    for unit, k in (("s", 1), ("ms", 1e-3), ("µs", 1e-6), ("ns", 1e-9), ("ps", 1e-12)):
        if abs(x) >= k:
            return f"{x / k:.4g} {unit}"
    return f"{x / 1e-15:.4g} fs"


def td_activity_end(t, y, final, frac=0.01):
    """Last time at which y is still more than frac x its largest excursion away from final"""
    dev = np.abs(y - final)
    big = dev.max() if dev.size else 0.0
    if big <= 0:
        return None
    idx = np.nonzero(dev > frac * big)[0]
    return float(t[idx[-1]]) if idx.size else None


def td_decimate(t, y, max_points=20000):
    """Min/max decimation for plotting long records (keeps the envelope of RF ringing)"""
    n = y.size
    if n <= max_points:
        return t, y
    m = max_points // 2
    edges = np.linspace(0, n, m + 1).astype(int)
    i_lo = np.minimum.reduceat(np.arange(n), edges[:-1])
    seg_min = np.minimum.reduceat(y, edges[:-1])
    seg_max = np.maximum.reduceat(y, edges[:-1])
    tt = np.repeat(t[i_lo], 2)
    yy = np.empty(2 * m)
    yy[0::2], yy[1::2] = seg_min, seg_max
    return tt, yy


# ---------------------------------------------------------------------------
# Element voltages and currents (component stress)
#
# CW steady state at every analysis frequency. The ladder is solved from the
# load back to the source with a unit output, then scaled to the actual drive:
#   node:   shunt arm   I_in = I_out + V * Y_arm,  V unchanged
#           series arm  V_in = V_out + Z_arm * I,  I unchanged
# Inside an arm the (V, I) of the arm is split down its tree: a series group
# shares the current (V_k = Z_k I), a parallel group shares the voltage
# (I_k = Y_k V). All phasors are peak values; rms = peak / sqrt(2).
# Drive: a generator of internal resistance Rg delivering the given available
# power P (peak EMF Vg = sqrt(8 P Rg)); an ideal voltage source gives
# Vg = sqrt(2 P R) and an ideal current source Ig = sqrt(2 P / R), i.e. the
# power that source would put into the nominal load resistance R directly.
# ---------------------------------------------------------------------------

def dbm_to_watts(dbm):
    return 10 ** ((float(dbm) - 30.0) / 10.0)


def watts_to_dbm(w):
    return 10 * math.log10(max(float(w), 1e-30)) + 30.0


def eng_text(x, unit, digits=4):
    """Engineering notation: 12.34 mV, 1.234 A, 56.78 kV ..."""
    if x is None or not np.isfinite(x):
        return "—"
    if x == 0:
        return f"0 {unit}"
    for scale, p in ((1e9, 'G'), (1e6, 'M'), (1e3, 'k'), (1.0, ''), (1e-3, 'm'), (1e-6, 'µ'),
                     (1e-9, 'n'), (1e-12, 'p')):
        if abs(x) >= scale * 0.99995:
            return f"{x / scale:.{digits}g} {p}{unit}"
    return f"{x:.{digits}g} {unit}"


def _tree_vi(tree, V, I, s, out):
    """Split an arm's (V, I) down its network tree; leaf name -> (V, I) phasors"""
    if isinstance(tree, dict):
        out[tree['name']] = (V, I)
        return
    op, kids = tree
    with np.errstate(all='ignore'):
        if op == 'ser':
            for c in kids:
                _tree_vi(c, _impedance(c, s) * I, I, s, out)
        else:
            for c in kids:
                _tree_vi(c, V, _admittance(c, s) * V, s, out)


class Drive:
    """Generator: 'thevenin' (EMF vg in series with rg, rg may be 0) or 'norton' (ideal ig)"""
    def __init__(self, kind, amp, rg=0.0):
        self.kind, self.amp, self.rg = kind, float(amp), float(rg)


def drive_for(power_w, z0, z_load):
    """Generator for the design's source end at available power power_w"""
    if isinstance(z_load, SingleTerm) and z_load.mode == 'load':
        r = z_load.r
        if z_load.far == 'vsrc':
            return Drive('thevenin', math.sqrt(2 * power_w * r), 0.0)
        return Drive('norton', math.sqrt(2 * power_w / r))
    rg = z_load.r if isinstance(z_load, SingleTerm) else z0
    return Drive('thevenin', math.sqrt(8 * power_w * rg), rg)


def design_load_impedance(z0, z_load, n):
    """Complex load impedance array (n points) of the design's own termination"""
    if isinstance(z_load, SingleTerm):
        if z_load.mode == 'load':
            zl = z_load.r
        else:
            zl = np.inf if z_load.far == 'open' else 0.0
    else:
        zl = z0 if z_load is None else z_load
    return np.full(n, complex(zl) if np.isfinite(zl) else complex(np.inf, 0.0))


def element_stress(arms, freqs, drive, z_load):
    """
    Peak voltage and current phasors of every part at the frequencies freqs (Hz).
    z_load: complex array (inf = open). Returns {'leaves': {name: (V, I)},
    'v_in', 'i_in', 'v_out', 'i_out'} (complex arrays, peak).
    """
    f = np.asarray(freqs, dtype=float)
    s = 2j * np.pi * f
    zl = np.asarray(z_load, dtype=complex)
    open_ = ~np.isfinite(zl)
    with np.errstate(all='ignore'):
        V = np.where(open_, 1.0 + 0j, zl)
        I = np.where(open_, 0j, 1.0 + 0j)
        v_out, i_out = V.copy(), I.copy()
        arm_vi = [None] * len(arms)
        for k in range(len(arms) - 1, -1, -1):
            arm = arms[k]
            if arm['pos'] == 'shunt':
                ia = _admittance(arm['net'], s) * V
                arm_vi[k] = (V, ia)
                I = I + ia
            else:
                va = _impedance(arm['net'], s) * I
                arm_vi[k] = (va, I)
                V = V + va
        if drive.kind == 'thevenin':
            scale = drive.amp / (V + drive.rg * I)
        else:
            scale = drive.amp / I
        scale = np.where(np.isfinite(scale), scale, 0.0)
        out = {}
        for arm, (va, ia) in zip(arms, arm_vi):
            _tree_vi(arm['net'], va * scale, ia * scale, s, out)
    return {'leaves': out, 'v_in': V * scale, 'i_in': I * scale,
            'v_out': v_out * scale, 'i_out': i_out * scale}


def stress_summary(arms, freqs, drive, z_load_fn, refine=True):
    """
    Worst case (maximum over freqs) of every part: peak / rms voltage and current and the
    loss power, each with the frequency where it occurs. Maxima are refined on a fine grid
    around the sweep point where they occur, so narrow resonances are not missed.
    z_load_fn(f) -> complex load impedance array. Returns (rows, sweep data).
    """
    f = np.asarray(freqs, dtype=float)
    res = element_stress(arms, f, drive, z_load_fn(f))
    leaves = [lf for arm in arms for lf in _leaves(arm['net'])]
    if refine and f.size > 2:
        extra = []
        for lf in leaves:
            V, I = res['leaves'][lf['name']]
            for arr in (np.abs(V), np.abs(I)):
                i = int(np.nanargmax(np.nan_to_num(arr, nan=-1.0)))
                a, b = f[max(i - 1, 0)], f[min(i + 1, f.size - 1)]
                if b > a > 0:
                    extra.append(np.geomspace(a, b, 41))
        if extra:
            ff = np.unique(np.concatenate([f] + extra))
            res = element_stress(arms, ff, drive, z_load_fn(ff))
            f = ff
    rows = []
    for arm in arms:
        for lf in _leaves(arm['net']):
            V, I = res['leaves'][lf['name']]
            av, ai = np.nan_to_num(np.abs(V)), np.nan_to_num(np.abs(I))
            p = np.nan_to_num(0.5 * np.real(V * np.conj(I))) if lf.get('q') else np.zeros(f.size)
            iv, ii, ip = int(np.argmax(av)), int(np.argmax(ai)), int(np.argmax(p))
            rows.append({'name': lf['name'], 'kind': lf['kind'], 'display': lf.get('display', ''),
                         'pos': arm['pos'], 'v_pk': float(av[iv]), 'f_v': float(f[iv]),
                         'i_pk': float(ai[ii]), 'f_i': float(f[ii]),
                         'p_loss': float(max(p[ip], 0.0)), 'f_p': float(f[ip])})
    return rows, dict(res, freq=f)


# Touchstone load (.s1p: reflection; .s2p etc.: S11 with the other ports in their reference)
_TS_MULT = {"HZ": 1.0, "KHZ": 1e3, "MHZ": 1e6, "GHZ": 1e9}


def read_touchstone(path):
    """Touchstone v1 / simple v2 S-parameter file -> (freq Hz, S [F, n, n], z0)"""
    m = re.search(r"\.s(\d+)p$", path.lower())
    nports = int(m.group(1)) if m else None
    unit, fmt, z0 = "GHZ", "MA", 50.0
    order_12_21 = False
    nums = []
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.split("!")[0].strip()
            if not line:
                continue
            if line.startswith("#"):
                toks = line[1:].upper().split()
                for i, tkn in enumerate(toks):
                    if tkn in _TS_MULT:
                        unit = tkn
                    elif tkn in ("MA", "DB", "RI"):
                        fmt = tkn
                    elif tkn == "R" and i + 1 < len(toks):
                        z0 = float(toks[i + 1])
                    elif tkn in ("Y", "Z", "H", "G"):
                        raise ValueError(f"Only S-parameter files are supported (found '{tkn}').")
                continue
            if line.startswith("["):
                kw = line.upper()
                if kw.startswith("[NUMBER OF PORTS]"):
                    nports = int(kw.split("]")[1])
                elif kw.startswith("[TWO-PORT DATA ORDER]"):
                    order_12_21 = "12_21" in kw
                elif kw.startswith("[REFERENCE]"):
                    vals = kw.split("]")[1].split()
                    if vals:
                        z0 = float(vals[0])
                continue
            nums.extend(float(x) for x in line.split())
    if nports is None:
        raise ValueError("Cannot determine the port count (use a .sNp file name).")
    per_row = 1 + 2 * nports * nports
    data = np.asarray(nums)
    if data.size == 0 or data.size % per_row:
        raise ValueError("The data do not match the port count.")
    data = data.reshape(-1, per_row)
    freq = data[:, 0] * _TS_MULT[unit]
    a, b = data[:, 1::2], data[:, 2::2]
    if fmt == "RI":
        sv = a + 1j * b
    elif fmt == "MA":
        sv = a * np.exp(1j * np.deg2rad(b))
    else:
        sv = 10 ** (a / 20) * np.exp(1j * np.deg2rad(b))
    S = sv.reshape(-1, nports, nports)
    if nports == 2 and not order_12_21:
        S = S.transpose(0, 2, 1)
    order = np.argsort(freq)
    return freq[order], S[order], z0


class TouchstoneLoad:
    """Load impedance from a Touchstone file: Z = Z0 (1 + S11) / (1 - S11), S11 interpolated
    (real and imaginary parts) between the file's frequencies"""
    def __init__(self, path):
        self.path = path
        self.freq, S, self.z0 = read_touchstone(path)
        self.nports = S.shape[1]
        self.s11 = S[:, 0, 0]
        if self.freq.size < 1:
            raise ValueError("The file has no data points.")

    def covers(self, f):
        f = np.asarray(f, dtype=float)
        return (f >= self.freq[0] * (1 - 1e-9)) & (f <= self.freq[-1] * (1 + 1e-9))

    def __call__(self, f):
        f = np.asarray(f, dtype=float)
        g = np.interp(f, self.freq, self.s11.real) + 1j * np.interp(f, self.freq, self.s11.imag)
        with np.errstate(all='ignore'):
            z = self.z0 * (1 + g) / (1 - g)
        return np.where(np.abs(1 - g) < 1e-12, complex(np.inf, 0), z)

    def describe(self):
        return (f"{os.path.basename(self.path)}: {self.nports}-port, {self.freq.size} points, "
                f"{self.freq[0] / 1e6:g}–{self.freq[-1] / 1e6:g} MHz, Z0 = {self.z0:g} Ω"
                + ("" if self.nports == 1 else " (S11, other ports terminated in Z0)"))



# ----------------------------------------------------------------------------------------
# Live plot readout (rev63): while the mouse is over a plot, a dashed cursor line follows it
# and a box lists every trace's value at the mouse position (interpolated), with a dot on
# each trace - updated in real time (blitting, so the plot itself is not redrawn).
# ----------------------------------------------------------------------------------------
from matplotlib.lines import Line2D as _HoverLine
from matplotlib.transforms import IdentityTransform as _HoverIdentity
from matplotlib.offsetbox import (TextArea as _HoverText, HPacker as _HoverH,
                                  VPacker as _HoverV, AnnotationBbox as _HoverBox)

LIVE_READOUT = {'on': True}          # View ▸ Live plot readout


def _hover_unit(label):
    """Unit in the brackets of an axis label: 'S21 (dB)' -> 'dB', 'VSWR' -> ''"""
    m = re.search(r'\(([^()]*)\)\s*$', label or "")
    return m.group(1).strip() if m else ""


def hover_value_text(v, unit):
    """A readout value with its unit"""
    if v is None or not np.isfinite(v):
        return "∞" if v is not None and np.isinf(v) else "—"
    if unit in ('dB', '°') and abs(v) < (0.005 if unit == 'dB' else 0.05):
        v = 0.0
    if unit == 'dB':
        return f"{v:.2f} dB"
    if unit == '°':
        return f"{v:.1f}°"
    txt = f"{v:#.4g}".rstrip('.')                  # 4 significant digits, zeros kept: 0.2000
    if 'e' in txt:
        txt = f"{v:.4g}"
    return txt + (f" {unit}" if unit else "")


def hover_x_text(x, unit):
    if unit == 'MHz':
        return f"{x / 1000:.6g} GHz" if abs(x) >= 1000 else f"{x:.6g} MHz"
    return f"{x:.5g}" + (f" {unit}" if unit else "")


def hover_tag(line, name, fmt=None):
    """Names a plotted line for the live readout (fmt: value -> text; default from the axis unit)"""
    line._hover = (name, fmt)
    return line


def smith_hover_spec(traces, x, y):
    """Readout for a Smith chart: the trace point nearest the mouse, and every trace at that
    frequency.  traces = [(name, colour, f_MHz, gamma, Z0)]"""
    p = complex(x, y)
    best = None
    for name, col, ff, g, zref in traces:
        if g is None or len(g) == 0:
            continue
        d = np.abs(np.asarray(g) - p)
        if not np.isfinite(d).any():
            continue
        i = int(np.nanargmin(d))
        if best is None or d[i] < best[0]:
            best = (d[i], ff[i])
    if best is None:
        return None
    fm = best[1]
    rows, points = [], []
    for name, col, ff, g, zref in traces:
        if g is None or len(g) == 0:
            continue
        i = int(np.argmin(np.abs(np.asarray(ff) - fm)))
        gm = complex(g[i])
        mag = abs(gm)
        with np.errstate(all='ignore'):
            z = zref * (1 + gm) / (1 - gm)
        ztxt = (f"{z.real:.4g} {'+' if z.imag >= 0 else '−'} j{abs(z.imag):.4g} Ω"
                if np.isfinite(z) and abs(z) < 1e6 * zref else "∞ (open)")
        vswr = (1 + mag) / (1 - mag) if mag < 1 - 1e-9 else float('inf')
        rows.append((col, name, f"{20 * math.log10(max(mag, 1e-12)):.2f} dB ∠{math.degrees(np.angle(gm)):.1f}°"))
        rows.append((None, "   Z", ztxt))
        rows.append((None, "   VSWR", f"{vswr:.3f}" if vswr < 1000 else "> 1000"))
        points.append((gm.real, gm.imag, col))
    return {'header': hover_x_text(fm, 'MHz'), 'rows': rows, 'points': points, 'vline': False}


class LiveReadout:
    """Live cursor readout for one matplotlib canvas.

    axes_fn() returns the axes that get a readout.  An axes may carry _hover_provider(x, y) ->
    {'header', 'rows': [(colour or None, name, value text)], 'points': [(x, y, colour)],
    'vline': bool} (used for the Smith charts); otherwise the visible lines of the panel under
    the mouse are interpolated at the mouse frequency / time."""
    MAX_ROWS = 16

    def __init__(self, canvas, axes_fn, all_panels=False, per_panel=False):
        self.canvas, self.fig, self.axes_fn = canvas, canvas.figure, axes_fn
        self.all_panels = all_panels      # one box with the traces of every panel of the stack
        self.per_panel = per_panel        # a box in every panel of the stack, each with its own traces
        self.bg = None
        self.arts = []
        self.last_event = None
        canvas.mpl_connect('draw_event', self._on_draw)
        canvas.mpl_connect('motion_notify_event', self._on_move)
        canvas.mpl_connect('axes_leave_event', self._on_leave)
        canvas.mpl_connect('figure_leave_event', self._on_leave)

    # ---- drawing helpers
    def _on_draw(self, event):
        try:
            self.bg = self.canvas.copy_from_bbox(self.fig.bbox)
        except Exception:
            self.bg = None
            return
        if self.arts:                    # keep the readout through redraws (e.g. dragging a marker)
            if self.last_event is not None and self._build(self.last_event):
                for a in self.arts:
                    self.fig.draw_artist(a)
            else:
                self.arts = []

    def _blit(self):
        if self.bg is None:
            return
        try:
            self.canvas.restore_region(self.bg)
            for a in self.arts:
                self.fig.draw_artist(a)
            self.canvas.blit(self.fig.bbox)
        except Exception:
            pass

    def _on_leave(self, event):
        if event.name == 'axes_leave_event' and self._target(event) is not None:
            return
        self.last_event = None
        if self.arts:
            self.arts = []
            self._blit()

    def clear(self):
        self.last_event = None
        if self.arts:
            self.arts = []
            self._blit()

    def _target(self, event):
        """The readout axes under the mouse, or None"""
        if event.x is None or event.y is None:
            return None
        try:
            allowed = [a for a in (self.axes_fn() or []) if a is not None and a.figure is self.fig]
        except Exception:
            return None
        hits = [a for a in allowed if a.bbox.contains(event.x, event.y)]
        if not hits:
            return None
        for a in hits:
            if getattr(a, '_hover_provider', None) is not None:
                return a
        return hits[0]

    def _on_move(self, event):
        if not LIVE_READOUT['on']:
            if self.arts:
                self.clear()
            return
        ax = self._target(event)
        if ax is None:
            if self.arts:
                self.clear()
            return
        self.last_event = event
        if not self._build(event):
            self.arts = []
        self._blit()

    # ---- content
    def _panel(self, ax, allowed):
        """The axes drawn in the same place as ax (twin y axes included)"""
        b = ax.bbox.bounds
        return [a for a in allowed if all(abs(p - q) < 0.5 for p, q in zip(a.bbox.bounds, b))]

    def _spec(self, event, ax, allowed):
        prov = getattr(ax, '_hover_provider', None)
        if prov is not None:
            x, y = ax.transData.inverted().transform((event.x, event.y))
            return prov(x, y)
        panel = self._panel(ax, allowed)
        x = panel[0].transData.inverted().transform((event.x, event.y))[0]
        # x unit from the frequency / time label of the stack
        sibs = [a for a in allowed if a.get_shared_x_axes().joined(a, ax)] or panel
        xunit = next((_hover_unit(a.get_xlabel()) for a in sibs if a.get_xlabel()), "")
        if self.all_panels or self.per_panel:
            reps = []
            for a in sorted(sibs, key=lambda a: -a.bbox.y1):
                if not any(all(abs(p - q) < 0.5 for p, q in zip(a.bbox.bounds, r.bbox.bounds)) for r in reps):
                    reps.append(a)
            groups = [self._panel(r, allowed) for r in reps]
            if self.all_panels:
                groups = [[pax for g in groups for pax in g]]
        else:
            groups = [panel]
        boxes, points = [], []
        for group in groups:
            rows = self._panel_rows(group, x, points)
            if rows:
                boxes.append((ax if len(groups) == 1 else group[0], rows))
        if not boxes:
            return None
        return {'header': hover_x_text(x, xunit), 'boxes': boxes, 'points': points, 'vline': True,
                'x': x, 'sibs': sibs}

    def _panel_rows(self, group, x, points):
        """Readout rows of the traces in the axes of one panel at x (dots added to points)"""
        rows = []
        for pax in group:
            yunit = _hover_unit(pax.get_ylabel())
            for ln in pax.get_lines():
                tag = getattr(ln, '_hover', None)
                label = ln.get_label()
                if not ln.get_visible():
                    continue
                if tag is None:
                    if label.startswith('_') or ln.get_linestyle() in ('None', 'none', '', ' '):
                        continue
                    tag = (label, None)
                xd = np.asarray(ln.get_xdata(), dtype=float)
                if xd.size < 3:
                    continue
                yd = np.asarray(ln.get_ydata(), dtype=float)
                if not (xd[0] <= x <= xd[-1]) and not (xd[-1] <= x <= xd[0]):
                    continue
                if xd[-1] < xd[0]:
                    xd, yd = xd[::-1], yd[::-1]
                i = int(np.searchsorted(xd, x))
                i = min(max(i, 1), xd.size - 1)
                x0, x1, y0, y1 = xd[i - 1], xd[i], yd[i - 1], yd[i]
                if np.isfinite(y0) and np.isfinite(y1):
                    v = y0 + (y1 - y0) * ((x - x0) / (x1 - x0) if x1 != x0 else 0.0)
                else:
                    v = y0 if abs(x - x0) <= abs(x1 - x) else y1
                name, fmt = tag
                txt = fmt(v) if fmt else hover_value_text(v, yunit)
                txt = re.sub(r'^-(0(?:\.0*)?)(?![\d.])', r'\1', txt)      # no "-0.00"
                rows.append((ln.get_color(), name, txt))
                if np.isfinite(v):
                    px, py = pax.transData.transform((x, v))
                    if pax.bbox.y0 - 1 <= py <= pax.bbox.y1 + 1:
                        points.append(('px', px, py, ln.get_color()))
            extra = getattr(pax, '_hover_extra', None)
            if extra is not None:
                try:
                    for col, name, v, fmt in extra(x):
                        rows.append((col, name, fmt(v) if fmt else hover_value_text(v, yunit)))
                        if v is not None and np.isfinite(v):
                            px, py = pax.transData.transform((x, v))
                            if pax.bbox.y0 - 1 <= py <= pax.bbox.y1 + 1:
                                points.append(('px', px, py, col))
                except Exception:
                    pass
        return rows

    def _build(self, event):
        """Creates the readout artists for the mouse position; False when there is nothing to show"""
        allowed = [a for a in (self.axes_fn() or []) if a is not None and a.figure is self.fig]
        ax = self._target(event)
        if ax is None:
            return False
        try:
            spec = self._spec(event, ax, allowed)
        except Exception:
            spec = None
        if not spec:
            return False
        arts = []
        ident = _HoverIdentity()
        # cursor line through every panel of the stack
        if spec.get('vline'):
            seen = []
            for a in spec['sibs']:
                bb = a.bbox
                if any(abs(bb.y0 - s) < 0.5 for s in seen):
                    continue
                seen.append(bb.y0)
                px = a.transData.transform((spec['x'], 0))[0]
                arts.append(_HoverLine([px, px], [bb.y0, bb.y1], transform=ident, color='#4a90c0',
                                       linestyle=(0, (3, 3)), linewidth=1.0, alpha=0.9))
        # dots on the traces
        for pt in spec['points']:
            if pt[0] == 'px':
                _, px, py, col = pt
            else:
                px, py = ax.transData.transform((pt[0], pt[1]))
                col = pt[2]
            arts.append(_HoverLine([px], [py], transform=ident, marker='o', markersize=6,
                                   markerfacecolor=col, markeredgecolor='white', markeredgewidth=1.2,
                                   linestyle='none'))
        # the readout box(es): one per panel, or one for the whole plot
        boxes = spec.get('boxes') or [(ax, spec['rows'])]
        for bax, rows in boxes:
            arts.append(self._make_box(event, bax, spec['header'], rows, near=not spec.get('vline')))
        for a in arts:
            a.set_figure(self.fig)
            a.set_animated(True)
        self.arts = arts
        return True

    def _make_box(self, event, ax, header, rows, near=False):
        """The readout box for one panel, at its top beside the cursor (near: beside the mouse)"""
        n_all = len(rows)
        if n_all > self.MAX_ROWS:
            rows = rows[:self.MAX_ROWS - 1] + [(None, f"… {n_all - self.MAX_ROWS + 1} more", "")]
        fs = 8.5
        dots = [_HoverText("●" if c else " ", textprops=dict(color=c or 'white', fontsize=fs))
                for c, _n, _v in rows]
        names = [_HoverText(n, textprops=dict(color='#222', fontsize=fs)) for _c, n, _v in rows]
        vals = [_HoverText(v, textprops=dict(color='#000', fontsize=fs, fontweight='bold'))
                for _c, _n, v in rows]
        body = _HoverH(children=[_HoverV(children=dots, sep=2, align='left'),
                                 _HoverV(children=names, sep=2, align='left'),
                                 _HoverV(children=vals, sep=2, align='right')], sep=5, align='top')
        head = _HoverText(header, textprops=dict(color='#000', fontsize=fs + 0.5, fontweight='bold'))
        box = _HoverV(children=[head, body], sep=5, align='left')
        bb = ax.bbox
        top = (event.y - 12) if near else (min(bb.y1, self.fig.bbox.y1) - 6)

        def make(x, align):
            ab = _HoverBox(box, (x, top), xycoords='figure pixels',
                           box_alignment=(align, 1), frameon=True, pad=0.45,
                           bboxprops=dict(boxstyle='round,pad=0.4', fc='white', ec='#b8c4d0', alpha=0.94))
            ab.set_figure(self.fig)
            return ab
        right = event.x + 14
        ab = make(right, 0)
        try:
            ext = ab.get_window_extent(self.canvas.get_renderer())
            w, h = ext.width, ext.height
        except Exception:
            w, h = 200, 60
        if near and top - h < 2:
            top = h + 2
            ab = make(right, 0)
        x_lo = 0 if near else max(bb.x0, 0)
        x_hi = self.fig.bbox.x1 if near else min(bb.x1, self.fig.bbox.x1)
        if right + w > x_hi:                        # no room on the right: put it on the left
            if event.x - 14 - w >= x_lo:
                ab = make(event.x - 14, 1)
            else:                                   # nor on the left: keep it inside the plot
                ab = make(max(x_hi - w - 4, 0), 0)
        return ab


class FilterCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(app_title())
        self.root.geometry("1400x800")
        self.root.resizable(True, True)
        self.design_path = None
        self.init_limit_state()
        
        # File menu: design save / recall and exports
        menubar = tk.Menu(root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Open Design...", accelerator="Ctrl+O", command=self.load_design)
        file_menu.add_command(label="Save Design", accelerator="Ctrl+S", command=self.save_design)
        file_menu.add_command(label="Save Design As...", command=lambda: self.save_design(save_as=True))
        file_menu.add_separator()
        file_menu.add_command(label="Export SPICE Netlist...", command=lambda: self.show_spice_netlist())
        file_menu.add_command(label="Limit Lines...", command=lambda: self.open_limit_window())
        file_menu.add_command(label="Export LTspice Schematic (.asc)...",
                              command=lambda: self.show_spice_netlist(fmt="asc"))
        file_menu.add_command(label="Export uSimmics Schematic (.sch)...",
                              command=lambda: self.show_spice_netlist(fmt="sch"))
        file_menu.add_command(label="Export Touchstone...", command=lambda: self.export_touchstone())
        file_menu.add_command(label="Element Voltages && Currents...",
                              command=lambda: self.open_stress_window())
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_close)
        menubar.add_cascade(label="File", menu=file_menu)
        view_menu = tk.Menu(menubar, tearoff=0)
        self.live_readout_var = tk.BooleanVar(value=True)
        def _live_toggle():
            LIVE_READOUT['on'] = bool(self.live_readout_var.get())
            for nm in ('live_main', 'mc_live', 'step_live', 'stress_live', 'smith_live', 'gd_live'):
                lr = getattr(self, nm, None)
                if lr is not None:
                    lr.clear()
        view_menu.add_checkbutton(label="Live plot readout (values under the mouse)",
                                  variable=self.live_readout_var, command=_live_toggle)
        menubar.add_cascade(label="View", menu=view_menu)
        root.config(menu=menubar)
        root.bind_all('<Control-o>', lambda e: self.load_design())
        root.bind_all('<Control-s>', lambda e: self.save_design())
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main container with two columns
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(0, weight=1)
        
        # Left panel for inputs and results
        left_panel = ttk.Frame(main_frame)
        left_panel.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        left_panel.columnconfigure(0, weight=1)
        left_panel.rowconfigure(5, weight=1)
        
        # Right side: tabs - frequency response plots and the time-domain (step) response
        self.main_tabs = ttk.Notebook(main_frame)
        self.main_tabs.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        right_panel = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(right_panel, text="  Frequency Response  ")
        self.sch_tab = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(self.sch_tab, text="  Schematic  ")
        self.step_tab = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(self.step_tab, text="  Step Response  ")
        self.smith_tab = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(self.smith_tab, text="  Smith Chart  ")
        self.gd_tab = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(self.gd_tab, text="  Group Delay  ")
        self.sp_tab = ttk.Frame(self.main_tabs, padding=(0, 5, 0, 0))
        self.main_tabs.add(self.sp_tab, text="  S-Parameter Table  ")
        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(1, weight=1)   # row 0 = plot settings bar, row 1 = plots
        
        # Title
        title_label = ttk.Label(left_panel, text="RF Filter LC Designer", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=(2, 4))
        
        # Info frame
        info_frame = ttk.LabelFrame(left_panel, text="Information", padding="5")
        info_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        info_frame.columnconfigure(0, weight=1)
        
        info_text = self.FILTER_INFO["Butterworth"]
        self.info_label = ttk.Label(info_frame, text=info_text, foreground='blue',
                                    font=('Arial', 8), wraplength=360, justify=tk.LEFT)
        self.info_label.grid(row=0, column=0, sticky=tk.W)
        
        # Prototype selection frame
        proto_frame = ttk.LabelFrame(left_panel, text="Prototype Selection", padding="5")
        proto_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)
        proto_frame.columnconfigure(1, weight=1)
        
        # Filter type
        ttk.Label(proto_frame, text="Filter Type:").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.filter_type = tk.StringVar(value="Butterworth")
        filter_combo = ttk.Combobox(proto_frame, textvariable=self.filter_type, 
                                    values=["Butterworth", "Chebyshev", "Bessel", "Gaussian",
                                            "Gaussian to 12 dB", "Legendre", "Inverse Chebyshev",
                                            "Cauer (Elliptic)", "Custom"],
                                    state='readonly', width=18)
        filter_combo.grid(row=0, column=1, sticky=tk.W, padx=5, pady=3)
        filter_combo.bind('<<ComboboxSelected>>', self.on_filter_type_change)
        
        # Filter order
        ttk.Label(proto_frame, text="Filter Order:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.filter_order = tk.StringVar(value="5")
        order_row = ttk.Frame(proto_frame)
        order_row.grid(row=1, column=1, sticky=tk.W, padx=5, pady=3)
        order_combo = ttk.Combobox(order_row, textvariable=self.filter_order,
                                   values=[str(k) for k in range(2, 13)],
                                   state='readonly', width=4)
        order_combo.pack(side=tk.LEFT)
        order_combo.bind('<<ComboboxSelected>>', self.on_order_change)
        # Even-order Chebyshev / Cauer: exact response with unequal load, or modified for equal terminations
        ttk.Label(order_row, text="Even:").pack(side=tk.LEFT, padx=(10, 3))
        self.even_mode_labels = {"unequal": "Unequal load (exact)",
                                 "equal": "Equal terminations (modified)"}
        self.even_mode_var = tk.StringVar(value="unequal")
        self.even_mode_label_var = tk.StringVar(value=self.even_mode_labels["unequal"])
        self.even_combo = ttk.Combobox(order_row, textvariable=self.even_mode_label_var,
                                       values=list(self.even_mode_labels.values()),
                                       state='disabled', width=24)
        self.even_combo.pack(side=tk.LEFT)
        self.even_combo.bind('<<ComboboxSelected>>', self.on_even_mode_change)
        self.even_mode_var.trace_add('write', lambda *a: self.even_mode_label_var.set(
            self.even_mode_labels.get(self.even_mode_var.get(), self.even_mode_labels["unequal"])))
        
        # Ripple (for Chebyshev)
        ttk.Label(proto_frame, text="Ripple (dB):").grid(row=2, column=0, sticky=tk.W, pady=3)
        ripple_row = ttk.Frame(proto_frame)
        ripple_row.grid(row=2, column=1, sticky=tk.W, padx=5, pady=3)
        self.ripple_var = tk.StringVar(value="0.5")
        self.ripple_entry = ttk.Entry(ripple_row, textvariable=self.ripple_var, width=7)
        self.ripple_entry.pack(side=tk.LEFT)
        self.ripple_entry.config(state='disabled')
        self.ripple_entry.bind('<Return>', lambda e: self.generate_prototype())
        
        # Stopband attenuation (for Cauer), on the same row
        ttk.Label(ripple_row, text="Stopband (dB):").pack(side=tk.LEFT, padx=(10, 3))
        self.stopband_var = tk.StringVar(value="50")
        self.stopband_entry = ttk.Entry(ripple_row, textvariable=self.stopband_var, width=7)
        self.stopband_entry.pack(side=tk.LEFT)
        self.stopband_entry.config(state='disabled')
        self.stopband_entry.bind('<Return>', lambda e: self.generate_prototype())
        
        # Generate button
        gen_row = ttk.Frame(proto_frame)
        gen_row.grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=5)
        ttk.Label(gen_row, text="Terminations:").pack(side=tk.LEFT)
        self.terms_labels = {"double": "Double (R at both ends)",
                             "src": "Single: R at source",
                             "load": "Single: R at load"}
        # (Double = the classic design; Single = resistor at one end only, the other end
        #  open / short (R at source) or an ideal source (R at load))
        self.terms_var = tk.StringVar(value="double")
        self.terms_label_var = tk.StringVar(value=self.terms_labels["double"])
        self.terms_combo = ttk.Combobox(gen_row, textvariable=self.terms_label_var,
                                        values=list(self.terms_labels.values()),
                                        state='readonly', width=18)
        self.terms_combo.pack(side=tk.LEFT, padx=(3, 6))
        self.terms_combo.bind('<<ComboboxSelected>>', self.on_terms_change)
        self.terms_var.trace_add('write', lambda *a: self.terms_label_var.set(
            self.terms_labels.get(self.terms_var.get(), self.terms_labels["double"])))
        gen_button = ttk.Button(gen_row, text="Generate", 
                               command=self.generate_prototype)
        gen_button.pack(side=tk.LEFT)
        
        # Input frame
        input_frame = ttk.LabelFrame(left_panel, text="Input Parameters", padding="5")
        input_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5)
        input_frame.columnconfigure(1, weight=1)
        
        # Impedance
        ttk.Label(input_frame, text="Impedance (Ω):").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.impedance_var = tk.StringVar(value="50")
        impedance_entry = ttk.Entry(input_frame, textvariable=self.impedance_var, width=17)
        impedance_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=3)
        
        # Cutoff Frequency
        ttk.Label(input_frame, text="Cutoff Freq (MHz):").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.cutoff_var = tk.StringVar(value="1000")
        self.cutoff_entry = ttk.Entry(input_frame, textvariable=self.cutoff_var, width=17)
        self.cutoff_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=3)
        
        # Center Frequency (for bandpass)
        ttk.Label(input_frame, text="Center Freq (MHz):").grid(row=2, column=0, sticky=tk.W, pady=3)
        self.center_freq_var = tk.StringVar(value="1000")
        self.center_freq_entry = ttk.Entry(input_frame, textvariable=self.center_freq_var, width=17)
        self.center_freq_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=5, pady=3)
        self.center_freq_entry.config(state='disabled')
        
        # Bandwidth (for bandpass)
        ttk.Label(input_frame, text="Bandwidth (MHz):").grid(row=3, column=0, sticky=tk.W, pady=3)
        self.bandwidth_var = tk.StringVar(value="200")
        self.bandwidth_entry = ttk.Entry(input_frame, textvariable=self.bandwidth_var, width=17)
        self.bandwidth_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=5, pady=3)
        self.bandwidth_entry.config(state='disabled')
        
        # Prototype Values
        ttk.Label(input_frame, text="Prototype (g):").grid(row=4, column=0, sticky=tk.W, pady=3)
        self.prototype_var = tk.StringVar(value="")
        self.prototype_entry = ttk.Entry(input_frame, textvariable=self.prototype_var, width=17)
        self.prototype_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), padx=5, pady=3)
        
        # Filter type selector
        filter_type_frame = ttk.Frame(input_frame)
        filter_type_frame.grid(row=5, column=0, columnspan=2, pady=(3, 2))
        
        ttk.Label(filter_type_frame, text="Analyze:").grid(row=0, column=0, rowspan=2, padx=5)
        self.analyze_type = tk.StringVar(value="Low-Pass")
        for i, val in enumerate(("Low-Pass", "High-Pass", "Band-Pass", "Band-Stop")):
            ttk.Radiobutton(filter_type_frame, text=val, variable=self.analyze_type, value=val,
                            command=self.on_analyze_type_change).grid(
                row=i // 2, column=1 + i % 2, sticky=tk.W, padx=(0, 8))
        
        # Topology selector (T = series elements at the ends, Pi = shunt elements at the ends)
        topology_frame = ttk.Frame(input_frame)
        topology_frame.grid(row=6, column=0, columnspan=2, pady=2)
        
        ttk.Label(topology_frame, text="Topology:").pack(side=tk.LEFT, padx=5)
        # Internal value (self.topology_var) <-> label shown in the list
        self.topology_labels = {"T": "T ladder (series first/last)",
                                "Pi": "Pi ladder (shunt first/last)",
                                "Nodal C": "Nodal capacitor coupled (BP)",
                                "Nodal L": "Nodal inductor coupled (BP)",
                                "Mesh C": "Mesh capacitor coupled (BP)"}
        self.topology_var = tk.StringVar(value="T")
        self.topology_label_var = tk.StringVar(value=self.topology_labels["T"])
        self.topology_combo = ttk.Combobox(topology_frame, textvariable=self.topology_label_var,
                                           state='readonly', width=28)
        self.topology_combo.pack(side=tk.LEFT)
        self.topology_combo.bind('<<ComboboxSelected>>', self.on_topology_combo)
        # keep the list in step if topology_var is changed from code
        self.topology_var.trace_add('write', lambda *a: self.topology_label_var.set(
            self.topology_labels.get(self.topology_var.get(), self.topology_var.get())))
        self.update_topology_choices()
        
        # Initialize with Butterworth values
        self.generate_prototype()
        
        # Plot settings bar (above the plots, one row)
        plot_set_frame = ttk.LabelFrame(right_panel, text="Plot & Analysis Settings", padding="5")
        plot_set_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Analysis frequency range (in the Input Parameters frame since rev66)
        range_frame = ttk.Frame(input_frame)
        range_frame.grid(row=7, column=0, columnspan=2, sticky=tk.W, pady=(4, 0))
        # Range: multiples of fc / f0 (auto_range_var True) or start / stop in MHz (False)
        ttk.Label(range_frame, text="Range:").pack(side=tk.LEFT, padx=(0, 2))
        self.auto_range_var = tk.BooleanVar(value=True)
        ttk.Radiobutton(range_frame, text="× fc", variable=self.auto_range_var, value=True,
                        command=self.on_auto_range_change).pack(side=tk.LEFT)
        ttk.Radiobutton(range_frame, text="MHz", variable=self.auto_range_var, value=False,
                        command=self.on_auto_range_change).pack(side=tk.LEFT, padx=(0, 4))
        self.start_freq_var = tk.StringVar(value="10")
        self.stop_freq_var = tk.StringVar(value="10000")
        self.mult_lo_var = tk.StringVar(value=f"{self.DEFAULT_MULT['lp'][0]:g}")
        self.mult_hi_var = tk.StringVar(value=f"{self.DEFAULT_MULT['lp'][1]:g}")
        self.range_start_label = ttk.Label(range_frame, text="Start")
        self.range_start_label.pack(side=tk.LEFT, padx=(2, 2))
        self.start_freq_entry = ttk.Entry(range_frame, textvariable=self.mult_lo_var, width=7)
        self.start_freq_entry.pack(side=tk.LEFT)
        ttk.Label(range_frame, text="Stop").pack(side=tk.LEFT, padx=(6, 2))
        self.stop_freq_entry = ttk.Entry(range_frame, textvariable=self.mult_hi_var, width=7)
        self.stop_freq_entry.pack(side=tk.LEFT)
        self.range_unit_label = ttk.Label(range_frame, text="× fc", width=5)
        self.range_unit_label.pack(side=tk.LEFT, padx=(3, 0))
        for entry in (self.start_freq_entry, self.stop_freq_entry):
            entry.bind('<Return>', self.on_plot_setting_change)
        
        # Sweep resolution: number of points, or a fixed step (MHz, linear spacing)
        sweep_frame = ttk.Frame(input_frame)
        sweep_frame.grid(row=8, column=0, columnspan=2, sticky=tk.W, pady=(3, 0))
        ttk.Label(sweep_frame, text="Sweep:").pack(side=tk.LEFT, padx=(0, 2))
        self.sweep_mode_var = tk.StringVar(value="points")
        ttk.Radiobutton(sweep_frame, text="Points", variable=self.sweep_mode_var, value="points",
                        command=self.on_sweep_mode_change).pack(side=tk.LEFT)
        ttk.Radiobutton(sweep_frame, text="Step (MHz)", variable=self.sweep_mode_var, value="step",
                        command=self.on_sweep_mode_change).pack(side=tk.LEFT, padx=(0, 4))
        self.sweep_points_var = tk.StringVar(value="1001")
        self.sweep_step_var = tk.StringVar(value="10")
        self.sweep_entry = ttk.Entry(sweep_frame, textvariable=self.sweep_points_var, width=8)
        self.sweep_entry.pack(side=tk.LEFT)
        self.sweep_entry.bind('<Return>', self.on_plot_setting_change)
        self.sweep_info = ttk.Label(sweep_frame, text="", foreground='gray')
        self.sweep_info.pack(side=tk.LEFT, padx=(6, 0))
        
        # X axis scale
        xscale_frame = ttk.Frame(plot_set_frame)
        xscale_frame.grid(row=0, column=0, sticky=tk.W)
        ttk.Label(xscale_frame, text="Freq axis (X):").pack(side=tk.LEFT, padx=5)
        self.xscale_var = tk.StringVar(value="Log")
        for val in ("Log", "Linear"):
            ttk.Radiobutton(xscale_frame, text=val, variable=self.xscale_var, value=val,
                            command=self.on_plot_setting_change).pack(side=tk.LEFT)
        
        # Curves to display (second row of the settings bar)
        show_frame = ttk.Frame(plot_set_frame)
        show_frame.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(show_frame, text="Show:").pack(side=tk.LEFT, padx=5)
        self.show_vars = {}
        for key, text, default in (('s21', 'S21', True), ('s21p', 'S21 phase', False),
                                   ('s11', 'S11', True), ('s11p', 'S11 phase', False),
                                   ('gd', 'Group delay', False), ('vswr', 'VSWR', False),
                                   ('exact', 'Exact overlay', True)):
            var = tk.BooleanVar(value=default)
            self.show_vars[key] = var
            ttk.Checkbutton(show_frame, text=text, variable=var,
                            command=self.on_plot_setting_change).pack(side=tk.LEFT, padx=4)
        self.show_vars['sch'] = tk.BooleanVar(value=False)    # schematic: own tab since rev60
        # Limit lines: show switch, editor and limit-set menu
        self.build_limit_controls(show_frame)
        
        # Input impedance curves (own row)
        zin_frame = ttk.Frame(plot_set_frame)
        zin_frame.grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(zin_frame, text="Input Z:").pack(side=tk.LEFT, padx=5)
        for key, text in (('zmag', '|Zin|'), ('zph', 'Zin phase'),
                          ('zre', 'Re(Zin)'), ('zim', 'Im(Zin)')):
            var = tk.BooleanVar(value=False)
            self.show_vars[key] = var
            ttk.Checkbutton(zin_frame, text=text, variable=var,
                            command=self.on_plot_setting_change).pack(side=tk.LEFT, padx=4)
        var = tk.BooleanVar(value=False)
        self.show_vars['smith'] = var
        ttk.Checkbutton(zin_frame, text="Smith chart (S11)", variable=var,
                        command=self.on_plot_setting_change).pack(side=tk.LEFT, padx=(12, 4))
        ttk.Label(zin_frame, text="(input, output terminated in the load)",
                  foreground='gray').pack(side=tk.LEFT, padx=8)
        
        # Component losses (used in the analysis only)
        loss_frame = ttk.Frame(plot_set_frame)
        loss_frame.grid(row=3, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(loss_frame, text="Losses:  Inductor Q").pack(side=tk.LEFT, padx=(5, 2))
        self.q_l_var = tk.StringVar(value="")
        q_l_entry = ttk.Entry(loss_frame, textvariable=self.q_l_var, width=7)
        q_l_entry.pack(side=tk.LEFT)
        ttk.Label(loss_frame, text="Capacitor Q").pack(side=tk.LEFT, padx=(10, 2))
        self.q_c_var = tk.StringVar(value="")
        q_c_entry = ttk.Entry(loss_frame, textvariable=self.q_c_var, width=7)
        q_c_entry.pack(side=tk.LEFT)
        for entry in (q_l_entry, q_c_entry):
            entry.bind('<Return>', self.on_plot_setting_change)
            entry.bind('<FocusOut>', self.on_plot_setting_change)
        ttk.Label(loss_frame, text="(blank = ideal; double-click a part to edit it)",
                  foreground='gray').pack(side=tk.LEFT, padx=8)
        ttk.Button(loss_frame, text="Clear part Qs",
                   command=self.clear_part_q).pack(side=tk.LEFT, padx=4)
        self.q_overrides = {}
        self.value_overrides = {}        # part name -> (kind, exact value typed by the user)
        
        # Plot markers (two rows)
        self.build_marker_rows(plot_set_frame, 4)
        
        # Y axis scale
        yscale_frame = ttk.Frame(plot_set_frame)
        yscale_frame.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        ttk.Label(yscale_frame, text="Magnitude (Y):").pack(side=tk.LEFT, padx=5)
        self.yscale_var = tk.StringVar(value="dB")
        for val in ("dB", "Linear"):
            ttk.Radiobutton(yscale_frame, text=val, variable=self.yscale_var, value=val,
                            command=self.on_plot_setting_change).pack(side=tk.LEFT)
        # manual dB/division and top level of the S21 / S11 panels
        self.db_scale = {'S21': {'div': None, 'top': None}, 'S11': {'div': None, 'top': None}}
        self.db_scale_win = None
        ttk.Button(yscale_frame, text="dB scale…", command=self.open_db_scale_window).pack(
            side=tk.LEFT, padx=(10, 2))
        self.db_scale_label = ttk.Label(yscale_frame, text="", foreground='gray')
        self.db_scale_label.pack(side=tk.LEFT)
        self.update_db_scale_label()
        
        self.on_auto_range_change()
        
        # Calculate and netlist buttons
        button_row = ttk.Frame(left_panel)
        button_row.grid(row=4, column=0, pady=3)
        # 3 + 2 grid of buttons keeps the left panel narrow
        calc_button = ttk.Button(button_row, text="Calculate & Analyze", 
                                command=lambda: self.calculate(), style='Accent.TButton')
        calc_button.grid(row=0, column=0, padx=4, pady=2, sticky=(tk.W, tk.E))
        ttk.Button(button_row, text="Tune...",
                   command=self.open_tune_window).grid(row=0, column=1, padx=4, pady=2, sticky=(tk.W, tk.E))
        ttk.Button(button_row, text="Monte Carlo...",
                   command=self.open_mc_window).grid(row=0, column=2, padx=4, pady=2, sticky=(tk.W, tk.E))
        ttk.Button(button_row, text="SPICE Export...",
                   command=self.show_spice_netlist).grid(row=1, column=0, padx=4, pady=2, sticky=(tk.W, tk.E))
        ttk.Button(button_row, text="Touchstone...",
                   command=self.export_touchstone).grid(row=1, column=1, padx=4, pady=2, sticky=(tk.W, tk.E))
        ttk.Button(button_row, text="Volts & Amps...",
                   command=self.open_stress_window).grid(row=1, column=2, padx=4, pady=2, sticky=(tk.W, tk.E))
        self.parts_var = tk.StringVar(value=PART_CHOICES[0])
        
        # Results frame
        results_frame = ttk.Frame(left_panel)
        results_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Component results table
        # Heading of the table with the part-value selector (values used for the analysis,
        # schematic and exports)
        table_head = ttk.Frame(results_frame)
        ttk.Label(table_head, text="Filter Components").pack(side=tk.LEFT)
        ttk.Label(table_head, text="   Parts:").pack(side=tk.LEFT)
        parts_combo = ttk.Combobox(table_head, textvariable=self.parts_var, values=PART_CHOICES,
                                   state='readonly', width=8)
        parts_combo.pack(side=tk.LEFT, padx=(3, 0))
        parts_combo.bind('<<ComboboxSelected>>',
                         lambda e: (self.update_value_columns(), self.on_plot_setting_change()))
        table_frame = ttk.LabelFrame(results_frame, labelwidget=table_head, padding="5")
        table_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Values of every part: exact and the nearest E24 / E48 / E96 values. The active column
        # (used for the analysis, schematic and exports) is marked ● - click a heading to choose it.
        self.results_tree = ttk.Treeview(table_frame, columns=self.VALUE_TABLE_COLS,
                                         show='headings', height=8)
        for col, w in (('Element', 38), ('Type', 44), ('exact', 84), ('E24', 66), ('E48', 66),
                       ('E96', 66), ('Q', 22)):
            self.results_tree.column(col, width=w, minwidth=w if col in ('Element', 'Type', 'Q') else 40,
                                     stretch=col not in ('Element', 'Type', 'Q'),
                                     anchor=tk.W if col in ('Element', 'Type') else tk.CENTER)
        self.results_tree.heading('Element', text='Part')
        self.results_tree.heading('Type', text='Type')
        self.results_tree.heading('Q', text='Q')
        for col in ('exact', 'E24', 'E48', 'E96'):
            self.results_tree.heading(col, command=lambda c=col: self.set_part_mode(c))
        self.update_value_columns()
        self.results_tree.bind('<Double-1>', self.on_table_double_click)
        self.results_tree.bind('<Button-3>', self.on_table_right_click)
        
        results_scroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=results_scroll.set)
        
        self.results_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure tag colors
        self.results_tree.tag_configure('oddrow', background='#E8F5E9')
        self.results_tree.tag_configure('evenrow', background='white')
        
        # Frequency response plot
        plot_frame = ttk.LabelFrame(right_panel, text="Frequency Response", padding="5")
        plot_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        plot_frame.columnconfigure(0, weight=1)
        plot_frame.rowconfigure(0, weight=1)
        plot_frame.rowconfigure(1, weight=0)
        plot_frame.rowconfigure(2, weight=0)
        
        # Create matplotlib figure
        self.fig = Figure(figsize=(8, 8), dpi=100)
        self.plot_axes = {}
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Add navigation toolbar
        toolbar_frame = ttk.Frame(plot_frame)
        toolbar_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        toolbar = NavigationToolbar2Tk(self.canvas, toolbar_frame)
        toolbar.update()
        self.main_toolbar = toolbar
        
        # Add cursor readout label
        self.cursor_label = ttk.Label(plot_frame, text="Hover over plot for cursor values", 
                                     relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 9))
        self.cursor_label.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        # Marker readout table (shown only while markers are set)
        self.build_marker_table(plot_frame, 2)
        
        # Connect mouse motion event
        self.canvas.mpl_connect('motion_notify_event', self.on_mouse_move)
        self.live_main = LiveReadout(self.canvas, lambda: list(getattr(self, 'cursor_axes', None) or [])
                                     + [getattr(self, 'ax_smith', None)], per_panel=True)
        # Markers: double-click adds one, drag moves it, right-click removes it
        self.canvas.mpl_connect('button_press_event', self.mk_press)
        self.canvas.mpl_connect('motion_notify_event', self.mk_motion)
        self.canvas.mpl_connect('button_release_event', self.mk_release)
        # Re-apply the layout whenever the plot area changes size (the first
        # layout is made before the window has its final size)
        self.canvas.mpl_connect('resize_event', self.on_canvas_resize)
        # Mouse wheel over the plots drives Tune mode (when the Tune window is open)
        self.canvas.mpl_connect('scroll_event', self.on_plot_scroll)
        
        # Tune-mode state
        self.tune_win = None
        self.tune_ratio = {}          # part name -> multiplier applied to its designed value
        self.tune_target = None       # part name being tuned
        self.tune_reference = None    # snapshot of the response used for the dashed overlay
        self.tune_pending = 0.0
        self.tune_after_id = None
        
        # Monte Carlo state
        self.init_monte_carlo_state()
        self.init_stress_state()
        
        # Step Response tab
        self.build_sch_tab(self.sch_tab)
        self.build_step_tab(self.step_tab)
        self.build_smith_tab(self.smith_tab)
        self.build_gd_tab(self.gd_tab)
        self.build_sp_tab(self.sp_tab)
        self.main_tabs.bind('<<NotebookTabChanged>>', self.on_main_tab_changed)
        
        # Store current data for cursor readout
        self.current_freq_data = None
        self.cursor_axes = []
        self.cursor_series = []
        
        # Empty panels until the first analysis
        self.show_placeholder()
        root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.startup_limits()
    
    @staticmethod
    def parse_q(text, what="Q"):
        """'' / 'inf' / '0' -> None (ideal); otherwise a positive number"""
        txt = text.strip().lower()
        if txt in ('', 'inf', '∞', 'ideal', '0'):
            return None
        q = float(txt)
        if q <= 0:
            raise ValueError(f"{what} must be a positive number (or blank for ideal)")
        return q
    
    def loss_summary(self, arms):
        """One-line description of the component Q used, for export headers"""
        ql = self.q_l_var.get().strip() or "ideal"
        qc = self.q_c_var.get().strip() or "ideal"
        txt = f"Component Q (constant-Q model): inductors {ql}, capacitors {qc}"
        indiv = [f"{lf['name']}={'ideal' if lf['q'] is None else format(lf['q'], 'g')}"
                 for arm in arms for lf in _leaves(arm['net']) if lf.get('q_individual')]
        if indiv:
            txt += "; individual: " + ", ".join(indiv)
        return txt
    
    def part_mode(self):
        """Part values for the analysis and all outputs: "exact", "E24", "E48" or "E96" """
        return PART_MODE_OF.get(self.parts_var.get(), "exact")
    
    VALUE_TABLE_COLS = ('Element', 'Type', 'exact', 'E24', 'E48', 'E96', 'Q')

    def fit_q_column(self):
        """Widen (or narrow) the Q column of the parts table to fit its widest entry, e.g. "150 *";
        the E-series columns give up the room."""
        try:
            import tkinter.font as tkfont
            font = tkfont.nametofont(ttk.Style().lookup('Treeview', 'font') or 'TkDefaultFont')
        except Exception:
            return
        texts = ['Q'] + [str(self.results_tree.set(iid, 'Q')) for iid in self.results_tree.get_children()]
        w = max(22, max(font.measure(s) for s in texts) + 12)
        self.results_tree.column('Q', width=w, minwidth=w)
    
    def update_value_columns(self):
        """Mark the active value column (● in its heading)"""
        mode = self.part_mode()
        for col in ('exact', 'E24', 'E48', 'E96'):
            name = 'Exact' if col == 'exact' else col
            self.results_tree.heading(col, text=f"● {name}" if col == mode else name)
    
    def set_part_mode(self, mode):
        """Click on a value-column heading: those values become the active ones"""
        if mode == self.part_mode():
            return
        self.parts_var.set(PART_LABEL_OF[mode])
        self.update_value_columns()
        self.on_plot_setting_change()
    
    # ---- manual editing of a part's exact value
    VALUE_COLS = ('exact', 'E24', 'E48', 'E96')
    
    def table_row_part(self, row):
        """(name, type text) of a table row, or None for the termination rows"""
        if not row:
            return None
        name, ptype = self.results_tree.item(row, 'values')[:2]
        if name in ('RL', 'RS', 'OUT', 'SRC'):
            return None
        return name, ptype
    
    def on_table_double_click(self, event):
        """Double-click a part: one dialog for its value and Q (cursor in the Q box when the
        Q cell was clicked)"""
        row = self.results_tree.identify_row(event.y)
        part = self.table_row_part(row)
        if part is None:
            return
        col = self.results_tree.identify_column(event.x)        # '#1' ...
        try:
            col_name = self.VALUE_TABLE_COLS[int(col[1:]) - 1]
        except (ValueError, IndexError):
            col_name = 'Q'
        if col_name in self.VALUE_COLS:
            self.edit_part_value(*part)
        else:
            self.edit_part_q(*part)
    
    def on_table_right_click(self, event):
        """Context menu: edit / restore the value, edit the Q, restore all values"""
        row = self.results_tree.identify_row(event.y)
        part = self.table_row_part(row)
        menu = tk.Menu(self.root, tearoff=False)
        if part is not None:
            self.results_tree.selection_set(row)
            name, ptype = part
            menu.add_command(label=f"Edit {name} (value and Q)…",
                             command=lambda: self.edit_part_value(name, ptype))
            menu.add_command(label=f"Restore calculated value of {name}",
                             state='normal' if name in self.value_overrides else 'disabled',
                             command=lambda: self.restore_part_value(name))
            menu.add_separator()
        menu.add_command(label="Restore all calculated values",
                         state='normal' if self.value_overrides else 'disabled',
                         command=self.restore_all_values)
        menu.add_command(label="Clear part Qs", state='normal' if self.q_overrides else 'disabled',
                         command=self.clear_part_q)
        menu.tk_popup(event.x_root, event.y_root)
    
    def edit_part_q(self, name, ptype):
        """Edit one part (the dialog has its value and its Q); cursor in the Q box"""
        self.edit_part(name, ptype, focus='q')
    
    def edit_part_value(self, name, ptype):
        """Edit one part (the dialog has its value and its Q); cursor in the value box"""
        self.edit_part(name, ptype, focus='value')
    
    def edit_part(self, name, ptype, focus='value'):
        """
        One dialog for a part's exact value and its Q (as in diplexer.py):
          Value - blank = the designed (calculated) value; 'Design value' clears the box.
          Q     - blank = the global inductor / capacitor Q; inf = ideal (lossless).
        """
        lf = getattr(self, 'current_leaves', {}).get(name)
        if lf is None:
            return
        unit = 'H' if lf['kind'] == 'L' else 'F'
        calc_txt = format_value(lf['calculated'], unit)
        prefix = calc_txt.split(' ')[1][:-1] if ' ' in calc_txt else ''
        kind_txt = (ptype.replace('Ser ', 'series ').replace('Sh ', 'shunt ')
                    .replace('Series ', 'series ').replace('Shunt ', 'shunt '))
        glob_txt = (self.q_l_var if lf['kind'] == 'L' else self.q_c_var).get().strip()
        glob_txt = f"currently {glob_txt}" if glob_txt and glob_txt.lower() not in ('inf', '∞', '0') \
            else "currently ideal"
        win = tk.Toplevel(self.root)
        win.title(f"Part {name}")
        win.transient(self.root)
        win.resizable(False, False)
        frm = ttk.Frame(win, padding=12)
        frm.grid(row=0, column=0)
        ttk.Label(frm, text=f"{name} ({kind_txt})", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=3, sticky=tk.W)
        hint = dict(foreground='gray', wraplength=330, justify=tk.LEFT)
        # value
        ttk.Label(frm, text="Value").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        ov = self.value_overrides.get(name)
        val_var = tk.StringVar(value=format_value(ov[1], unit) if ov and ov[0] == lf['kind'] else "")
        val_ent = ttk.Entry(frm, textvariable=val_var, width=16)
        val_ent.grid(row=1, column=1, sticky=tk.W, padx=(8, 8), pady=(10, 0))
        ttk.Button(frm, text="Design value", command=lambda: val_var.set("")).grid(
            row=1, column=2, sticky=tk.W, pady=(10, 0))
        examples = "1.25uH, 82nH, 0.33nH" if unit == 'H' else "330pF, 1.5nF, 0.47pF"
        ttk.Label(frm, text=(f"Blank = the designed value, {calc_txt}. Examples: {examples}; a bare "
                             f"number is {prefix}{unit}. With E-series parts active the nearest standard "
                             f"value to it is used."), **hint).grid(
            row=2, column=0, columnspan=3, sticky=tk.W, pady=(3, 0))
        # Q
        ttk.Label(frm, text="Q").grid(row=3, column=0, sticky=tk.W, pady=(12, 0))
        cq = self.q_overrides.get(name)
        q_var = tk.StringVar(value="" if cq is None else ("inf" if cq == math.inf else f"{cq:g}"))
        q_ent = ttk.Entry(frm, textvariable=q_var, width=16)
        q_ent.grid(row=3, column=1, sticky=tk.W, padx=(8, 8), pady=(12, 0))
        ttk.Label(frm, text=(f"Blank = the global {'inductor' if lf['kind'] == 'L' else 'capacitor'} Q "
                             f"({glob_txt}), inf = ideal (lossless). Q is used in the analysis only."),
                  **hint).grid(row=4, column=0, columnspan=3, sticky=tk.W, pady=(3, 0))
        msg = ttk.Label(frm, text="", foreground='#b00020', wraplength=330)
        msg.grid(row=5, column=0, columnspan=3, sticky=tk.W, pady=(6, 0))
        
        def ok(event=None):
            # value
            txt = val_var.get().strip()
            new_ov = None
            if txt:
                try:
                    v = parse_part_value(txt, unit, 10 ** {'f': -15, 'p': -12, 'n': -9, 'µ': -6,
                                                           'm': -3}.get(prefix, 0))
                except ValueError as exc:
                    msg.config(text=f"Value: {exc}")
                    val_ent.focus_set()
                    return
                if abs(v / lf['calculated'] - 1) > 1e-12:
                    new_ov = (lf['kind'], v)
            # Q
            qt = q_var.get().strip().lower()
            try:
                if qt == "":
                    new_q = None
                elif qt in ('inf', '∞', 'ideal', '0'):
                    new_q = math.inf
                else:
                    new_q = float(qt)
                    if new_q <= 0:
                        raise ValueError
            except ValueError:
                msg.config(text="Q must be a positive number, 'inf', or blank.")
                q_ent.focus_set()
                return
            win.destroy()
            changed = False
            if new_ov != self.value_overrides.get(name):
                if new_ov is None:
                    self.value_overrides.pop(name, None)
                else:
                    self.value_overrides[name] = new_ov
                self.tune_ratio.pop(name, None)      # the value is the new design value
                changed = True
            if new_q != self.q_overrides.get(name):
                if new_q is None:
                    self.q_overrides.pop(name, None)
                else:
                    self.q_overrides[name] = new_q
                changed = True
            if changed:
                self.calculate()
        
        bf = ttk.Frame(frm)
        bf.grid(row=6, column=0, columnspan=3, sticky=tk.E, pady=(10, 0))
        ttk.Button(bf, text="OK", command=ok).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="Cancel", command=win.destroy).pack(side=tk.LEFT, padx=2)
        for ent in (val_ent, q_ent):
            ent.bind('<Return>', ok)
        win.bind('<Escape>', lambda e: win.destroy())
        target = q_ent if focus == 'q' else val_ent
        target.focus_set()
        target.select_range(0, tk.END)
        win.update_idletasks()
        win.geometry(f"+{self.root.winfo_rootx() + 80}+{self.root.winfo_rooty() + 300}")
        win.grab_set()
        self.value_dialog = win
    
    def restore_part_value(self, name):
        if self.value_overrides.pop(name, None) is not None:
            self.tune_ratio.pop(name, None)
            self.calculate()
    
    def restore_all_values(self):
        if self.value_overrides:
            for name in self.value_overrides:
                self.tune_ratio.pop(name, None)
            self.value_overrides.clear()
            self.calculate()
    
    def edit_summary(self):
        """'Edited values: L1 = 12.5 nH, ...' for the export headers (empty when none)"""
        items = []
        for name, (kind, v) in sorted(self.value_overrides.items()):
            lf = getattr(self, 'current_leaves', {}).get(name)
            if lf is not None and lf['kind'] == kind:
                items.append(f"{name} = {format_value(v, 'H' if kind == 'L' else 'F')}")
        return ("Edited exact values: " + ", ".join(items)) if items else ""
    
    def clear_part_q(self):
        """Remove all individual Q settings"""
        self.q_overrides.clear()
        self.on_plot_setting_change()
    
    def build_axes(self, panels=('S21', 'S11'), show_schematic=True, smith=False):
        """
        Clear the figure and create one plot panel per entry in `panels`
        (sharing the frequency axis), an optional Smith chart beside them,
        and the schematic panel below.
        Returns (dict name -> axes, schematic axes or None); the Smith chart
        axes (or None) is stored in self.ax_smith.
        """
        self.fig.clear()
        self.ax_smith = None
        axes, ax_sch = {}, None
        n_plot = len(panels)
        has_block = bool(n_plot or smith)
        if not has_block and not show_schematic:
            return axes, ax_sch
        # Outer grid: [plot block, schematic]. The frequency panels sit in a nested
        # grid with their own small spacing; the Smith chart is a column to the right.
        outer_rows = (1 if has_block else 0) + (1 if show_schematic else 0)
        block_h = max(float(n_plot), 2.4 if smith else 0.0)
        ratios = ([block_h] if has_block else []) + ([1.6] if show_schematic else [])
        outer = self.fig.add_gridspec(outer_rows, 1, height_ratios=ratios)
        if has_block:
            if n_plot and smith:
                cols = outer[0].subgridspec(1, 2, width_ratios=[2.3, 1], wspace=0.12)
                freq_spec, smith_spec = cols[0], cols[1]
            else:
                freq_spec = outer[0] if n_plot else None
                smith_spec = outer[0] if smith else None
            if n_plot:
                inner = freq_spec.subgridspec(n_plot, 1, hspace=0.12)
                share = None
                for i, name in enumerate(panels):
                    ax = self.fig.add_subplot(inner[i], sharex=share)
                    share = share or ax
                    axes[name] = ax
            if smith:
                self.ax_smith = self.fig.add_subplot(smith_spec)
                draw_smith_grid(self.ax_smith)
        if show_schematic:
            ax_sch = self.fig.add_subplot(outer[outer_rows - 1])
            ax_sch.axis('off')
        return axes, ax_sch
    
    def update_topology_choices(self):
        """Ladder T/Pi always; coupled-resonator forms only for Band-Pass"""
        keys = ["T", "Pi"] + (list(COUPLED_TOPOLOGIES) if self.analyze_type.get() == "Band-Pass" else [])
        self.topology_combo['values'] = [self.topology_labels[k] for k in keys]
        if self.topology_var.get() not in keys:
            self.topology_var.set("T")
    
    def on_topology_combo(self, event=None):
        label = self.topology_label_var.get()
        for key, lab in self.topology_labels.items():
            if lab == label:
                self.topology_var.set(key)
    
    def on_analyze_type_change(self):
        """Enable/disable frequency inputs based on filter type"""
        # Coupled-resonator forms exist for band-pass only
        self.update_topology_choices()
        # range multipliers still at the other type's defaults follow the type
        band = self.analyze_type.get() in ("Band-Pass", "Band-Stop")
        try:
            cur = (float(self.mult_lo_var.get()), float(self.mult_hi_var.get()))
        except (ValueError, AttributeError):
            cur = None
        old, new = self.DEFAULT_MULT['lp' if band else 'band'], self.DEFAULT_MULT['band' if band else 'lp']
        if cur == old:
            self.mult_lo_var.set(f"{new[0]:g}")
            self.mult_hi_var.set(f"{new[1]:g}")
        if hasattr(self, 'range_unit_label'):
            self.update_range_widgets()
        if self.analyze_type.get() in ("Band-Pass", "Band-Stop"):
            self.cutoff_entry.config(state='disabled')
            self.center_freq_entry.config(state='normal')
            self.bandwidth_entry.config(state='normal')
        else:
            self.cutoff_entry.config(state='normal')
            self.center_freq_entry.config(state='disabled')
            self.bandwidth_entry.config(state='disabled')
    
    FILTER_INFO = {
        "Butterworth": "Maximally flat magnitude. Cutoff = 3 dB point.",
        "Chebyshev": "Equal-ripple passband. Cutoff = ripple-band edge. Even orders: unequal load "
                     "(exact) or equal terminations (modified response).",
        "Bessel": "Maximally flat group delay. Cutoff = 3 dB point.",
        "Gaussian": "Gaussian magnitude: smooth pulse response, little overshoot. "
                    "Cutoff = 3 dB point.",
        "Gaussian to 12 dB": "Gaussian down to 12 dB, then steeper. Orders 3-9. "
                             "Cutoff = 3 dB point.",
        "Cauer (Elliptic)": "Ripple in pass- and stopband, notches. Cutoff = ripple edge. (L, C) = "
                            "shunt trap. Even orders: type B (unequal load) or C (equal). Needs SciPy.",
        "Legendre": "Optimum L (Papoulis): steepest roll-off with a monotonic (ripple-free) "
                    "passband. Cutoff = 3 dB point.",
        "Inverse Chebyshev": "Flat passband, equal-ripple stopband with notches (min. attenuation = "
                             "Stopband). Cutoff = 3 dB point. (L, C) = trap / tank. Even orders: "
                             "highest notch moved to infinity.",
        "Custom": "Enter g-values separated by commas; (L, C) = trap (shunt position) or tank "
                  "(series position); add '| g(n+1)=x' for an unequal load.",
    }
    
    def on_filter_type_change(self, event=None):
        """Enable/disable ripple and stopband entries based on filter type"""
        ftype = self.filter_type.get()
        self.ripple_entry.config(state='normal' if ftype in ("Chebyshev", "Cauer (Elliptic)") else 'disabled')
        self.stopband_entry.config(state='normal' if ftype in ("Cauer (Elliptic)", "Inverse Chebyshev")
                                   else 'disabled')
        self.info_label.config(text=self.FILTER_INFO.get(ftype, ""))
        self.update_even_mode_state()
        
        if self.filter_type.get() != "Custom":
            self.generate_prototype()
    
    def update_even_mode_state(self):
        """The even-order termination choice applies to even-order Chebyshev and Cauer"""
        try:
            even = int(self.filter_order.get()) % 2 == 0
        except ValueError:
            even = False
        on = (even and self.filter_type.get() in ("Chebyshev", "Cauer (Elliptic)")
              and getattr(self, 'terms_var', None) is not None and self.terms_var.get() == "double")
        self.even_combo.config(state='readonly' if on else 'disabled')
    
    def on_terms_change(self, event=None):
        label = self.terms_label_var.get()
        for key, lab in self.terms_labels.items():
            if lab == label:
                self.terms_var.set(key)
        self.update_even_mode_state()
        if self.filter_type.get() != "Custom":
            self.generate_prototype()
        if getattr(self, 'current_freq_data', None) is not None:
            self.calculate()
    
    def on_even_mode_change(self, event=None):
        label = self.even_mode_label_var.get()
        for key, lab in self.even_mode_labels.items():
            if lab == label:
                self.even_mode_var.set(key)
        if self.filter_type.get() != "Custom":
            self.generate_prototype()
    
    def on_order_change(self, event=None):
        """Regenerate prototype values when order changes"""
        self.update_even_mode_state()
        if self.filter_type.get() != "Custom":
            self.generate_prototype()
    
    def generate_prototype(self):
        """Generate prototype values based on selected filter type and order"""
        try:
            filter_type = self.filter_type.get()
            
            if filter_type == "Custom":
                self.prototype_entry.config(state='normal')
                return
            
            order = int(self.filter_order.get())
            ripple = float(self.ripple_var.get())
            stopband = float(self.stopband_var.get())
            if self.terms_var.get() == "double":
                g_values, g_load = design_prototype(filter_type, order, ripple, stopband,
                                                    even_equal=self.even_mode_var.get() == "equal")
            else:
                g_values, g_load = design_single_prototype(filter_type, order, ripple, stopband), math.inf
            
            # Format values with 4 decimal places; Cauer traps shown as (L, C);
            # an unequal load is appended as ' | g(n+1)=...'
            self.prototype_var.set(format_prototype(g_values, g_load))
            self.prototype_entry.config(state='normal')
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate prototype values: {str(e)}")
    
    # ---- manual vertical scale of the dB panels (rev69)
    DB_DIVISIONS = 10
    DB_PER_DIV_CHOICES = ("Auto", "0.1", "0.2", "0.5", "1", "2", "3", "5", "10", "15", "20")
    
    def update_db_scale_label(self):
        parts = []
        for key in ('S21', 'S11'):
            sc = self.db_scale[key]
            if sc['div'] is not None or sc['top'] is not None:
                parts.append(f"{key} " + (f"{sc['div']:g} dB/div" if sc['div'] is not None else "auto")
                             + (f", top {sc['top']:g}" if sc['top'] is not None else ""))
        self.db_scale_label.config(text="(" + "; ".join(parts) + ")" if parts else "(auto)")
    
    def apply_db_scale(self, ax, key, data):
        """Applies the user's dB/div and top level to a dB panel (key 'S21' or 'S11');
        data = the traces used to place an automatic top"""
        sc = self.db_scale.get(key)
        if not sc or (sc['div'] is None and sc['top'] is None):
            return
        div, top = sc['div'], sc['top']
        if div is not None:
            if top is None:
                vals = np.concatenate([np.ravel(np.asarray(d, float)) for d in data]) if data else np.array([0.0])
                vals = vals[np.isfinite(vals)]
                mx = float(np.max(vals)) if vals.size else 0.0
                top = math.ceil(round(mx / div, 6)) * div
            ax.set_ylim(top - self.DB_DIVISIONS * div, top)
            from matplotlib.ticker import MultipleLocator
            try:
                h = ax.get_window_extent().height
            except Exception:
                h = 300
            label_every = 1 if h / self.DB_DIVISIONS >= 16 else (2 if h / self.DB_DIVISIONS >= 8 else 5)
            ax.yaxis.set_major_locator(MultipleLocator(div * label_every))
            ax.yaxis.set_minor_locator(MultipleLocator(div))
            ax.grid(True, which='minor', axis='y', alpha=0.3)
        else:
            lo, hi = ax.get_ylim()
            span = hi - lo
            ax.set_ylim(lo if lo < top else top - span, top)
    
    def open_db_scale_window(self):
        """Small window: dB/division and top level of the S21 and S11 panels"""
        if self.db_scale_win is not None:
            self.db_scale_win.lift()
            return
        win = tk.Toplevel(self.root)
        win.title("dB scale")
        win.resizable(False, False)
        try:
            win.geometry(f"+{max(self.root.winfo_pointerx() - 120, 0)}+{self.root.winfo_pointery() + 20}")
        except tk.TclError:
            pass
        win.transient(self.root)
        self.db_scale_win = win
        frm = ttk.Frame(win, padding=10)
        frm.grid(row=0, column=0)
        ttk.Label(frm, text="dB / div").grid(row=0, column=1, padx=4)
        ttk.Label(frm, text="Top (dB)").grid(row=0, column=2, padx=4)
        vars_ = {}
        for r, key in enumerate(('S21', 'S11'), start=1):
            sc = self.db_scale[key]
            ttk.Label(frm, text=key + ":").grid(row=r, column=0, sticky=tk.W, pady=3)
            dv = tk.StringVar(value="Auto" if sc['div'] is None else f"{sc['div']:g}")
            tv = tk.StringVar(value="" if sc['top'] is None else f"{sc['top']:g}")
            cb = ttk.Combobox(frm, textvariable=dv, values=self.DB_PER_DIV_CHOICES, width=7)
            cb.grid(row=r, column=1, padx=4)
            e = ttk.Entry(frm, textvariable=tv, width=8)
            e.grid(row=r, column=2, padx=4)
            vars_[key] = (dv, tv)
        msg = ttk.Label(frm, text="", foreground='#b00020')
        msg.grid(row=3, column=0, columnspan=3, sticky=tk.W)
        ttk.Label(frm, text=f"{self.DB_DIVISIONS} divisions per panel. Auto / blank = automatic.\n"
                            "Blank top with a dB/div: rounded up from the trace maximum.",
                  foreground='gray', justify=tk.LEFT).grid(row=4, column=0, columnspan=3, sticky=tk.W,
                                                           pady=(2, 6))
        
        def apply(event=None):
            new = {}
            for key, (dv, tv) in vars_.items():
                d, tp = dv.get().strip(), tv.get().strip()
                try:
                    div = None if d.lower() in ("", "auto") else float(d)
                    top = None if tp == "" else float(tp)
                except ValueError:
                    msg.config(text=f"{key}: dB/div and top must be numbers.")
                    return "break"
                if div is not None and not div > 0:
                    msg.config(text=f"{key}: dB/div must be greater than 0.")
                    return "break"
                new[key] = {'div': div, 'top': top}
            msg.config(text="")
            self.db_scale = new
            self.update_db_scale_label()
            self.on_plot_setting_change()
            if self.mc_win is not None:
                self.mc_redraw()
            return "break"
        
        def auto():
            for dv, tv in vars_.values():
                dv.set("Auto")
                tv.set("")
            apply()
        
        def close():
            self.db_scale_win = None
            win.destroy()
        btns = ttk.Frame(frm)
        btns.grid(row=5, column=0, columnspan=3, sticky=tk.E)
        ttk.Button(btns, text="Apply", command=apply).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="All auto", command=auto).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Close", command=close).pack(side=tk.LEFT, padx=2)
        win.bind('<Return>', apply)
        win.bind('<Escape>', lambda e: close())
        win.protocol("WM_DELETE_WINDOW", close)
    
    # default range multipliers (start, stop) x fc for low / high-pass, x f0 for band filters
    DEFAULT_MULT = {'lp': (0.01, 10.0), 'band': (0.1, 10.0)}
    MAX_SWEEP_POINTS = 200001
    
    def update_range_widgets(self):
        """The two range boxes show the multipliers (× fc / × f0) or the start / stop in MHz"""
        mult = bool(self.auto_range_var.get())
        band = self.analyze_type.get() in ("Band-Pass", "Band-Stop")
        self.start_freq_entry.config(state='normal',
                                     textvariable=self.mult_lo_var if mult else self.start_freq_var)
        self.stop_freq_entry.config(state='normal',
                                    textvariable=self.mult_hi_var if mult else self.stop_freq_var)
        self.range_unit_label.config(text=("× f0" if band else "× fc") if mult else "MHz")
    
    def on_auto_range_change(self):
        """Range given as multiples of fc / f0, or as start / stop frequencies"""
        self.update_range_widgets()
        self.on_plot_setting_change()
    
    def on_sweep_mode_change(self):
        """Sweep resolution given as a number of points, or as a frequency step"""
        step = self.sweep_mode_var.get() == "step"
        self.sweep_entry.config(textvariable=self.sweep_step_var if step else self.sweep_points_var)
        self.on_plot_setting_change()
    
    def sweep_frequencies(self, start, stop, x_log):
        """Analysis frequencies (Hz) between start and stop: the number of points (log or linear
        spacing as the frequency axis) or a fixed step (always linear)"""
        if self.sweep_mode_var.get() == "step":
            try:
                step = float(self.sweep_step_var.get()) * 1e6
            except ValueError:
                raise ValueError("Sweep step must be a number (MHz)")
            if not step > 0:
                raise ValueError("Sweep step must be greater than 0")
            n = int(math.floor((stop - start) / step + 1e-9)) + 1
            if n < 3:
                raise ValueError(f"Sweep step {step / 1e6:g} MHz is too large for the range "
                                 f"{start / 1e6:g} – {stop / 1e6:g} MHz (fewer than 3 points)")
            if n > self.MAX_SWEEP_POINTS:
                raise ValueError(f"Sweep step {step / 1e6:g} MHz gives {n} points; the limit is "
                                 f"{self.MAX_SWEEP_POINTS} - use a larger step")
            f = start + step * np.arange(n)
            if stop - f[-1] > 1e-6 * step:           # end exactly on Stop
                f = np.append(f, stop)
            self.sweep_info.config(text=f"= {f.size} points")
            return f, False
        try:
            n = int(float(self.sweep_points_var.get()))
        except ValueError:
            raise ValueError("Sweep points must be a whole number")
        if not 3 <= n <= self.MAX_SWEEP_POINTS:
            raise ValueError(f"Sweep points must be 3 – {self.MAX_SWEEP_POINTS}")
        if x_log:
            self.sweep_info.config(text="(log spacing)")
            return np.logspace(np.log10(start), np.log10(stop), n), True
        self.sweep_info.config(text=f"(step {(stop - start) / (n - 1) / 1e6:.4g} MHz)")
        return np.linspace(start, stop, n), False
    
    def on_plot_setting_change(self, event=None):
        """Redraw the plots with new settings if a filter has already been analyzed"""
        if getattr(self, 'current_freq_data', None) is not None:
            self.calculate()
        elif getattr(self, 'canvas', None) is not None:
            self.show_placeholder()
    
    PANEL_YLABEL = {'S21': 'S21 (dB)', 'S11': 'S11 (dB)', 'GD': 'Delay', 'VSWR': 'VSWR',
                    'ZMAG': '|Zin| (Ω)', 'ZRX': 'Zin R, X (Ω)'}
    
    def show_placeholder(self):
        """Empty panels, laid out the same way as after an analysis"""
        show = {k: v.get() for k, v in self.show_vars.items()}
        panels = [name for name, on in (
            ('S21', show['s21'] or show['s21p']), ('S11', show['s11'] or show['s11p']),
            ('GD', show['gd']), ('VSWR', show['vswr']),
            ('ZMAG', show['zmag'] or show['zph']), ('ZRX', show['zre'] or show['zim'])) if on]
        self.plot_axes, _ = self.build_axes(panels, False, show['smith'])
        self.cursor_axes = list(self.plot_axes.values())
        self.cursor_series = []
        if self.ax_smith is not None:
            self.ax_smith.set_title('S11 Smith Chart', fontsize=11, fontweight='bold')
        axes = list(self.plot_axes.values())
        for name, ax in self.plot_axes.items():
            ax.grid(True, alpha=0.3)
            ax.set_ylabel(self.PANEL_YLABEL[name], fontsize=10)
            ax.tick_params(labelleft=False)
        for ax in axes[:-1]:
            ax.tick_params(labelbottom=False)
        if axes:
            # frequency axis as it will appear (from the current Start/Stop and axis setting)
            try:
                f_lo, f_hi = float(self.start_freq_var.get()), float(self.stop_freq_var.get())
                log_x = self.xscale_var.get() == "Log"
                if f_hi > f_lo and (f_lo > 0 or not log_x):
                    axes[0].set_xscale('log' if log_x else 'linear')
                    axes[0].set_xlim(f_lo, f_hi)
            except ValueError:
                pass
            axes[0].set_title('Frequency Response', fontsize=11, fontweight='bold')
            axes[-1].set_xlabel('Frequency (MHz)', fontsize=10)
            axes[0].text(0.5, 0.5, "Click 'Calculate & Analyze' to analyze a design",
                         transform=axes[0].transAxes, ha='center', va='center',
                         fontsize=10, color='gray')
        if not axes and self.ax_smith is None:
            self.fig.text(0.5, 0.5, 'Nothing selected to display', ha='center', va='center')
        self.fig.tight_layout(h_pad=0.4)
        self.canvas.draw_idle()
    
    def on_canvas_resize(self, event=None):
        """Keep panels from overlapping when the plot area is resized"""
        try:
            self.fig.tight_layout(h_pad=0.4)
        except Exception:
            pass
        self.canvas.draw_idle()
    
    def get_plot_range(self, default_start_hz, default_stop_hz):
        """
        Return (start_hz, stop_hz) for the frequency sweep.
        Auto mode uses the defaults for the filter type and shows them in the
        entry boxes; manual mode reads and validates the user's values.
        """
        if self.auto_range_var.get():
            # the multipliers apply to fc (low / high-pass) or f0 (band filters)
            band = self.analyze_type.get() in ("Band-Pass", "Band-Stop")
            fref = (float(self.center_freq_var.get()) if band else float(self.cutoff_var.get())) * 1e6
            try:
                lo, hi = float(self.mult_lo_var.get()), float(self.mult_hi_var.get())
            except ValueError:
                raise ValueError("Range multipliers must be numbers (e.g. 0.01 and 10)")
            if not hi > lo:
                raise ValueError("The stop multiplier must be greater than the start multiplier")
            if lo < 0 or (lo <= 0 and self.xscale_var.get() == "Log"):
                raise ValueError("The start multiplier must be greater than 0" +
                                 (" for a log frequency axis" if lo == 0 else ""))
            start, stop = lo * fref, hi * fref
            for var, val in ((self.start_freq_var, start), (self.stop_freq_var, stop)):
                var.set(f"{val / 1e6:.6g}")
            return start, stop
        
        start = float(self.start_freq_var.get()) * 1e6
        stop = float(self.stop_freq_var.get()) * 1e6
        if stop <= start:
            raise ValueError("Stop frequency must be greater than start frequency")
        if self.xscale_var.get() == "Log" and start <= 0:
            raise ValueError("Start frequency must be greater than 0 for a log frequency axis")
        if start < 0:
            raise ValueError("Start frequency cannot be negative")
        return start, stop
    
    def calculate(self, fast=False):
        """
        Build the filter, analyze it and redraw everything.
        fast=True (used while tuning) keeps the existing plots and only updates the
        curve data and schematic labels, when the plot layout has not changed.
        """
        try:
            # Parse inputs
            impedance = float(self.impedance_var.get())
            cutoff_freq = float(self.cutoff_var.get())
            prototype_str = self.prototype_var.get()
            prototype_values, g_load = parse_prototype(prototype_str, with_load=True)
            single = None if self.terms_var.get() == "double" else self.terms_var.get()
            if single is None and g_load == math.inf:
                raise ValueError("This prototype is singly terminated (g(n+1) = inf). Choose a "
                                 "single termination, or generate a doubly terminated prototype.")
            if single is not None:
                if g_load not in (1.0, math.inf):
                    raise ValueError("A singly terminated design has no load g(n+1); remove the "
                                     "'| g(n+1)=...' part or use g(n+1)=inf.")
                g_load = math.inf
            g_build = 1.0 if single else g_load
            
            # Determine which filter to analyze
            analyze_type = self.analyze_type.get()
            topology = self.topology_var.get()
            
            is_band = analyze_type in ("Band-Pass", "Band-Stop")
            if is_band:
                center_freq = float(self.center_freq_var.get())
                bandwidth = float(self.bandwidth_var.get())
                
                # Calculate band-pass / band-stop filter
                results = calculate_filter_values(impedance, cutoff_freq, prototype_values,
                                                filter_response='band_pass' if analyze_type == "Band-Pass"
                                                else 'band_stop',
                                                center_freq_mhz=center_freq,
                                                bandwidth_mhz=bandwidth,
                                                topology=topology, g_load=g_build, single=single)
                arms = results['arms']
                components = results['components']
                filter_label = analyze_type
                
                # Set frequency range for band-pass / band-stop
                fc_hz = center_freq * 1e6
                freq_start = fc_hz * 0.1
                freq_end = fc_hz * 10
                
            elif analyze_type == "Low-Pass":
                results = calculate_filter_values(impedance, cutoff_freq, prototype_values,
                                                filter_response='low_pass',
                                                topology=topology, g_load=g_build, single=single)
                arms = results['arms']
                components = results['components']
                filter_label = "Low-Pass"
                
                fc_hz = cutoff_freq * 1e6
                freq_start = fc_hz * 0.01
                freq_end = fc_hz * 10
                
            else:  # High-Pass
                results = calculate_filter_values(impedance, cutoff_freq, prototype_values,
                                                filter_response='high_pass',
                                                topology=topology, g_load=g_build, single=single)
                arms = results['arms']
                components = results['components']
                filter_label = "High-Pass"
                
                fc_hz = cutoff_freq * 1e6
                freq_start = fc_hz * 0.01
                freq_end = fc_hz * 10
            
            # Clear previous results
            self.update_value_columns()
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            # Component Q for the analysis (global value or per-part override)
            q_l = self.parse_q(self.q_l_var.get(), "Inductor Q")
            q_c = self.parse_q(self.q_c_var.get(), "Capacitor Q")
            apply_component_q(arms, q_l, q_c, self.q_overrides)
            q_of = {lf['name']: lf for arm in arms for lf in _leaves(arm['net'])}
            
            # Tune mode: scale tuned parts from their designed (nominal) values.
            # Standard part values: round the (tuned) exact value to the selected E-series.
            parts_mode = self.part_mode()
            comp_of = {c['element']: c for c in components}
            for name, lf in q_of.items():
                lf['calculated'] = lf['value']
                ov = self.value_overrides.get(name)
                lf['edited'] = ov is not None and ov[0] == lf['kind']
                lf['nominal'] = ov[1] if lf['edited'] else lf['value']
                r = self.tune_ratio.get(name, 1.0)
                lf['highlight'] = (self.tune_win is not None and self.tune_mode.get() == "parts"
                                   and name == self.tune_target)
                unit = 'H' if lf['kind'] == 'L' else 'F'
                lf['exact'] = lf['nominal'] * r
                lf['exact_display'] = format_value(lf['exact'], unit)
                lf['series'] = None if parts_mode == "exact" else parts_mode
                lf['series_tag'] = (None if parts_mode == "exact"
                                    else f"±{SERIES_TOL_PCT[parts_mode]}%")
                if r != 1.0 or parts_mode != "exact" or lf['edited']:
                    lf['value'] = nearest_standard(lf['exact'], parts_mode)
                    lf['display'] = (format_value(lf['value'], unit) if parts_mode == "exact"
                                     else format_standard_value(lf['value'], unit))
                    comp_of[name]['value'] = lf['value']
                    comp_of[name]['display'] = ("~" if r != 1.0 else "") + lf['display']
            self.current_leaves = q_of
            self.current_parts = {name: (lf['kind'], lf['nominal'], lf['value']) for name, lf in q_of.items()}
            
            def q_text(name):
                lf = q_of[name]
                txt = "∞" if lf['q'] is None else f"{lf['q']:g}"
                return txt + " *" if lf['q_individual'] else txt
            
            # Display results: exact and E24 / E48 / E96 values ("~" = tuned part)
            for idx, component in enumerate(components):
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                lf = q_of[component['element']]
                unit = 'H' if lf['kind'] == 'L' else 'F'
                mark = "~" if abs(self.tune_ratio.get(component['element'], 1.0) - 1) > 1e-12 else ""
                vals = [mark + lf['exact_display'] + (" ✎" if lf['edited'] else "")]
                for ser in ('E24', 'E48', 'E96'):
                    vals.append(mark + format_standard_value(nearest_standard(lf['exact'], ser), unit))
                self.results_tree.insert('', tk.END, 
                                   values=(component['element'],
                                           component['type'].replace('Inductor', 'L').replace('Capacitor', 'C')
                                           .replace('Series', 'Ser').replace('Shunt', 'Sh'),
                                           *vals, q_text(component['element'])),
                                   tags=(tag,))
            self.fit_q_column()
            term = results['load_ohm']
            if isinstance(term, SingleTerm):
                if term.mode == 'src':
                    rows = [('RS', 'Source R', f"{term.r:.4g} Ω"),
                            ('OUT', 'Output', term.far)]
                else:
                    rows = [('SRC', 'Source', 'ideal V' if term.far == 'vsrc' else 'ideal I'),
                            ('RL', 'Load R', f"{term.r:.4g} Ω")]
                for r_ in rows:
                    self.results_tree.insert('', tk.END, values=r_ + ('', '', '', '—'), tags=('loadrow',))
            elif abs(term - impedance) > 1e-9 * impedance:
                self.results_tree.insert('', tk.END, values=(
                    'RL', 'Load R', f"{results['load_ohm']:.4g} Ω", '', '', '', '—'),
                    tags=('loadrow',))
            
            # Frequency sweep (user range or auto range)
            freq_start, freq_end = self.get_plot_range(freq_start, freq_end)
            x_log = self.xscale_var.get() == "Log"
            y_db = self.yscale_var.get() == "dB"
            frequencies, sweep_log = self.sweep_frequencies(freq_start, freq_end, x_log)
            n_points = frequencies.size
            # Avoid f = 0 exactly (series capacitor impedance is infinite there)
            frequencies[frequencies <= 0] = freq_end * 1e-9
            
            # Calculate S-parameters using ABCD matrices
            load_ohm = results['load_ohm']
            s_params = calculate_s_parameters(arms, impedance, frequencies, load_ohm)
            # Response with the exact values, for the dashed overlay when standard parts are used
            s_exact = None
            if parts_mode != "exact" and self.show_vars['exact'].get():
                used = {name: lf['value'] for name, lf in q_of.items()}
                for lf in q_of.values():
                    lf['value'] = lf['exact']
                s_exact = calculate_s_parameters(arms, impedance, frequencies, load_ohm)
                for name, lf in q_of.items():
                    lf['value'] = used[name]
            
            # Derived quantities
            show = {k: v.get() for k, v in self.show_vars.items()}
            freq_mhz = frequencies / 1e6
            s21_phase = np.degrees(np.angle(s_params['S21']))
            s11_phase = np.degrees(np.angle(s_params['S11']))
            mag11 = np.clip(s_params['S11_mag'], 0, 1 - 1e-9)
            vswr = (1 + mag11) / (1 - mag11)
            with np.errstate(all='ignore'):
                zin = s_params['Zin']
                # A lossless resonator hit exactly at a sweep point gives a numerically
                # infinite (open) or zero (short) impedance. Those points are reported in
                # the cursor readout but left out of the plotted curves and the autoscaling.
                z_open = ~np.isfinite(zin) | (np.abs(zin) > 1e6 * impedance)
                z_short = np.abs(zin) < 1e-6 * impedance
                zin = np.where(z_open, np.nan + 0j, zin)
                zin_mag = np.abs(zin)
                zin_ph = np.degrees(np.angle(zin))
                zin_re, zin_im = zin.real, zin.imag
                # cursor-readout copies: open circuit -> inf
                zin_mag_rd = np.where(z_open, np.inf, zin_mag)
                zin_re_rd = np.where(z_open, np.inf, zin_re)
                zin_im_rd = np.where(z_open, np.inf, zin_im)
                # plotted copies: log axis cannot show an exact short
                zin_mag_pl = np.where(z_short, np.nan, zin_mag)
            group_delay = (calculate_group_delay(arms, impedance, frequencies, Z_load=load_ohm)
                           if show['gd'] else None)
            
            if y_db:
                s21_plot, s11_plot = s_params['S21_db'], s_params['S11_db']
                s21_label, s11_label = ('T (dB)' if single else 'S21 (dB)'), 'S11 (dB)'
                ref_y, ref_label = -3, '-3 dB'
                y_limits = [-60, 5]
                mag_fmt = lambda v: f"{v:.2f} dB"
            else:
                s21_plot, s11_plot = s_params['S21_mag'], s_params['S11_mag']
                s21_label, s11_label = ('|T|' if single else '|S21|'), '|S11|'
                ref_y, ref_label = 1 / math.sqrt(2), '-3 dB (0.707)'
                y_limits = [0, 1.05]
                mag_fmt = lambda v: f"{v:.4f}"
            
            f_lo, f_hi = freq_start / 1e6, freq_end / 1e6
            
            # ---- fast path (Tune mode): update the existing curves in place ----
            gd_scale = getattr(self, 'live', {}).get('gd_scale', 1e-9)
            new_data = {'S21': s21_plot, 'S11': s11_plot, 'S21p': s21_phase, 'S11p': s11_phase,
                        'VSWR': vswr, 'ZMAG': zin_mag_pl, 'ZPH': zin_ph, 'ZRE': zin_re, 'ZIM': zin_im,
                        'GD': (group_delay / gd_scale) if group_delay is not None else None}
            signature = (tuple(sorted(show.items())), len(frequencies), float(frequencies[0]),
                         float(frequencies[-1]), y_db, x_log, tuple(sorted(q_of)))
            live = getattr(self, 'live', None)
            if fast and live is not None and live['sig'] == signature:
                for ln, key in live['lines']:
                    if key == 'SMITH':
                        ln.set_data(s_params['S11'].real, s_params['S11'].imag)
                    elif key in ('SMITH0', 'SMITH1', 'SMITHF'):
                        k = live['smith_idx'][key]
                        ln.set_data([s_params['S11'].real[k]], [s_params['S11'].imag[k]])
                    elif new_data.get(key) is not None:
                        ln.set_ydata(new_data[key])
                for key, ax in live['zin_axes'].items():
                    if key == 'ZMAG':
                        ax.set_ylim(*impedance_axis_limits([zin_mag_pl], impedance, log=True))
                    else:
                        shown = ([zin_re] if show['zre'] else []) + ([zin_im] if show['zim'] else [])
                        ax.set_ylim(*impedance_axis_limits(shown, impedance))
                rd = {'S21': s21_plot, 'S21∠': s21_phase, 'S11': s11_plot, 'S11∠': s11_phase,
                      'GD': new_data['GD'], 'VSWR': vswr, '|Zin|': zin_mag_rd, 'Zin∠': zin_ph,
                      'R': zin_re_rd, 'X': zin_im_rd}
                self.cursor_series = [(n, rd.get(n, d) if rd.get(n) is not None else d, f)
                                      for n, d, f in self.cursor_series]
                if self.ax_smith is not None:
                    self.smith_gamma = s_params['S11']
                    self.smith_zin = s_params['Zin']
                if self.ax_sch is not None:
                    annotate_notches(arms)
                    for name, (art, with_val) in getattr(self.ax_sch, 'leaf_texts', {}).items():
                        lf = q_of.get(name)
                        if lf is not None:
                            art.set_text(leaf_label(lf, with_val,
                                                    name in getattr(self.ax_sch, 'one_line', ())))
                    for i, art in getattr(self.ax_sch, 'arm_notch_texts', {}).items():
                        if i < len(arms):
                            art.set_text(arms[i].get('notch', ''))
                    if self._tab_visible(self.sch_tab):
                        self.sch_canvas.draw_idle()
                self.canvas.draw_idle()
                self.current_sparams = dict(getattr(self, 'current_sparams', {}) or {},
                                            freq=frequencies, s=s_params)
                self.step_set_source(arms=arms)
                self.aux_tabs_changed(delay=120)
                return
            live_lines = []
            
            def add_markers(ax, with_labels):
                """Frequency markers, drawn only when inside the plotted range"""
                def vline(x, **kw):
                    if f_lo <= x <= f_hi and (x > 0 or not x_log):
                        ax.axvline(x=x, **kw)
                if is_band:
                    vline(center_freq, color='g', linestyle='--', alpha=0.5,
                          label=f'f0 = {center_freq} MHz' if with_labels else None)
                    # Band edges: the transform is geometrically symmetric about f0,
                    # so f1 * f2 = f0^2 and f2 - f1 = BW
                    f_lo_edge = (-bandwidth + math.sqrt(bandwidth ** 2 + 4 * center_freq ** 2)) / 2
                    vline(f_lo_edge, color='orange', linestyle=':', alpha=0.5,
                          label='BW edges' if with_labels else None)
                    vline(f_lo_edge + bandwidth, color='orange', linestyle=':', alpha=0.5)
                else:
                    vline(cutoff_freq, color='g', linestyle='--', alpha=0.5,
                          label=f'fc = {cutoff_freq} MHz' if with_labels else None)
            
            def phase_axis(ax, data, color, label, key=None):
                ln, = ax.plot(freq_mhz, data, color=color, linewidth=1, linestyle='-')
                hover_tag(ln, label.split(' (')[0])
                if key:
                    live_lines.append((ln, key))
                ax.set_ylim(-190, 190)
                ax.set_yticks([-180, -90, 0, 90, 180] if len(panels) <= 2 else [-180, 0, 180])
                ax.set_ylabel(label, fontsize=10, color=color)
                ax.tick_params(axis='y', colors=color)
            
            # Panels: magnitude and phase of the same parameter share a panel
            # (phase on the right-hand axis when both are shown)
            panels = []
            if show['s21'] or show['s21p']:
                panels.append('S21')
            if show['s11'] or show['s11p']:
                panels.append('S11')
            if show['gd']:
                panels.append('GD')
            if show['vswr']:
                panels.append('VSWR')
            if show['zmag'] or show['zph']:
                panels.append('ZMAG')
            if show['zre'] or show['zim']:
                panels.append('ZRX')
            
            self.plot_axes, _ = self.build_axes(panels, False, show['smith'])
            self.cursor_axes = list(self.plot_axes.values())
            series = []        # (name, data, formatter) for the cursor readout
            
            for name, ax in self.plot_axes.items():
                ax.set_xscale('log' if x_log else 'linear')
                ax.set_xlim(f_lo if x_log or f_lo > 0 else 0, f_hi)
                ax.grid(True, which='both', alpha=0.3)
                add_markers(ax, with_labels=(ax is self.cursor_axes[0]))
                
                if name in ('S21', 'S11'):
                    mag_on = show['s21'] if name == 'S21' else show['s11']
                    ph_on = show['s21p'] if name == 'S21' else show['s11p']
                    mag = s21_plot if name == 'S21' else s11_plot
                    ph = s21_phase if name == 'S21' else s11_phase
                    mag_color = 'b' if name == 'S21' else 'r'
                    ph_color = 'tab:purple' if name == 'S21' else 'tab:olive'
                    if mag_on:
                        ref = self.tune_reference if (self.tune_win is not None and
                                                      self.tune_show_ref.get()) else None
                        if ref is not None:
                            key = ('S21' if name == 'S21' else 'S11') + ('_db' if y_db else '_mag')
                            hover_tag(ax.plot(ref['freq_mhz'], ref[key], color='gray', linestyle='--',
                                    linewidth=1, alpha=0.8, label='reference' if name == 'S21' or
                                    not show['s21'] else None)[0], f'{name} reference', mag_fmt)
                        if s_exact is not None:
                            ex = s_exact[name + ('_db' if y_db else '_mag')]
                            hover_tag(ax.plot(freq_mhz, ex, color=mag_color, linestyle='--', linewidth=1,
                                    alpha=0.55, label='exact values' if name == 'S21' or
                                    not show['s21'] else None)[0], f'{name} exact values', mag_fmt)
                        ln, = ax.plot(freq_mhz, mag, color=mag_color, linewidth=1)
                        hover_tag(ln, name, mag_fmt)
                        live_lines.append((ln, name))
                        if name == 'S21' and y_db:
                            # autoscale the bottom so stop-band lobes and notches stay visible
                            extra = []
                            if s_exact is not None:
                                extra.append(s_exact['S21_db'])
                            for line in self.plot_limits():
                                if line['plot'] == 'response' and line['target'] == 'S21':
                                    extra.append([p[1] for p in line['points']])
                            ax.set_ylim(db_axis_bottom(mag, *extra), y_limits[1])
                        else:
                            ax.set_ylim(y_limits)
                        if y_db:
                            self.apply_db_scale(ax, name, [mag] + ([s_exact[name + '_db']]
                                                                   if s_exact is not None else []))
                        ax.set_ylabel(s21_label if name == 'S21' else s11_label, fontsize=10,
                                      color=mag_color if ph_on else 'black')
                        if name == 'S21':
                            ax.axhline(y=ref_y, color='r', linestyle='--', alpha=0.5, label=ref_label)
                        series.append((name, mag, mag_fmt))
                    if ph_on:
                        pax = ax.twinx() if mag_on else ax
                        phase_axis(pax, ph, ph_color, f'∠{name} (°)', key=name + 'p')
                        if pax is not ax:
                            self.cursor_axes.append(pax)
                        series.append((f'{name}∠', ph, lambda v: f"{v:.1f}°"))
                
                elif name == 'GD':
                    finite = group_delay[np.isfinite(group_delay)]
                    passband = np.isfinite(group_delay) & (s_params['S21_db'] > -20)
                    ref = np.nanmax(group_delay[passband]) if passband.any() else \
                          (np.nanmax(np.abs(finite)) if finite.size else 1e-9)
                    scale, unit = _delay_unit(abs(ref) if ref else 1e-9)
                    gd = group_delay / scale
                    ln, = ax.plot(freq_mhz, gd, color='darkcyan', linewidth=1)
                    hover_tag(ln, 'Group delay')
                    live_lines.append((ln, 'GD'))
                    gd_scale = scale
                    if passband.any():
                        top = np.nanmax(gd[passband])
                        bottom = min(0.0, np.nanmin(gd[passband]))
                        ax.set_ylim(bottom * 1.25, top * 1.25 if top > 0 else 1)
                    ax.set_ylabel(f'Delay ({unit})', fontsize=10)
                    series.append(('GD', gd, lambda v, u=unit: f"{v:.4g} {u}"))
                
                elif name == 'VSWR':
                    ln, = ax.plot(freq_mhz, vswr, color='tab:brown', linewidth=1)
                    hover_tag(ln, 'VSWR', lambda v: f"{v:.3f}" if v < 1000 else "> 1000")
                    live_lines.append((ln, 'VSWR'))
                    ax.set_ylim(1, 6)
                    ax.set_ylabel('VSWR', fontsize=10)
                    series.append(('VSWR', vswr, lambda v: f"{v:.3f}" if v < 1000 else ">1000"))
                
                elif name == 'ZMAG':
                    ohm = lambda v: f"{v:.4g} Ω"
                    if show['zmag']:
                        ln, = ax.plot(freq_mhz, zin_mag_pl, color='tab:pink', linewidth=1)
                        hover_tag(ln, '|Zin|')
                        live_lines.append((ln, 'ZMAG'))
                        ax.set_yscale('log')
                        ax.set_ylim(*impedance_axis_limits([zin_mag_pl], impedance, log=True))
                        ax.axhline(impedance, color='gray', linestyle='--', alpha=0.6, linewidth=0.8)
                        ax.set_ylabel('|Zin| (Ω)', fontsize=10,
                                      color='tab:pink' if show['zph'] else 'black')
                        series.append(('|Zin|', zin_mag_rd, ohm))
                    if show['zph']:
                        pax = ax.twinx() if show['zmag'] else ax
                        ln, = pax.plot(freq_mhz, zin_ph, color='tab:gray', linewidth=1)
                        hover_tag(ln, '∠Zin')
                        live_lines.append((ln, 'ZPH'))
                        pax.set_ylim(-95, 95)
                        pax.set_yticks([-90, -45, 0, 45, 90] if len(panels) <= 2 else [-90, 0, 90])
                        pax.set_ylabel('∠Zin (°)', fontsize=10, color='tab:gray')
                        pax.tick_params(axis='y', colors='tab:gray')
                        if pax is not ax:
                            self.cursor_axes.append(pax)
                        series.append(('Zin∠', zin_ph, lambda v: f"{v:.1f}°"))
                
                elif name == 'ZRX':
                    ohm = lambda v, z=impedance: f"{(0.0 if abs(v) < 1e-9 * z else v):.4g} Ω"
                    if show['zre']:
                        ln, = ax.plot(freq_mhz, zin_re, color='darkgreen', linewidth=1, label='R')
                        hover_tag(ln, 'R (Zin)')
                        live_lines.append((ln, 'ZRE'))
                        series.append(('R', zin_re_rd, ohm))
                    if show['zim']:
                        ln, = ax.plot(freq_mhz, zin_im, color='darkorange', linewidth=1, label='X')
                        hover_tag(ln, 'X (Zin)')
                        live_lines.append((ln, 'ZIM'))
                        series.append(('X', zin_im_rd, ohm))
                    ax.axhline(impedance, color='gray', linestyle='--', alpha=0.6, linewidth=0.8)
                    ax.axhline(0, color='black', linewidth=0.6, alpha=0.6)
                    shown = ([zin_re] if show['zre'] else []) + ([zin_im] if show['zim'] else [])
                    ax.set_ylim(*impedance_axis_limits(shown, impedance))
                    ax.set_ylabel('Zin R, X (Ω)', fontsize=10)
                    if show['zre'] and show['zim']:
                        ax.legend(fontsize=7, loc='upper right', framealpha=0.85)
            
            if self.plot_axes:
                first = self.cursor_axes[0]
                first.set_title(f'{filter_label} Filter Frequency Response ({topology})'
                                + ('' if parts_mode == "exact" else f'  - {parts_mode} parts')
                                + ('  - singly terminated' if single else '')
                                + ('' if all(lf['q'] is None for lf in q_of.values()) else '  - with losses'),
                                fontsize=11, fontweight='bold')
                if first.get_legend_handles_labels()[0]:
                    place_legend(first, fontsize=7 if len(panels) > 2 else 8, framealpha=0.85)
                axes_list = list(self.plot_axes.values())
                for ax in axes_list[:-1]:
                    ax.tick_params(labelbottom=False)
                axes_list[-1].set_xlabel('Frequency (MHz)', fontsize=10)
            
            # Smith chart of S11
            self.smith_gamma = None
            if self.ax_smith is not None:
                sax = self.ax_smith
                g = s_params['S11']
                if self.tune_win is not None and self.tune_show_ref.get() and self.tune_reference is not None:
                    gr = self.tune_reference['S11']
                    sax.plot(gr.real, gr.imag, color='gray', linestyle='--', linewidth=1, alpha=0.8)
                ln, = sax.plot(g.real, g.imag, color='r', linewidth=1.2)
                live_lines.append((ln, 'SMITH'))
                ln, = sax.plot(g.real[0], g.imag[0], 'o', color='r', markersize=5,
                               label=f'start {freq_mhz[0]:.4g} MHz')
                live_lines.append((ln, 'SMITH0'))
                ln, = sax.plot(g.real[-1], g.imag[-1], 's', color='r', markersize=5,
                               markerfacecolor='white', label=f'stop {freq_mhz[-1]:.4g} MHz')
                live_lines.append((ln, 'SMITH1'))
                smith_idx = {'SMITH0': 0, 'SMITH1': len(g) - 1}
                f_mark = center_freq if is_band else cutoff_freq
                if freq_mhz[0] <= f_mark <= freq_mhz[-1]:
                    k = int(np.argmin(np.abs(freq_mhz - f_mark)))
                    ln, = sax.plot(g.real[k], g.imag[k], 'D', color='g', markersize=5,
                                   label=f"{'f0' if is_band else 'fc'} {f_mark:g} MHz")
                    live_lines.append((ln, 'SMITHF'))
                    smith_idx['SMITHF'] = k
                sax.legend(fontsize=7, loc='lower left', bbox_to_anchor=(-0.02, -0.08),
                           framealpha=0.85, handlelength=1.2)
                sax.set_title(f'S11 Smith Chart (Z0 = {impedance:g} Ω)', fontsize=10, fontweight='bold')
                self.smith_gamma = g
                self.smith_zin = s_params['Zin']
                self.smith_z0 = impedance
                sax._hover_provider = lambda x, y: smith_hover_spec(
                    [('S11', 'r', self.current_freq_data, self.smith_gamma, self.smith_z0)], x, y)
            
            # Plot markers (lines, dots, labels, Smith points and readout table)
            try:
                self.draw_plot_markers(arms, impedance, load_ohm, freq_mhz, s_params, y_db,
                                       gd_scale, show)
            except Exception as exc:            # markers must never stop the analysis
                self.marker_message(f"Marker error: {exc}", error=True)
            # Limit lines and their PASS / FAIL badge
            try:
                self.draw_main_limits(freq_mhz, s_params, group_delay, y_db, gd_scale, show,
                                      arms, impedance, load_ohm)
            except Exception as exc:
                self.marker_message(f"Limit line error: {exc}", error=True)
            
            # Store data for cursor readout
            self.current_freq_data = freq_mhz
            self.cursor_series = series
            
            # Remember the curves so Tune mode can update them in place
            self.live = {'sig': signature, 'lines': live_lines, 'gd_scale': gd_scale,
                         'smith_idx': smith_idx if self.ax_smith is not None else {},
                         'zin_axes': {k: self.plot_axes[k] for k in ('ZMAG', 'ZRX')
                                      if k in self.plot_axes and
                                      (k != 'ZMAG' or show['zmag'])}}
            
            # Schematic: drawn in its own tab (now, if it is showing; else when it is opened)
            self.sch_args = (arms, filter_label, topology, impedance, load_ohm)
            if self._tab_visible(self.sch_tab):
                self.sch_tab_update()
            else:
                self.sch_dirty = True
            if not self.plot_axes and self.ax_smith is None:
                self.fig.text(0.5, 0.5, 'Nothing selected to display', ha='center', va='center')
            
            self.fig.tight_layout(h_pad=0.4)
            self.canvas.draw()
            if self.tune_win is not None and self.tune_mode.get() == "parts":
                self.tune_status.config(text=self.tune_part_text())
            
            # Keep what is displayed, for the SPICE netlist export
            ftype = self.filter_type.get()
            order_txt = f" order {len(prototype_values)}"
            if is_band:
                freq_txt = f"f0 {center_freq:g} MHz, BW {bandwidth:g} MHz"
            else:
                freq_txt = f"fc {cutoff_freq:g} MHz"
            self.current_sparams = {
                'freq': frequencies,
                's': s_params,
                'z0': impedance,
                'z_load': None if single else load_ohm,
                # Touchstone: the network's own S-parameters (both ports referenced to Z0 for a
                # singly terminated design, whose plotted S21 is the transfer)
                's_net': calculate_s_parameters(arms, impedance, frequencies) if single else s_params,
                'comments': [f"{ftype}{order_txt} {filter_label} ({topology}), {freq_txt}",
                             "Prototype g: " + format_prototype(prototype_values, g_load),
                             self.loss_summary(arms),
                             "Part values: " + ("exact (calculated)" if parts_mode == "exact"
                                                else f"nearest {parts_mode} standard values")]
                            + ([self.tune_summary()] if self.tune_summary() else [])
                            + ([self.edit_summary()] if self.edit_summary() else [])
                            + ([f"Singly terminated design ({load_ohm.describe()}); this file holds "
                                f"the network S-parameters with both ports referenced to "
                                f"{impedance:g} ohm"] if single else []),
            }
            self.current_netlist_info = {
                'arms': arms,
                'impedance': impedance,
                'load_ohm': load_ohm,
                'title': f"{ftype}{order_txt} {filter_label} ({topology}), {freq_txt}, {impedance:g} ohm"
                         + ("" if parts_mode == "exact" else f", {parts_mode} parts")
                         + (", singly terminated" if single else "")
                         + (" - TUNED: " + self.tune_summary().split(': ', 1)[1] if self.tune_summary() else "")
                         + (" - EDITED: " + self.edit_summary().split(': ', 1)[1] if self.edit_summary() else ""),
                'sweep': {'start': freq_start, 'stop': freq_end, 'log': sweep_log, 'points': n_points},
                'q_ref': (center_freq if is_band else cutoff_freq) * 1e6,
                'file': "_".join("_".join("".join(ch if ch.isalnum() else " " for ch in s).split())
                         for s in (ftype, filter_label, topology, f"n{len(prototype_values)}")).lower() + ".cir",
            }
            # Frequency markers for the Monte Carlo plot and statistics (MHz)
            if is_band:
                f_lo_e = (-bandwidth + math.sqrt(bandwidth ** 2 + 4 * center_freq ** 2)) / 2
                self.mc_markers = {'lines': [('f0', center_freq), ('edge', f_lo_e),
                                             ('edge', f_lo_e + bandwidth)], 'fref': center_freq,
                                   'response': analyze_type, 'fc': center_freq,
                                   'f1': f_lo_e, 'f2': f_lo_e + bandwidth}
            else:
                self.mc_markers = {'lines': [('fc', cutoff_freq)], 'fref': cutoff_freq,
                                   'response': analyze_type, 'fc': cutoff_freq}
            if self.mc_win is not None:
                self.mc_design_changed()
            if self.lim_win is not None:
                self.lim_show_results()
            if self.stress_win is not None:
                self.stress_update()
            mk = self.mc_markers
            self.aux_tabs_changed()
            self.step_set_source(arms=arms, z0=impedance, z_load=load_ohm, response=analyze_type,
                                 fc=mk['fc'] * 1e6, f1=mk['f1'] * 1e6 if 'f1' in mk else None,
                                 f2=mk['f2'] * 1e6 if 'f2' in mk else None,
                                 title=self.current_netlist_info['title'], parts_mode=parts_mode)
            
        except ValueError as e:
            messagebox.showerror("Input Error", 
                               f"Please check the input values.\n\nError: {str(e)}")
        except Exception as e:
            messagebox.showerror("Calculation Error", 
                               f"An error occurred during calculation.\n\nError: {str(e)}")
    
    def export_touchstone(self):
        """Save the calculated S-parameters (current sweep) as a Touchstone .s2p file"""
        data = getattr(self, 'current_sparams', None)
        if data is None:
            messagebox.showinfo("Touchstone Export", "Click 'Calculate & Analyze' first.")
            return
        
        win = tk.Toplevel(self.root)
        win.title("Touchstone Export")
        win.resizable(False, False)
        frm = ttk.Frame(win, padding=10)
        frm.grid(row=0, column=0)
        
        f = data['freq']
        ttk.Label(frm, text=f"{len(f)} points, {f[0] / 1e6:g} to {f[-1] / 1e6:g} MHz "
                            f"(current plot sweep), Z0 = {data['z0']:g} ohm"
                            + (f", port 2 = {data['z_load']:.4g} ohm (Touchstone 2.0)"
                               if data.get('z_load') and abs(data['z_load'] - data['z0']) > 1e-9 * data['z0']
                               else "")).grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 8))
        
        ttk.Label(frm, text="Data format:").grid(row=1, column=0, sticky=tk.W, pady=3)
        fmt_var = tk.StringVar(value="DB")
        fmt_box = ttk.Frame(frm)
        fmt_box.grid(row=1, column=1, sticky=tk.W)
        for val, txt in (("DB", "dB / angle"), ("MA", "Mag / angle"), ("RI", "Real / imag")):
            ttk.Radiobutton(fmt_box, text=txt, variable=fmt_var, value=val).pack(side=tk.LEFT, padx=3)
        
        ttk.Label(frm, text="Frequency unit:").grid(row=2, column=0, sticky=tk.W, pady=3)
        unit_var = tk.StringVar(value="MHz")
        ttk.Combobox(frm, textvariable=unit_var, values=list(TOUCHSTONE_UNITS),
                     state='readonly', width=8).grid(row=2, column=1, sticky=tk.W, padx=3)
        
        def save():
            info = getattr(self, 'current_netlist_info', {})
            default = info.get('file', 'filter.cir').rsplit('.', 1)[0] + ".s2p"
            path = filedialog.asksaveasfilename(
                parent=win, title="Save Touchstone file", initialfile=default,
                defaultextension=".s2p",
                filetypes=[("Touchstone 2-port", "*.s2p"), ("All files", "*.*")])
            if not path:
                return
            text = generate_touchstone(data['freq'], data.get('s_net', data['s']), data['z0'],
                                       fmt_var.get(), unit_var.get(), data['comments'],
                                       z_load=data.get('z_load'))
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text)
            win.destroy()
        
        buttons = ttk.Frame(frm)
        buttons.grid(row=3, column=0, columnspan=2, sticky=tk.E, pady=(10, 0))
        ttk.Button(buttons, text="Save As...", command=save).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons, text="Cancel", command=win.destroy).pack(side=tk.LEFT, padx=5)
    
    # ------------------------------------------------------------------ Tune mode
    TUNE_STEPS = ("0.1", "0.2", "0.5", "1", "2", "5", "10")
    
    def tune_summary(self):
        tuned = [f"{n} x{r:.4g}" for n, r in sorted(self.tune_ratio.items()) if abs(r - 1) > 1e-12]
        return ("Tuned parts (multiplier on designed value): " + ", ".join(tuned)) if tuned else ""
    
    def tune_params(self):
        """Design parameters that can be tuned for the current filter"""
        ftype = self.filter_type.get()
        band = self.analyze_type.get() in ("Band-Pass", "Band-Stop")
        params = []
        if band:
            params += [('center', 'Center freq (MHz)', self.center_freq_var),
                       ('bw', 'Bandwidth (MHz)', self.bandwidth_var)]
        else:
            params += [('fc', 'Cutoff freq (MHz)', self.cutoff_var)]
        if ftype in ("Chebyshev", "Cauer (Elliptic)"):
            params += [('ripple', 'Passband ripple (dB)', self.ripple_var)]
        if ftype in ("Cauer (Elliptic)", "Inverse Chebyshev"):
            params += [('stop', 'Stopband atten (dB)', self.stopband_var)]
        params += [('z0', 'Impedance (Ω)', self.impedance_var)]
        return params
    
    def open_tune_window(self):
        """Open the Tune window (mouse wheel changes the selected part or parameter)"""
        if getattr(self, 'current_freq_data', None) is None:
            messagebox.showinfo("Tune", "Click 'Calculate & Analyze' first.")
            return
        if self.tune_win is not None:
            self.tune_win.lift()
            return
        # Freeze the frequency range so the plot does not jump while tuning
        if self.auto_range_var.get():
            self.auto_range_var.set(False)
            self.update_range_widgets()
        
        win = tk.Toplevel(self.root)
        win.title("Tune")
        win.geometry("+60+120")
        win.protocol("WM_DELETE_WINDOW", self.close_tune_window)
        self.tune_win = win
        frm = ttk.Frame(win, padding=8)
        frm.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        win.columnconfigure(0, weight=1)
        win.rowconfigure(0, weight=1)
        
        self.tune_mode = tk.StringVar(value="parts")
        mode_row = ttk.Frame(frm)
        mode_row.grid(row=0, column=0, sticky=tk.W)
        ttk.Label(mode_row, text="Tune:").pack(side=tk.LEFT)
        def mode_changed():
            self.refresh_tune_window()
            self.calculate()              # update the schematic highlight
        ttk.Radiobutton(mode_row, text="Part values", variable=self.tune_mode, value="parts",
                        command=mode_changed).pack(side=tk.LEFT, padx=6)
        ttk.Radiobutton(mode_row, text="Design parameters", variable=self.tune_mode, value="design",
                        command=mode_changed).pack(side=tk.LEFT, padx=6)
        
        # Parts list
        self.tune_parts_frame = ttk.Frame(frm)
        self.tune_parts_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=6)
        frm.rowconfigure(1, weight=1)
        frm.columnconfigure(0, weight=1)
        cols = ('Part', 'Designed', 'Tuned', 'Change')
        tree = ttk.Treeview(self.tune_parts_frame, columns=cols, show='headings', height=9,
                            selectmode='browse')
        for c, w in zip(cols, (55, 85, 85, 65)):
            tree.heading(c, text=c)
            tree.column(c, width=w, anchor=tk.CENTER)
        sb = ttk.Scrollbar(self.tune_parts_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        sb.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tune_parts_frame.columnconfigure(0, weight=1)
        tree.bind('<<TreeviewSelect>>', self.on_tune_part_select)
        self.tune_tree = tree
        btns = ttk.Frame(self.tune_parts_frame)
        btns.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(4, 0))
        ttk.Button(btns, text="Reset part", command=self.tune_reset_part).pack(side=tk.LEFT)
        ttk.Button(btns, text="Reset all parts", command=self.tune_reset_all).pack(side=tk.LEFT, padx=6)
        
        # Design parameters
        self.tune_design_frame = ttk.Frame(frm)
        self.tune_design_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N), pady=6)
        self.tune_param = tk.StringVar(value="")
        
        # Common controls
        common = ttk.Frame(frm)
        common.grid(row=2, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(common, text="Step per wheel notch / arrow key (%):").pack(side=tk.LEFT)
        self.tune_step = tk.StringVar(value="1")
        step_cb = ttk.Combobox(common, textvariable=self.tune_step, values=self.TUNE_STEPS,
                               state='readonly', width=5)
        step_cb.pack(side=tk.LEFT, padx=4)
        step_cb.bind('<<ComboboxSelected>>', lambda e: self.tune_win.focus_set())
        ref_row = ttk.Frame(frm)
        ref_row.grid(row=3, column=0, sticky=tk.W, pady=(4, 0))
        self.tune_show_ref = tk.BooleanVar(value=True)
        ttk.Checkbutton(ref_row, text="Show reference response (dashed)", variable=self.tune_show_ref,
                        command=self.calculate).pack(side=tk.LEFT)
        ttk.Button(ref_row, text="Set reference = current",
                   command=self.tune_set_reference).pack(side=tk.LEFT, padx=6)
        self.tune_status = ttk.Label(frm, text="", foreground='blue')
        self.tune_status.grid(row=4, column=0, sticky=tk.W, pady=(6, 0))
        ttk.Label(frm, text="Select a part or parameter, then turn the mouse wheel over the plots or "
                            "this window,\nor use the arrow keys (this window active): Up = increase, "
                            "Down = decrease,\nShift+Up/Down or Page Up/Down = 10 steps, Left/Right = "
                            "previous / next part.\nTuned values stay in the design (and exports) until "
                            "reset.",
                  foreground='gray', justify=tk.LEFT).grid(row=5, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Button(frm, text="Close", command=self.close_tune_window).grid(row=6, column=0, sticky=tk.E,
                                                                         pady=(6, 0))
        
        # Mouse wheel over this window (Windows/macOS: MouseWheel, Linux: Button-4/5)
        for widget in (win, tree):
            widget.bind('<MouseWheel>', self.on_tune_window_wheel)
            widget.bind('<Button-4>', lambda e: self.tune_scroll(+1) or 'break')
            widget.bind('<Button-5>', lambda e: self.tune_scroll(-1) or 'break')
        # Keyboard (no wheel needed): Up / Down = one step, Shift or Page Up / Down = 10 steps,
        # Left / Right = previous / next part or parameter
        for widget in (win, tree, step_cb):
            for seq, steps in (('<Up>', 1), ('<Down>', -1), ('<Shift-Up>', 10), ('<Shift-Down>', -10),
                               ('<Prior>', 10), ('<Next>', -10)):
                widget.bind(seq, lambda e, s=steps: self.tune_scroll(s) or 'break')
            widget.bind('<Left>', lambda e: self.tune_select_next(-1) or 'break')
            widget.bind('<Right>', lambda e: self.tune_select_next(+1) or 'break')
        win.focus_set()
        
        self.tune_set_reference(redraw=False)
        self.refresh_tune_window()
        self.calculate()
    
    def close_tune_window(self):
        if self.tune_win is not None:
            self.tune_win.destroy()
        self.tune_win = None
        self.calculate()
    
    def tune_set_reference(self, redraw=True):
        """Remember the current response as the dashed reference curve"""
        cur = getattr(self, 'current_sparams', None)
        if cur is None:
            return
        s = cur['s']
        self.tune_reference = {'freq_mhz': np.asarray(cur['freq']) / 1e6,
                               'S21_db': s['S21_db'].copy(), 'S11_db': s['S11_db'].copy(),
                               'S21_mag': s['S21_mag'].copy(), 'S11_mag': s['S11_mag'].copy(),
                               'S11': s['S11'].copy()}
        if redraw:
            self.calculate()
    
    def refresh_tune_window(self):
        """Update the Tune window lists and values"""
        if self.tune_win is None:
            return
        if self.tune_mode.get() == "parts":
            self.tune_design_frame.grid_remove()
            self.tune_parts_frame.grid()
            tree = self.tune_tree
            tree.delete(*tree.get_children())
            for name, (kind, nominal, value) in getattr(self, 'current_parts', {}).items():
                unit = 'H' if kind == 'L' else 'F'
                change = (value / nominal - 1) * 100
                tree.insert('', tk.END, iid=name, values=(
                    name, format_value(nominal, unit), format_value(value, unit),
                    f"{change:+.1f}%" if abs(change) > 1e-9 else "—"))
            if self.tune_target in getattr(self, 'current_parts', {}):
                tree.selection_set(self.tune_target)
                tree.see(self.tune_target)
            self.tune_status.config(text=self.tune_part_text())
        else:
            self.tune_parts_frame.grid_remove()
            self.tune_design_frame.grid()
            for w in self.tune_design_frame.winfo_children():
                w.destroy()
            params = self.tune_params()
            keys = [k for k, _, _ in params]
            if self.tune_param.get() not in keys:
                self.tune_param.set(keys[0])
            for i, (key, label, var) in enumerate(params):
                ttk.Radiobutton(self.tune_design_frame, text=label, variable=self.tune_param,
                                value=key, command=self.refresh_tune_window).grid(
                    row=i, column=0, sticky=tk.W, pady=1)
                ttk.Label(self.tune_design_frame, text=var.get(), width=12).grid(
                    row=i, column=1, sticky=tk.W, padx=8)
            self.tune_status.config(text="")
    
    def tune_select_next(self, d):
        """Arrow Left / Right in the Tune window: select the previous / next part (or parameter)"""
        if self.tune_win is None:
            return
        if self.tune_mode.get() == "parts":
            items = list(self.tune_tree.get_children())
            if not items:
                return
            i = items.index(self.tune_target) if self.tune_target in items else (-1 if d > 0 else 0)
            nxt = items[(i + d) % len(items)]
            self.tune_tree.selection_set(nxt)
            self.tune_tree.see(nxt)
            self.on_tune_part_select()
        else:
            keys = [k for k, _, _ in self.tune_params()]
            if not keys:
                return
            cur = self.tune_param.get()
            i = keys.index(cur) if cur in keys else 0
            self.tune_param.set(keys[(i + d) % len(keys)])
            self.refresh_tune_window()
    
    def tune_part_text(self):
        parts = getattr(self, 'current_parts', {})
        if self.tune_target not in parts:
            return "Select a part to tune."
        kind, nominal, value = parts[self.tune_target]
        unit = 'H' if kind == 'L' else 'F'
        return (f"{self.tune_target}: {format_value(nominal, unit)} -> {format_value(value, unit)} "
                f"({(value / nominal - 1) * 100:+.2f}%)")
    
    def on_tune_part_select(self, event=None):
        sel = self.tune_tree.selection()
        if sel and sel[0] != self.tune_target:
            self.tune_target = sel[0]
            self.calculate()          # redraw to highlight the part on the schematic
            self.tune_status.config(text=self.tune_part_text())
    
    def tune_reset_part(self):
        if self.tune_target in self.tune_ratio:
            del self.tune_ratio[self.tune_target]
            self.calculate()
            self.refresh_tune_window()
    
    def tune_reset_all(self):
        self.tune_ratio.clear()
        self.calculate()
        self.refresh_tune_window()
    
    def on_plot_scroll(self, event):
        """Mouse wheel over the plots"""
        if self.tune_win is not None:
            self.tune_scroll(event.step)
    
    def on_tune_window_wheel(self, event):
        self.tune_scroll(1 if event.delta > 0 else -1)
        return 'break'
    
    def tune_scroll(self, steps):
        """Accumulate wheel notches and apply them once the GUI is idle (keeps it responsive)"""
        self.tune_pending += steps
        if self.tune_after_id is None:
            self.tune_after_id = self.root.after(15, self.tune_apply)
    
    def tune_apply(self):
        self.tune_after_id = None
        steps, self.tune_pending = self.tune_pending, 0.0
        if not steps or self.tune_win is None:
            return
        factor = (1 + float(self.tune_step.get()) / 100.0) ** steps
        if self.tune_mode.get() == "parts":
            if self.tune_target not in getattr(self, 'current_parts', {}):
                self.tune_status.config(text="Select a part to tune.")
                return
            self.tune_ratio[self.tune_target] = self.tune_ratio.get(self.tune_target, 1.0) * factor
            self.calculate(fast=True)
        else:
            params = {k: var for k, _, var in self.tune_params()}
            key = self.tune_param.get()
            var = params.get(key)
            if var is None:
                return
            try:
                new = float(var.get()) * factor
            except ValueError:
                return
            if key == 'stop' and new <= float(self.ripple_var.get()) + 0.5:
                return
            var.set(f"{new:.6g}")
            if key in ('ripple', 'stop') and self.filter_type.get() != "Custom":
                self.generate_prototype()
            self.calculate(fast=True)
        self.refresh_tune_window()
        # When the wheel stops, do one full update (table, markers, scaling, exports)
        if getattr(self, 'tune_settle_id', None) is not None:
            self.root.after_cancel(self.tune_settle_id)
        self.tune_settle_id = self.root.after(350, self.tune_settle)
    
    def tune_settle(self):
        self.tune_settle_id = None
        if self.tune_win is not None:
            self.calculate()
            self.refresh_tune_window()
    
    # ------------------------------------------------------------ plot markers
    def build_marker_rows(self, parent, row):
        """Two rows in the settings bar: M1..M6 entries, and the level-marker helper"""
        strip = ttk.Frame(parent)
        strip.grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(strip, text="Markers:").pack(side=tk.LEFT, padx=(5, 4))
        self.marker_vars = [tk.StringVar() for _ in range(MAX_MARKERS)]
        for k, var in enumerate(self.marker_vars):
            tk.Label(strip, text=f"M{k + 1}", fg=MARKER_COLORS[k],
                     font=("TkDefaultFont", 9, "bold")).pack(side=tk.LEFT)
            ent = ttk.Entry(strip, textvariable=var, width=8)
            ent.pack(side=tk.LEFT, padx=(1, 6))
            ent.bind("<Return>", lambda e: (self.update_markers(), "break"))
            ent.bind("<FocusOut>", lambda e: self.update_markers())
        
        lvl = ttk.Frame(parent)
        lvl.grid(row=row + 1, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(lvl, text="Level markers:").pack(side=tk.LEFT, padx=(5, 4))
        self.level_trace_var = tk.StringVar(value="S21")
        ttk.Combobox(lvl, textvariable=self.level_trace_var, values=list(MARKER_TRACES),
                     state='readonly', width=5).pack(side=tk.LEFT)
        ttk.Label(lvl, text="at").pack(side=tk.LEFT, padx=4)
        self.level_db_var = tk.StringVar(value="-3")
        ent = ttk.Entry(lvl, textvariable=self.level_db_var, width=7)
        ent.pack(side=tk.LEFT)
        ent.bind("<Return>", lambda e: (self.add_level_markers(), "break"))
        ttk.Label(lvl, text="dB").pack(side=tk.LEFT, padx=(3, 0))
        ttk.Button(lvl, text="Add", width=5, command=self.add_level_markers).pack(side=tk.LEFT, padx=(6, 4))
        ttk.Button(lvl, text="M1 = fc/f0", command=self.marker_at_fc).pack(side=tk.LEFT, padx=(4, 4))
        ttk.Button(lvl, text="Clear", width=6, command=self.clear_markers).pack(side=tk.LEFT, padx=(0, 10))
        self.marker_msg = ttk.Label(lvl, foreground='gray',
                                    text=self.MARKER_HINT)
        self.marker_msg.pack(side=tk.LEFT)
        self._marker_items = []
        self._marker_spec_text = None
    
    MARKER_HINT = "Boxes take MHz or a level: S21=-3, S11=-20:2"
    
    def marker_message(self, text=None, error=False):
        self.marker_msg.config(text=text or self.MARKER_HINT,
                               foreground='#b00020' if error else ('#1a7f37' if text else 'gray'))
    
    def update_markers(self):
        """Redraw when the marker entries changed"""
        specs = tuple(v.get().strip() for v in self.marker_vars)
        if specs == self._marker_spec_text:
            return
        if getattr(self, 'current_freq_data', None) is not None:
            self.calculate()
        else:
            self._marker_spec_text = specs
    
    def clear_markers(self):
        for var in self.marker_vars:
            var.set("")
        self.marker_message()
        self.update_markers()
    
    def marker_at_fc(self):
        is_band = self.analyze_type.get() in ("Band-Pass", "Band-Stop")
        self.marker_vars[0].set((self.center_freq_var.get() if is_band else self.cutoff_var.get()).strip())
        self.update_markers()
    
    def add_level_markers(self):
        """Put a marker on every crossing of the chosen level, in the free slots"""
        info = getattr(self, 'current_netlist_info', None)
        cur = getattr(self, 'current_sparams', None)
        if info is None or cur is None:
            self.marker_message("Click 'Calculate & Analyze' first.", error=True)
            return
        name = self.level_trace_var.get()
        try:
            level = float(self.level_db_var.get())
        except ValueError:
            self.marker_message("The level must be a number in dB.", error=True)
            return
        hits = marker_level_crossings(info['arms'], info['impedance'], info['load_ohm'], name, level,
                                      np.asarray(cur['freq']) / 1e6, cur['s'][name])
        if not hits:
            self.marker_message(f"{name} does not cross {level:g} dB within the sweep.", error=True)
            return
        free = [k for k, v in enumerate(self.marker_vars) if not v.get().strip()]
        if not free:
            self.marker_message("All six markers are in use; clear one first.", error=True)
            return
        added = []
        for n, k in enumerate(free[:len(hits)], 1):
            self.marker_vars[k].set(f"{name}={level:g}" + (f":{n}" if len(hits) > 1 else ""))
            added.append(f"M{k + 1}")
        times = {1: "once", 2: "twice"}.get(len(hits), f"{len(hits)} times")
        msg = f"Added {', '.join(added)}: {name} crosses {level:g} dB {times}"
        if len(hits) > len(added):
            msg += f"; no free slot for the other {len(hits) - len(added)}"
        self.update_markers()
        self.marker_message(msg + ".")
    
    def build_marker_table(self, parent, row):
        cols = ("Marker", "Set by", "Freq (MHz)", "S21 (dB)", "∠S21 (°)", "S11 (dB)", "VSWR",
                "Zin (Ω)", "Delay")
        tree = ttk.Treeview(parent, columns=cols, show='headings', height=1)
        for c in cols:
            w = {"Marker": 62, "Set by": 120, "Freq (MHz)": 95, "Zin (Ω)": 130}.get(c, 75)
            tree.heading(c, text=c)
            tree.column(c, width=w, minwidth=40, anchor=tk.CENTER, stretch=c not in ("Marker",))
        for k, c in enumerate(MARKER_COLORS):
            tree.tag_configure(f"m{k}", foreground=c)
        tree.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=(2, 0))
        tree.grid_remove()
        tree.bind('<Double-1>', self.on_marker_table_double)
        self.marker_tree = tree
        self._mk_cell_edit = None
    
    def on_marker_table_double(self, event):
        """Double-click a marker's Freq (MHz) cell to type a new frequency in place
        (or its Set by cell to change what sets it, e.g. 1250 or S21=-3)"""
        tree = self.marker_tree
        iid = tree.identify_row(event.y)
        col = tree.identify_column(event.x)
        if not iid or not iid.startswith('mk') or col not in ('#2', '#3'):
            return
        k = int(iid[2:])
        self.edit_marker_cell(k, col)
        return "break"
    
    def edit_marker_cell(self, k, col='#3'):
        """In-place editor over a cell of marker k's row: '#3' = frequency, '#2' = set by"""
        tree = self.marker_tree
        iid = f"mk{k}"
        if not tree.exists(iid):
            return
        if self._mk_cell_edit is not None:
            try:
                self._mk_cell_edit.destroy()
            except tk.TclError:
                pass
        tree.see(iid)
        tree.update_idletasks()
        bbox = tree.bbox(iid, col)
        if not bbox:
            return
        x, y, w, h = bbox
        freq_mode = col == '#3'
        if freq_mode:
            cur = str(tree.set(iid, "Freq (MHz)")).strip()
            try:
                cur = f"{float(cur):.10g}"
            except ValueError:
                pass
        else:
            cur = self.marker_vars[k].get().strip()
        var = tk.StringVar(value=cur)
        ent = tk.Entry(tree, textvariable=var, justify=tk.CENTER, relief=tk.SOLID, bd=1,
                       fg=MARKER_COLORS[k % len(MARKER_COLORS)])
        ent.place(x=x, y=y, width=w, height=h)
        ent.select_range(0, tk.END)
        ent.icursor(tk.END)
        ent.focus_set()
        self._mk_cell_edit = ent
        done = {'v': False}
        
        def close():
            done['v'] = True
            self._mk_cell_edit = None
            try:
                ent.destroy()
            except tk.TclError:
                pass
        
        def commit(event=None):
            if done['v']:
                return "break"
            txt = var.get().strip()
            if txt == cur:
                close()
                return "break"
            if freq_mode:
                m = re.fullmatch(r'([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)\s*([kKmMgG]?)(?:[hH][zZ])?', txt)
                if not m:
                    self.marker_message(f"M{k + 1}: '{txt}' is not a frequency (MHz, or e.g. 1.2GHz).",
                                        error=True)
                    ent.focus_set()
                    return "break"
                f = float(m.group(1)) * {'': 1, 'k': 1e-3, 'K': 1e-3, 'm': 1, 'M': 1,
                                         'g': 1e3, 'G': 1e3}[m.group(2)]
                ctx = getattr(self, '_mk_ctx', None)
                fd = getattr(self, 'current_freq_data', None)
                lo, hi = (ctx['f_lo'], ctx['f_hi']) if ctx else \
                         ((fd[0], fd[-1]) if fd is not None else (0, float('inf')))
                if not (lo <= f <= hi):
                    self.marker_message(f"M{k + 1}: {f:.10g} MHz is outside the analysis range "
                                        f"{lo:.6g} – {hi:.6g} MHz.", error=True)
                    ent.focus_set()
                    return "break"
                close()
                self.marker_vars[k].set(f"{f:.10g}")
                self.marker_message(f"M{k + 1} set to {f:.10g} MHz.")
            else:
                close()
                self.marker_vars[k].set(txt)
                self.marker_message(f"M{k + 1} set by {txt}." if txt else f"M{k + 1} removed.")
            self.update_markers()
            return "break"
        
        def cancel(event=None):
            if not done['v']:
                close()
            return "break"
        ent.bind('<Return>', commit)
        ent.bind('<KP_Enter>', commit)
        ent.bind('<Escape>', cancel)
        ent.bind('<FocusOut>', lambda e: cancel())
    
    def draw_plot_markers(self, arms, impedance, load_ohm, freq_mhz, s_params, y_db, gd_scale, show):
        """Marker lines, labels, dots on every displayed curve, Smith-chart points and the
        readout table. Called by calculate() after the curves are drawn. The artists of each
        marker are kept so a marker can be dragged with the mouse (see mk_press)."""
        texts = [v.get() for v in self.marker_vars]
        self._marker_spec_text = tuple(t.strip() for t in texts)
        self._marker_items = []
        self._mk_art = {}
        tree = self.marker_tree
        tree.delete(*tree.get_children())
        if not any(t.strip() for t in texts):
            tree.grid_remove()
            return
        try:
            items = resolve_marker_specs(texts, arms, impedance, load_ohm, freq_mhz, s_params)
        except ValueError as exc:
            self.marker_message(str(exc), error=True)
            tree.grid_remove()
            return
        if str(self.marker_msg.cget('foreground')) == '#b00020':
            self.marker_message()
        items = [it for it in items if it is not None]
        self._marker_items = items
        f_lo, f_hi = freq_mhz[0], freq_mhz[-1]
        to_db = lambda z: 20 * math.log10(max(abs(z), 1e-300))
        mag = (lambda z: to_db(z)) if y_db else (lambda z: abs(z))
        level_y = (lambda L: L) if y_db else (lambda L: 10 ** (L / 20))
        first_ax = self.cursor_axes[0] if self.plot_axes else None
        
        def readings(fm):
            s = s_at(arms, impedance, fm, load_ohm)
            gd = calculate_group_delay(arms, impedance, np.array([fm * 1e6]), Z_load=load_ohm)[0]
            g11 = abs(s['S11'])
            vswr = float('inf') if g11 >= 1 - 1e-12 else (1 + g11) / (1 - g11)
            return s, gd, vswr
        
        def ys_for(name, s, gd, vswr):
            """Marker dot heights on one panel (same choice of curve as the plot)"""
            pts = []
            if name == 'S21':
                pts.append(mag(s['S21']) if show['s21'] else math.degrees(np.angle(s['S21'])))
            elif name == 'S11':
                pts.append(mag(s['S11']) if show['s11'] else math.degrees(np.angle(s['S11'])))
            elif name == 'GD' and np.isfinite(gd):
                pts.append(gd / gd_scale)
            elif name == 'VSWR' and np.isfinite(vswr):
                pts.append(vswr)
            elif name == 'ZMAG' and np.isfinite(s['Zin']):
                pts.append(abs(s['Zin']) if show['zmag'] else math.degrees(np.angle(s['Zin'])))
            elif name == 'ZRX' and np.isfinite(s['Zin']):
                if show['zre']:
                    pts.append(s['Zin'].real)
                if show['zim']:
                    pts.append(s['Zin'].imag)
            return pts
        
        def row_values(it, fm, s, gd, vswr):
            inside = f_lo <= fm <= f_hi
            dscale, dunit = _delay_unit(abs(gd) if np.isfinite(gd) and gd else 1e-9)
            return (it['label'], it['desc'], f"{fm:.4f}" + ("" if inside else " *"),
                    db_text(s['S21']), f"{math.degrees(np.angle(s['S21'])):.1f}",
                    db_text(s['S11']), (f"{vswr:.3f}" if vswr < 1e4 else f"{vswr:.4g}")
                    if np.isfinite(vswr) else "∞",
                    zin_text(s['Zin']),
                    f"{gd / dscale:.4g} {dunit}" if np.isfinite(gd) else "—")
        
        self._mk_ctx = {'readings': readings, 'ys_for': ys_for, 'row_values': row_values,
                        'f_lo': f_lo, 'f_hi': f_hi}
        rows, placed = [], []
        for it in items:
            col, label = it['colour'], it['label']
            fm = it['f']
            if fm is None:
                rows.append(((label, it['desc'], it['note'], "", "", "", "", "", ""), it['k']))
                continue
            s, gd, vswr = readings(fm)
            inside = f_lo <= fm <= f_hi
            spec = it['spec']
            art = {'vl': [], 'dots': [], 'lab': None, 'smith': [], 'item': it}
            # level line on the matching panel
            if spec['kind'] == 'level' and spec['key'] in self.plot_axes:
                show_mag = show['s21'] if spec['key'] == 'S21' else show['s11']
                if show_mag:
                    art['level'] = self.plot_axes[spec['key']].axhline(
                        level_y(spec['level']), color=col, linestyle=':', linewidth=1.0, zorder=1)
            if inside:
                for name, ax in self.plot_axes.items():
                    art['vl'].append(ax.axvline(fm, color=col, linestyle=':', linewidth=1.2, zorder=1))
                    for j, y in enumerate(ys_for(name, s, gd, vswr)):
                        # plot on the axes that holds the curve (phase-only panels are the base axes)
                        dot, = ax.plot(fm, y, 'o', ms=6, mfc='white', mec=col, mew=1.6, zorder=8)
                        art['dots'].append((name, j, dot))
                if first_ax is not None:
                    # stagger labels that would overlap a neighbour (axes-fraction distance)
                    xf = first_ax.transAxes.inverted().transform(first_ax.transData.transform((fm, 0)))[0]
                    row = 0
                    while any(r == row and abs(xf - x0) < 0.045 for x0, r in placed):
                        row += 1
                    placed.append((xf, row))
                    # labels sit just above the top panel (between it and the title)
                    art['lab'] = first_ax.annotate(
                        label, (fm, 1.0), xycoords=("data", "axes fraction"),
                        xytext=(0, 2 + 14 * row), textcoords="offset points",
                        ha="center", va="bottom", annotation_clip=False,
                        fontsize=8, fontweight="bold", color=col, zorder=7,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=col, lw=0.8))
            if self.ax_smith is not None:
                g = s['S11']
                dot, = self.ax_smith.plot(g.real, g.imag, 'o', ms=6, mfc='white', mec=col, mew=1.6,
                                          zorder=6)
                txt = self.ax_smith.annotate(label, (g.real, g.imag), xytext=(5, 4),
                                             textcoords="offset points", fontsize=7,
                                             fontweight='bold', color=col, zorder=7)
                art['smith'] = [dot, txt]
            self._mk_art[it['k']] = art
            rows.append((row_values(it, fm, s, gd, vswr), it['k']))
        if placed and first_ax is not None:       # make room for the label rows under the title
            first_ax.set_title(first_ax.get_title(), fontsize=11, fontweight='bold',
                               pad=6 + 14 * (1 + max(r for _, r in placed)))
        rows.sort(key=lambda r: r[1])
        for vals, k in rows:
            tree.insert('', tk.END, iid=f"mk{k}", values=vals, tags=(f"m{k}",))
        tree.configure(height=len(rows))
        tree.grid()
    
    # ---- dragging markers with the mouse (main plot)
    MK_GRAB_PX = 6                      # how close (pixels) to a marker line a click grabs it
    
    def mk_plot_axes_at(self, event):
        """The frequency-response panel under the mouse (None over the Smith chart / schematic)"""
        if event.x is None or event.y is None:
            return None
        for ax in self.plot_axes.values():
            if ax.bbox.contains(event.x, event.y):
                return ax
        return None
    
    def mk_freq_at(self, ax, event):
        """Frequency (MHz) under the mouse, kept inside the sweep"""
        f = ax.transData.inverted().transform((event.x, event.y))[0]
        ctx = getattr(self, '_mk_ctx', None)
        if ctx:
            f = min(max(f, ctx['f_lo']), ctx['f_hi'])
        return float(f)
    
    def mk_hit(self, event):
        """Marker slot whose line is within MK_GRAB_PX of the mouse (nearest), or None"""
        ax = self.mk_plot_axes_at(event)
        if ax is None:
            return None
        best = None
        for k, art in getattr(self, '_mk_art', {}).items():
            fm = art['item'].get('f')
            if fm is None or not art['vl']:
                continue
            x = ax.transData.transform((fm, 0))[0]
            d = abs(x - event.x)
            if d <= self.MK_GRAB_PX and (best is None or d < best[0]):
                best = (d, k)
        return None if best is None else best[1]
    
    def mk_toolbar_busy(self, toolbar):
        """True while the plot toolbar's pan or zoom tool is active"""
        try:
            return toolbar is not None and toolbar.mode not in ("", None)
        except Exception:
            return False
    
    @staticmethod
    def mk_round(f, f_lo, f_hi):
        """Rounds a dragged frequency to a resolution that suits the sweep span"""
        span = max(f_hi - f_lo, 1e-9)
        step = 10 ** math.floor(math.log10(span / 2000))
        return round(round(f / step) * step, 10)
    
    def mk_press(self, event):
        if self.mk_toolbar_busy(getattr(self, 'main_toolbar', None)) or event.inaxes is None:
            return
        ax = self.mk_plot_axes_at(event)
        if ax is None:
            return
        k = self.mk_hit(event)
        if event.button == 3 and k is not None:            # right-click: remove the marker
            self.marker_vars[k].set("")
            self.marker_message(f"M{k + 1} removed.")
            self.update_markers()
            return
        if event.button != 1:
            return
        if event.dblclick and k is None:                    # double-click: new marker here
            free = [j for j, v in enumerate(self.marker_vars) if not v.get().strip()]
            if not free:
                self.marker_message("All six markers are in use; clear one first.", error=True)
                return
            ctx = getattr(self, '_mk_ctx', None)
            f = self.mk_freq_at(ax, event)
            if ctx:
                f = self.mk_round(f, ctx['f_lo'], ctx['f_hi'])
            self.marker_vars[free[0]].set(f"{f:.10g}")
            self.marker_message(f"M{free[0] + 1} added at {f:.10g} MHz (drag it to move it).")
            self.update_markers()
            return
        if k is not None:
            self._mk_drag = {'k': k, 'ax': ax, 'f': self._mk_art[k]['item']['f'], 'moved': False}
            self.canvas.get_tk_widget().config(cursor='sb_h_double_arrow')
    
    def mk_motion(self, event):
        drag = getattr(self, '_mk_drag', None)
        if drag is None:
            # hover feedback: a double arrow over a marker line
            if not self.mk_toolbar_busy(getattr(self, 'main_toolbar', None)):
                want = 'sb_h_double_arrow' if self.mk_hit(event) is not None else ''
                w = self.canvas.get_tk_widget()
                if str(w.cget('cursor')) != want:
                    w.config(cursor=want)
            return
        if event.x is None:
            return
        f = self.mk_freq_at(drag['ax'], event)
        drag['f'], drag['moved'] = f, True
        art = self._mk_art[drag['k']]
        ctx = self._mk_ctx
        for vl in art['vl']:
            vl.set_xdata([f, f])
        if art.get('level') is not None:
            art['level'].set_alpha(0.25)        # the marker is no longer on its level
        if art['lab'] is not None:
            art['lab'].xy = (f, 1.0)
        s, gd, vswr = ctx['readings'](f)
        for name, j, dot in art['dots']:
            ys = ctx['ys_for'](name, s, gd, vswr)
            if j < len(ys):
                dot.set_data([f], [ys[j]])
                dot.set_visible(True)
            else:
                dot.set_visible(False)
        if art['smith']:
            g = s['S11']
            art['smith'][0].set_data([g.real], [g.imag])
            art['smith'][1].xy = (g.real, g.imag)
        it = dict(art['item'], desc=f"{f:.6g} MHz (drag)")
        iid = f"mk{drag['k']}"
        if self.marker_tree.exists(iid):
            self.marker_tree.item(iid, values=ctx['row_values'](it, f, s, gd, vswr))
        self.cursor_label.config(text=f"{art['item']['label']}: {f:.6g} MHz  —  release to place the marker")
        self.canvas.draw_idle()
    
    def mk_release(self, event):
        drag = getattr(self, '_mk_drag', None)
        if drag is None:
            return
        self._mk_drag = None
        self.canvas.get_tk_widget().config(cursor='')
        self.cursor_label.config(text="Hover over plot for cursor values")
        if not drag['moved']:
            return
        ctx = self._mk_ctx
        f = self.mk_round(drag['f'], ctx['f_lo'], ctx['f_hi'])
        k = drag['k']
        was_level = self._mk_art[k]['item']['spec']['kind'] == 'level'
        self.marker_vars[k].set(f"{f:.10g}")
        self.marker_message(f"M{k + 1} moved to {f:.10g} MHz"
                            + (" (now a frequency marker)" if was_level else "") + ".")
        self.update_markers()
    
    # ------------------------------------------------------------ limit lines
    def init_limit_state(self):
        self.limit_lines = []            # raw limit-line dicts (see normalize_limit_line)
        self.lim_win = None
        self.settings = load_settings()
        self.limit_file = None           # the limit set's file, once saved or loaded
        self.limit_desc = ""             # its description
        self.limit_dirty = False         # changed since saved / loaded
        self.show_limits_var = tk.BooleanVar(value=True)   # master switch for the plots
        self.lim_ctx = None              # (freq_mhz, s_params, gd_ns) of the last analysis
    
    def build_limit_controls(self, parent):
        """'Limits' switch (draw and test the limit lines), 'Edit…' (the limit-line editor)
        and the '▾' limit-set menu, at the end of the Show row"""
        ttk.Checkbutton(parent, text="Limits", variable=self.show_limits_var,
                        command=self.limits_display_changed).pack(side=tk.LEFT, padx=(4, 2))
        ttk.Button(parent, text="Edit…", width=5, command=self.open_limit_window).pack(side=tk.LEFT)
        menu = tk.Menu(self.root, tearoff=False)
        btn = ttk.Button(parent, text="▾", width=2)
        
        def popup():
            self.fill_limit_menu(menu)
            menu.tk_popup(btn.winfo_rootx(), btn.winfo_rooty() + btn.winfo_height())
        btn.config(command=popup)
        btn.pack(side=tk.LEFT)
    
    def status(self, text, error=False):
        """Short message in the main window (the marker message line)"""
        self.marker_message(text, error=error)
    
    def valid_limits(self):
        """The limit lines that are complete enough to draw (at least 2 good points)"""
        out = []
        for line in self.limit_lines:
            try:
                out.append(normalize_limit_line(line))
            except (ValueError, TypeError):
                pass
        return out
    
    def plot_limits(self):
        """The limit lines the plots draw and test: none while the Limits box is off"""
        return self.valid_limits() if self.show_limits_var.get() else []
    
    def limits_display_changed(self):
        if getattr(self, 'current_freq_data', None) is not None:
            self.calculate()
        self.lim_show_results()
        if self.limit_lines:
            self.status(f"Limit lines {'shown' if self.show_limits_var.get() else 'hidden'} on the plots.")
    
    def lim_set_all_shown(self, show):
        if not self.limit_lines:
            return
        changed = any(bool(l.get("show", True)) != show for l in self.limit_lines)
        for line in self.limit_lines:
            line["show"] = show
        if show and not self.show_limits_var.get():
            self.show_limits_var.set(True)
        if self.lim_win is not None:
            self.lim_refresh_lines(select=self.lim_sel())
        self.limits_changed(dirty=changed or self.limit_dirty)
    
    def lim_tree_click(self, event):
        """A click in the Show column toggles that line"""
        tree = self.lim_tree
        if tree.identify_region(event.x, event.y) != "cell" or tree.identify_column(event.x) != "#7":
            return None
        row = tree.identify_row(event.y)
        if not row:
            return None
        line = self.limit_lines[int(row)]
        line["show"] = not line.get("show", True)
        self.lim_refresh_lines(select=int(row))
        self.limits_changed()
        return "break"
    
    def limits_changed(self, dirty=True):
        if dirty:
            self.limit_dirty = True
        self.lim_show_file()
        self.mc_limits_label()
        if getattr(self, 'current_freq_data', None) is not None:
            self.calculate()
        self.lim_show_results()
    
    def draw_main_limits(self, freq_mhz, s_params, group_delay, y_db, gd_scale, show, arms, impedance,
                         load_ohm):
        """Limit lines on the S21 / S11 / group-delay panels and the PASS / FAIL badge.
        Called by calculate() after the curves are drawn."""
        lims = self.plot_limits()
        gd_ns = group_delay * 1e9 if group_delay is not None else None
        if gd_ns is None and any(l["plot"] == "gd" for l in self.valid_limits()):
            gd_ns = calculate_group_delay(arms, impedance, freq_mhz * 1e6, Z_load=load_ohm) * 1e9
        self.lim_ctx = (np.asarray(freq_mhz), s_params, gd_ns)
        if not lims:
            return
        lin = (lambda v: v) if y_db else (lambda v: 10 ** (np.asarray(v, dtype=float) / 20))
        for name, ax in self.plot_axes.items():
            if name in ('S21', 'S11') and show['s21' if name == 'S21' else 's11']:
                draw_limit_lines(ax, lims, freq_mhz, s_params, gd_ns, "response", target=name,
                                 to_axes=lin)
            elif name == 'GD' and gd_ns is not None:
                draw_limit_lines(ax, lims, freq_mhz, s_params, gd_ns, "gd",
                                 to_axes=lambda v: np.asarray(v, dtype=float) * 1e-9 / gd_scale)
        if self.plot_axes:
            draw_limit_badge(self.cursor_axes[0], check_limits(lims, freq_mhz, s_params, gd_ns))
    
    def open_limit_window(self):
        """Limit-line editor: lines with their properties, the points of the selected line,
        and the pass / fail result of every line"""
        if self.lim_win is not None:
            self.lim_win.lift()
            return
        win = tk.Toplevel(self.root)
        win.title("Limit lines")
        win.geometry("700x820+80+10")
        win.protocol("WM_DELETE_WINDOW", self.close_limit_window)
        self.lim_win = win
        win.columnconfigure(0, weight=1)
        
        # ---- the limit set's file
        ff = ttk.Frame(win, padding=(8, 8, 8, 0))
        ff.grid(row=0, column=0, sticky=(tk.W, tk.E))
        ff.columnconfigure(1, weight=1)
        ttk.Label(ff, text="Limit set:").grid(row=0, column=0, sticky=tk.W)
        self.lim_file_label = ttk.Label(ff, text="", foreground="#1040a0")
        self.lim_file_label.grid(row=0, column=1, sticky=tk.W, padx=4)
        ttk.Label(ff, text="Description:").grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        self.lim_desc_var = tk.StringVar(value=self.limit_desc)
        de = ttk.Entry(ff, textvariable=self.lim_desc_var)
        de.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=4, pady=(4, 0))
        de.bind("<KeyRelease>", lambda e: self.lim_desc_changed())
        self.lim_startup_var = tk.BooleanVar(value=self.is_startup_set(self.limit_file))
        ttk.Checkbutton(ff, text="Load this set when the program starts",
                        variable=self.lim_startup_var, command=self.lim_toggle_startup).grid(
            row=2, column=1, sticky=tk.W, padx=4, pady=(4, 0))
        
        # ---- lines
        lf = ttk.LabelFrame(win, text="Limit lines", padding=6)
        lf.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.W, tk.E), padx=8, pady=(8, 4))
        lf.columnconfigure(0, weight=1)
        cols = ("no", "name", "plot", "target", "type", "color", "show")
        tree = ttk.Treeview(lf, columns=cols, show="headings", height=5, selectmode="browse")
        for c, t, w in zip(cols, ("No", "Name", "Plot", "Target", "Type", "Color", "Show"),
                           (30, 128, 88, 50, 40, 62, 40)):
            tree.heading(c, text=t)
            tree.column(c, width=w, anchor=tk.CENTER if c != "name" else tk.W)
        tree.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tree.bind("<<TreeviewSelect>>", lambda e: self.lim_select_line())
        tree.bind("<Button-1>", self.lim_tree_click)
        self.lim_tree = tree
        bf = ttk.Frame(lf)
        bf.grid(row=0, column=1, sticky=tk.N, padx=(6, 0))
        for r, pair in enumerate(((("Add", self.lim_add_line), ("Duplicate", self.lim_dup_line)),
                                  (("Delete", self.lim_del_line), None),
                                  (("Show all", lambda: self.lim_set_all_shown(True)),
                                   ("Hide all", lambda: self.lim_set_all_shown(False))),
                                  (("Open set…", self.lim_load),
                                   ("Add from…", lambda: self.lim_load(False))),
                                  (("Save", self.lim_save), ("Save as…", lambda: self.lim_save(True))))):
            for c, item in enumerate(pair):
                if item:
                    ttk.Button(bf, text=item[0], width=9, command=item[1]).grid(
                        row=r, column=c, sticky=(tk.W, tk.E), padx=1, pady=(6 if r in (2, 3) else 1, 1))
        
        # ---- properties of the selected line
        pf = ttk.LabelFrame(win, text="Selected line", padding=6)
        pf.grid(row=2, column=0, sticky=(tk.W, tk.E), padx=8, pady=4)
        self.lim_name = tk.StringVar()
        self.lim_plot = tk.StringVar()
        self.lim_target = tk.StringVar()
        self.lim_type = tk.StringVar()
        self.lim_color = tk.StringVar()
        self.lim_show = tk.BooleanVar(value=True)
        self.lim_offset = tk.StringVar(value="0")
        ttk.Label(pf, text="Name").grid(row=0, column=0, sticky=tk.W)
        ent = ttk.Entry(pf, textvariable=self.lim_name, width=22)
        ent.grid(row=0, column=1, columnspan=3, sticky=(tk.W, tk.E), padx=4)
        ent.bind("<KeyRelease>", lambda e: self.lim_props_changed())
        ttk.Checkbutton(pf, text="Show (and test)", variable=self.lim_show,
                        command=self.lim_props_changed).grid(row=0, column=4, columnspan=2,
                                                             sticky=tk.W, padx=(10, 0))
        widgets = (("Plot", self.lim_plot, [t for _, t in LIMIT_PLOTS], 15),
                   ("Target", self.lim_target, list(LIMIT_TARGETS), 6),
                   ("Type", self.lim_type, ["Max", "Min"], 5))
        for k, (lab, var, vals, w) in enumerate(widgets):
            ttk.Label(pf, text=lab).grid(row=1, column=2 * k, sticky=tk.W, pady=(6, 0),
                                         padx=(0 if k == 0 else 10, 0))
            cb = ttk.Combobox(pf, textvariable=var, values=vals, state="readonly", width=w)
            cb.grid(row=1, column=2 * k + 1, sticky=tk.W, padx=4, pady=(6, 0))
            cb.bind("<<ComboboxSelected>>", lambda e: self.lim_props_changed())
        ttk.Label(pf, text="Color").grid(row=2, column=0, sticky=tk.W, pady=(6, 0))
        cb = ttk.Combobox(pf, textvariable=self.lim_color, values=[n for n, _ in LIMIT_COLORS],
                          state="readonly", width=9)
        cb.grid(row=2, column=1, sticky=tk.W, padx=4, pady=(6, 0))
        cb.bind("<<ComboboxSelected>>", lambda e: self.lim_props_changed())
        ttk.Label(pf, text="Offset").grid(row=2, column=2, sticky=tk.W, pady=(6, 0), padx=(10, 0))
        of = ttk.Frame(pf)
        of.grid(row=2, column=3, columnspan=3, sticky=tk.W, pady=(6, 0))
        ttk.Entry(of, textvariable=self.lim_offset, width=7).pack(side=tk.LEFT, padx=4)
        ttk.Button(of, text="Shift levels", command=self.lim_offset_apply).pack(side=tk.LEFT)
        ttk.Label(of, text="(dB or ns, all points)", foreground="#666").pack(side=tk.LEFT, padx=6)
        ttk.Label(pf, text="Group delay lines test the delay of S21.", foreground="#666").grid(
            row=3, column=0, columnspan=6, sticky=tk.W, pady=(4, 0))
        
        # ---- points
        ptf = ttk.LabelFrame(win, text="Points", padding=6)
        ptf.grid(row=3, column=0, sticky=(tk.N, tk.S, tk.W, tk.E), padx=8, pady=4)
        ptf.columnconfigure(0, weight=1)
        win.rowconfigure(3, weight=1)
        ptree = ttk.Treeview(ptf, columns=("no", "f", "y"), show="headings", height=6,
                             selectmode="browse")
        for c, t, w in (("no", "No", 40), ("f", "Frequency (MHz)", 140), ("y", "Level", 120)):
            ptree.heading(c, text=t)
            ptree.column(c, width=w, anchor=tk.CENTER)
        ptree.grid(row=0, column=0, rowspan=4, sticky=(tk.N, tk.S, tk.W, tk.E))
        ptree.bind("<<TreeviewSelect>>", lambda e: self.lim_select_point())
        self.lim_ptree = ptree
        self.lim_pf = tk.StringVar()
        self.lim_py = tk.StringVar()
        ef = ttk.Frame(ptf)
        ef.grid(row=0, column=1, sticky=(tk.N, tk.W), padx=(8, 0))
        ttk.Label(ef, text="MHz").grid(row=0, column=0, sticky=tk.W)
        e1 = ttk.Entry(ef, textvariable=self.lim_pf, width=10)
        e1.grid(row=0, column=1, padx=4)
        self.lim_py_label = ttk.Label(ef, text="Level")
        self.lim_py_label.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        e2 = ttk.Entry(ef, textvariable=self.lim_py, width=10)
        e2.grid(row=1, column=1, padx=4, pady=(4, 0))
        for e in (e1, e2):
            e.bind("<Return>", lambda ev: (self.lim_point_add_or_update(), "break"))
        pb = ttk.Frame(ptf)
        pb.grid(row=1, column=1, sticky=(tk.N, tk.W), padx=(8, 0), pady=(6, 0))
        for txt, cmd in (("Add point", lambda: self.lim_point_add_or_update(add=True)),
                         ("Update point", lambda: self.lim_point_add_or_update(add=False)),
                         ("Delete point", self.lim_point_del),
                         ("Import CSV…", self.lim_import_csv),
                         ("Export CSV…", self.lim_export_csv)):
            n = len(pb.grid_slaves())
            ttk.Button(pb, text=txt, width=12, command=cmd).grid(row=n // 2, column=n % 2,
                                                                 padx=1, pady=1, sticky=(tk.W, tk.E))
        ttk.Label(ptf, foreground="#666", justify=tk.LEFT, wraplength=200,
                  text="Two points at one frequency make a vertical step.").grid(
            row=2, column=1, sticky=(tk.N, tk.W), padx=(8, 0), pady=(6, 0))
        
        # ---- results
        rf = ttk.LabelFrame(win, text="Results (at the sweep points)", padding=6)
        rf.grid(row=4, column=0, sticky=(tk.W, tk.E), padx=8, pady=4)
        rf.columnconfigure(0, weight=1)
        self.lim_result = tk.Text(rf, height=5, wrap="word", font=(self.mono_family(), 9),
                                  relief="flat", background=win.cget("background"))
        self.lim_result.grid(row=0, column=0, sticky=(tk.W, tk.E))
        self.lim_result.tag_configure("pass", foreground="#008a00")
        self.lim_result.tag_configure("fail", foreground="#d00000")
        self.lim_result.tag_configure("note", foreground="#666")
        bot = ttk.Frame(win)
        bot.grid(row=5, column=0, sticky=(tk.W, tk.E), padx=8, pady=(4, 8))
        ttk.Button(bot, text="Copy results", command=self.lim_copy).pack(side=tk.LEFT)
        ttk.Button(bot, text="Close", command=self.close_limit_window).pack(side=tk.RIGHT)
        self.lim_refresh_lines(select=0 if self.limit_lines else None)
        self.lim_show_results()
        self.lim_show_file()
    
    def mono_family(self):
        """An installed fixed-width font, so the tables line up"""
        from tkinter import font as tkfont
        have = set(tkfont.families(self.root))
        for fam in ("Consolas", "Menlo", "DejaVu Sans Mono", "Liberation Mono", "Courier New", "Courier"):
            if fam in have:
                return fam
        return "TkFixedFont"
    
    def close_limit_window(self):
        if self.lim_win is not None:
            self.lim_win.destroy()
        self.lim_win = None
    
    def lim_sel(self):
        if self.lim_win is None:
            return None
        sel = self.lim_tree.selection()
        return int(sel[0]) if sel else None
    
    def lim_refresh_lines(self, select=None):
        tree = self.lim_tree
        tree.delete(*tree.get_children())
        names = {v: n for n, v in LIMIT_COLORS}
        for k, line in enumerate(self.limit_lines):
            tree.insert("", tk.END, iid=str(k), values=(
                k + 1, line.get("name", ""), {"response": "Response", "gd": "Group delay"}.get(
                    line["plot"], line["plot"]),
                line["target"], line["type"].title(), names.get(line["color"], line["color"]),
                "yes" if line.get("show", True) else "no"))
        if select is not None and 0 <= select < len(self.limit_lines):
            tree.selection_set(str(select))
            tree.see(str(select))
        self.lim_select_line()
    
    def lim_select_line(self):
        k = self.lim_sel()
        line = self.limit_lines[k] if k is not None else None
        self._lim_loading = True
        if line:
            names = {v: n for n, v in LIMIT_COLORS}
            self.lim_name.set(line.get("name", ""))
            self.lim_plot.set(dict(LIMIT_PLOTS)[line["plot"]])
            self.lim_target.set(line["target"])
            self.lim_type.set(line["type"].title())
            self.lim_color.set(names.get(line["color"], "Red"))
            self.lim_show.set(line.get("show", True))
        self._lim_loading = False
        self.lim_refresh_points()
    
    def lim_props_changed(self):
        if getattr(self, "_lim_loading", False):
            return
        k = self.lim_sel()
        if k is None:
            return
        line = self.limit_lines[k]
        line["name"] = self.lim_name.get()
        new_plot = {t: p for p, t in LIMIT_PLOTS}.get(self.lim_plot.get(), line["plot"])
        if new_plot != line["plot"] and line.get("_auto"):
            line["points"] = self.lim_new_line(new_plot)["points"]   # dB points make no sense as ns
        line["plot"] = new_plot
        line["target"] = self.lim_target.get() or line["target"]
        if line["plot"] == "gd":
            line["target"] = "S21"           # the delay plot shows S21 only
        line["type"] = (self.lim_type.get() or line["type"]).lower()
        line["color"] = dict(LIMIT_COLORS).get(self.lim_color.get(), line["color"])
        line["show"] = bool(self.lim_show.get())
        self.lim_refresh_lines(select=k)
        self.limits_changed()
    
    def lim_design_freqs(self):
        """(response, fc, f1, f2, f_start, f_stop) of the last analysis, in MHz"""
        mk = getattr(self, 'mc_markers', None) or {}
        f = self.lim_ctx[0] if self.lim_ctx is not None else None
        f_start = float(f[0]) if f is not None else 1.0
        f_stop = float(f[-1]) if f is not None else 1000.0
        return (mk.get('response', 'Low-Pass'), mk.get('fc', 100.0), mk.get('f1'), mk.get('f2'),
                f_start, f_stop)
    
    def lim_new_line(self, plot="response"):
        """A starting line that suits the current design (edit it to the real spec)"""
        resp, fc, f1, f2, fa, fb = self.lim_design_freqs()
        n = len(self.limit_lines) + 1
        r = lambda v: float(f"{v:.4g}")
        if plot == "gd":
            lvl = 10.0
            if self.lim_ctx is not None and self.lim_ctx[2] is not None:
                fq, sp, gd = self.lim_ctx
                band = mc_passband_mask(fq, resp, fc, f1, f2) & np.isfinite(gd)
                if band.any():
                    lvl = r(1.2 * float(np.max(gd[band])))
            lo, hi = ((fa, fc) if resp == "Low-Pass" else (fc, fb) if resp == "High-Pass"
                      else (f1, f2) if resp == "Band-Pass" else (fa, f1))
            return {"name": f"GD limit {n}", "plot": "gd", "target": "S21", "type": "max",
                    "color": "#d00000", "show": True, "points": [(r(lo), lvl), (r(hi), lvl)]}
        if resp == "Low-Pass":
            pts = [(r(1.5 * fc), -20.0), (r(fb), -40.0)]
        elif resp == "High-Pass":
            pts = [(r(fa), -40.0), (r(fc / 1.5), -20.0)]
        elif resp == "Band-Pass":
            bw = f2 - f1
            pts = [(r(f2 + bw), -20.0), (r(max(fb, f2 + 2 * bw)), -30.0)]
        else:
            q = (f2 - f1) / 4
            fm = (f1 + f2) / 2
            pts = [(r(fm - q), -20.0), (r(fm + q), -20.0)]
        return {"name": f"Limit {n}", "plot": "response", "target": "S21", "type": "max",
                "color": "#d00000", "show": True, "points": pts}
    
    def lim_add_line(self):
        line = self.lim_new_line("response")
        line["_auto"] = True           # starting points: replaced if the Plot is changed
        self.limit_lines.append(line)
        self.lim_refresh_lines(select=len(self.limit_lines) - 1)
        self.limits_changed()
    
    def lim_dup_line(self):
        k = self.lim_sel()
        if k is None:
            return
        line = copy.deepcopy(self.limit_lines[k])
        line["name"] = line.get("name", "Limit") + " copy"
        self.limit_lines.append(line)
        self.lim_refresh_lines(select=len(self.limit_lines) - 1)
        self.limits_changed()
    
    def lim_del_line(self):
        k = self.lim_sel()
        if k is None:
            return
        del self.limit_lines[k]
        self.lim_refresh_lines(select=min(k, len(self.limit_lines) - 1) if self.limit_lines else None)
        self.limits_changed()
    
    def lim_refresh_points(self):
        if self.lim_win is None:
            return
        tree = self.lim_ptree
        tree.delete(*tree.get_children())
        k = self.lim_sel()
        if k is None:
            return
        line = self.limit_lines[k]
        unit = "ns" if line["plot"] == "gd" else "dB"
        tree.heading("y", text=f"Level ({unit})")
        self.lim_py_label.config(text=f"Level ({unit})")
        for i, (f, y) in enumerate(line["points"]):
            tree.insert("", tk.END, iid=str(i), values=(i + 1, f"{f:g}", f"{y:g}"))
    
    def lim_select_point(self):
        sel = self.lim_ptree.selection()
        k = self.lim_sel()
        if not sel or k is None:
            return
        f, y = self.limit_lines[k]["points"][int(sel[0])]
        self.lim_pf.set(f"{f:g}")
        self.lim_py.set(f"{y:g}")
    
    def lim_point_add_or_update(self, add=None):
        k = self.lim_sel()
        if k is None:
            if not self.limit_lines:
                self.lim_add_line()
                k = 0
            else:
                return
        try:
            f, y = float(self.lim_pf.get()), float(self.lim_py.get())
            if f < 0 or not (math.isfinite(f) and math.isfinite(y)):
                raise ValueError
        except ValueError:
            messagebox.showerror("Limit lines", "Enter a frequency (MHz, ≥ 0) and a level.",
                                 parent=self.lim_win)
            return
        self.limit_lines[k].pop("_auto", None)
        pts = self.limit_lines[k]["points"]
        sel = self.lim_ptree.selection()
        if add is None:
            add = not sel
        if add or not sel:
            pts.append((f, y))
        else:
            pts[int(sel[0])] = (f, y)
        order = sorted(range(len(pts)), key=lambda i: pts[i][0])
        new_index = order.index(len(pts) - 1 if (add or not sel) else int(sel[0]))
        pts[:] = [pts[i] for i in order]
        self.lim_refresh_points()
        self.lim_ptree.selection_set(str(new_index))
        self.limits_changed()
    
    def lim_point_del(self):
        k = self.lim_sel()
        sel = self.lim_ptree.selection()
        if k is None or not sel:
            return
        self.limit_lines[k].pop("_auto", None)
        del self.limit_lines[k]["points"][int(sel[0])]
        self.lim_refresh_points()
        self.limits_changed()
    
    def lim_offset_apply(self):
        k = self.lim_sel()
        if k is None:
            return
        try:
            dy = float(self.lim_offset.get())
        except ValueError:
            messagebox.showerror("Limit lines", "The offset must be a number.", parent=self.lim_win)
            return
        self.limit_lines[k].pop("_auto", None)
        pts = self.limit_lines[k]["points"]
        pts[:] = [(f, y + dy) for f, y in pts]
        self.lim_refresh_points()
        self.limits_changed()
    
    def lim_results(self):
        """[(raw line, text, tag)] for every line, in the order of the list"""
        out = []
        if self.lim_ctx is None:
            return out
        f, s, gd = self.lim_ctx
        for line in self.limit_lines:
            try:
                ln = normalize_limit_line(line)
            except (ValueError, TypeError) as exc:
                out.append((line, f"{line.get('name', 'Limit')}: {exc}", "note"))
                continue
            if not ln["show"]:
                out.append((line, f"{ln['name']}: hidden (not tested)", "note"))
                continue
            if ln["plot"] == "gd" and gd is None:
                out.append((line, f"{ln['name']}: group delay not computed", "note"))
                continue
            res = check_limit_line(ln, f, limit_trace(ln["plot"], ln["target"], s, gd))
            tag = "note" if res["passed"] is None else ("pass" if res["passed"] else "fail")
            out.append((line, limit_result_text(ln, res), tag))
        return out
    
    def lim_show_results(self):
        if self.lim_win is None:
            return
        res = self.lim_results()
        box = self.lim_result
        box.configure(state="normal")
        box.delete("1.0", tk.END)
        tested = [t for _, _, t in res if t in ("pass", "fail")]
        if tested:
            overall = "FAIL" if "fail" in tested else "PASS"
            box.insert(tk.END, f"Overall: {overall} ({tested.count('pass')} of {len(tested)} "
                               f"lines pass)\n", "fail" if overall == "FAIL" else "pass")
        elif not res:
            box.insert(tk.END, "No limit lines. Click Add to create one." if not self.limit_lines
                       else "Click Calculate & Analyze to test the lines.", "note")
        for _, txt, tag in res:
            box.insert(tk.END, txt + "\n", tag)
        if res and not self.show_limits_var.get():
            box.insert(tk.END, "The Limits box in the main window is off, so the plots show no "
                               "limit lines.\n", "note")
        box.configure(state="disabled")
    
    def lim_copy(self):
        txt = self.lim_result.get("1.0", tk.END).strip()
        if txt:
            self.root.clipboard_clear()
            self.root.clipboard_append(txt)
    
    # ---- limit-set files
    def fill_limit_menu(self, menu):
        menu.delete(0, tk.END)
        menu.add_command(label="Open limit set…", command=self.lim_load)
        menu.add_command(label="Add lines from a set…", command=lambda: self.lim_load(False))
        menu.add_command(label="Save limit set", command=self.lim_save,
                         state="normal" if self.limit_lines else "disabled")
        menu.add_command(label="Save limit set as…", command=lambda: self.lim_save(True),
                         state="normal" if self.limit_lines else "disabled")
        recent = [p for p in self.settings.get("recent_limit_files", []) if os.path.isfile(p)]
        if recent:
            menu.add_separator()
            menu.add_command(label="Recent limit sets:", state="disabled")
            for path in recent:
                menu.add_command(label="   " + self.short_path(path),
                                 command=lambda p=path: self.lim_open_file(p))
        menu.add_separator()
        self._startup_menu_var = tk.BooleanVar(value=bool(self.limit_file) and
                                               self.is_startup_set(self.limit_file))
        menu.add_checkbutton(label="Load the current set at start-up",
                             variable=self._startup_menu_var,
                             command=lambda: self.set_startup(self._startup_menu_var.get()),
                             state="normal" if self.limit_file else "disabled")
        state = "normal" if self.limit_lines else "disabled"
        menu.add_checkbutton(label="Draw limit lines on the plots", variable=self.show_limits_var,
                             command=self.limits_display_changed)
        menu.add_command(label="Show all limit lines", state=state,
                         command=lambda: self.lim_set_all_shown(True))
        menu.add_command(label="Hide all limit lines", state=state,
                         command=lambda: self.lim_set_all_shown(False))
        menu.add_separator()
        menu.add_command(label="Clear all limit lines", command=self.lim_clear_all,
                         state="normal" if self.limit_lines else "disabled")
    
    @staticmethod
    def short_path(path, keep=48):
        return path if len(path) <= keep else "…" + path[-(keep - 1):]
    
    def is_startup_set(self, path):
        return bool(path) and os.path.abspath(path) == self.settings.get("startup_limit_file")
    
    def set_startup(self, on):
        """Makes the current limit set load when the program starts (or stops that)"""
        if on and self.limit_file:
            if self.limit_dirty and messagebox.askyesno(
                    "Limit lines", "Save the current changes first, so the start-up set "
                                   "includes them?", parent=self.lim_parent()):
                self.lim_save()
            self.settings["startup_limit_file"] = os.path.abspath(self.limit_file)
        elif self.is_startup_set(self.limit_file):
            self.settings.pop("startup_limit_file", None)
        save_settings(self.settings)
        if self.lim_win is not None:
            self.lim_startup_var.set(self.is_startup_set(self.limit_file))
        self.lim_show_file()
    
    def lim_toggle_startup(self):
        if not self.limit_file:
            self.lim_startup_var.set(False)
            messagebox.showinfo("Limit lines", "Save the limit set to a file first.",
                                parent=self.lim_win)
            return
        self.set_startup(self.lim_startup_var.get())
    
    def remember_limit_file(self, path):
        path = os.path.abspath(path)
        recent = [p for p in self.settings.get("recent_limit_files", []) if p != path]
        self.settings["recent_limit_files"] = [path] + recent[:MAX_RECENT_LIMIT_FILES - 1]
        self.settings["limit_dir"] = os.path.dirname(path)
        save_settings(self.settings)
    
    def lim_show_file(self):
        """Window title of the editor and its 'Limit set' line"""
        if self.lim_win is None:
            return
        name = os.path.basename(self.limit_file) if self.limit_file else "(not saved)"
        star = " *" if self.limit_dirty and self.limit_lines else ""
        extra = "  — loads at start-up" if self.is_startup_set(self.limit_file) else ""
        self.lim_file_label.config(text=name + star + extra)
        self.lim_win.title(f"Limit lines — {name}{star}")
        self.lim_startup_var.set(self.is_startup_set(self.limit_file))
    
    def lim_desc_changed(self):
        if self.lim_desc_var.get() != self.limit_desc:
            self.limit_desc = self.lim_desc_var.get()
            self.limit_dirty = True
            self.lim_show_file()
    
    def lim_parent(self):
        return self.lim_win if self.lim_win is not None else self.root
    
    def lim_save(self, ask=False):
        """Saves the limit set: to its own file, or (Save as / first save) to a new one"""
        if not self.limit_lines:
            return False
        path = self.limit_file
        if ask or not path:
            path = filedialog.asksaveasfilename(
                parent=self.lim_parent(), title="Save limit set", defaultextension=".json",
                initialdir=self.settings.get("limit_dir") or None,
                initialfile=os.path.basename(path) if path else "filter_limits.json",
                filetypes=[("Limit set (JSON)", "*.json"), ("All files", "*.*")])
            if not path:
                return False
        valid = self.valid_limits()
        bad = len(self.limit_lines) - len(valid)
        if bad and not messagebox.askyesno(
                "Save limit set", f"{bad} line{'s are' if bad > 1 else ' is'} incomplete (fewer "
                                  "than two points at different frequencies) and will be left out "
                                  "of the file. Save the others?", parent=self.lim_parent()):
            return False
        try:
            save_limit_lines(path, valid, self.limit_desc)
        except Exception as exc:
            messagebox.showerror("Save failed", str(exc), parent=self.lim_parent())
            return False
        self.limit_file = path
        self.limit_dirty = bool(bad)
        self.remember_limit_file(path)
        self.lim_show_file()
        self.status(f"Saved limit set {os.path.basename(path)} ({len(valid)} "
                    f"line{'s' if len(valid) != 1 else ''}).")
        return True
    
    def lim_load(self, replace=True):
        """Open a limit set (replace=True) or add its lines to the current ones"""
        path = filedialog.askopenfilename(
            parent=self.lim_parent(), title="Open limit set" if replace else "Add lines from a set",
            initialdir=self.settings.get("limit_dir") or None,
            filetypes=[("Limit set (JSON)", "*.json"), ("All files", "*.*")])
        if path:
            self.lim_open_file(path, replace)
    
    def lim_open_file(self, path, replace=True, quiet=False):
        if replace and self.limit_dirty and self.limit_lines and not quiet:
            ans = messagebox.askyesnocancel(
                "Limit lines", "The current limit lines have unsaved changes. Save them first?",
                parent=self.lim_parent())
            if ans is None or (ans and not self.lim_save()):
                return False
        try:
            lines, info = load_limit_lines(path, strict=False, with_info=True)
        except Exception as exc:
            if not quiet:
                messagebox.showerror("Open failed", f"{os.path.basename(path)}: {exc}",
                                     parent=self.lim_parent())
            return False
        lines = [dict(l, points=list(l["points"])) for l in lines]
        if replace:
            self.limit_lines = lines
            self.limit_file = path
            self.limit_desc = info.get("description", "")
            self.limit_dirty = False
        else:
            self.limit_lines = self.limit_lines + lines
            self.limit_dirty = True
        self.remember_limit_file(path)
        if self.lim_win is not None:
            self.lim_desc_var.set(self.limit_desc)
            self.lim_refresh_lines(select=0 if self.limit_lines else None)
        self.limits_changed(dirty=not replace)
        msg = (f"{'Opened' if replace else 'Added'} {len(lines)} limit line"
               f"{'s' if len(lines) != 1 else ''} from {os.path.basename(path)}")
        if info["skipped"]:
            msg += f"; skipped {len(info['skipped'])} unusable"
        self.status(msg + ".")
        if info["skipped"] and not quiet:
            messagebox.showwarning("Limit lines", "Skipped:\n" + "\n".join(info["skipped"]),
                                   parent=self.lim_parent())
        return True
    
    def lim_clear_all(self):
        if not self.limit_lines:
            return
        if not messagebox.askyesno("Limit lines", f"Remove all {len(self.limit_lines)} limit "
                                   "lines?" + (" They have unsaved changes." if self.limit_dirty
                                               else ""), parent=self.lim_parent()):
            return
        self.limit_lines = []
        self.limit_file = None
        self.limit_desc = ""
        if self.lim_win is not None:
            self.lim_desc_var.set("")
            self.lim_refresh_lines()
        self.limits_changed(dirty=False)
    
    def lim_import_csv(self):
        """Replaces the selected line's points with those in a CSV / text file
        (a new line if none is selected)"""
        path = filedialog.askopenfilename(
            parent=self.lim_win, title="Import points",
            initialdir=self.settings.get("limit_dir") or None,
            filetypes=[("CSV or text", "*.csv *.txt *.dat"), ("All files", "*.*")])
        if not path:
            return
        try:
            pts = import_limit_points_csv(path)
        except Exception as exc:
            messagebox.showerror("Import failed", str(exc), parent=self.lim_win)
            return
        k = self.lim_sel()
        if k is None:
            line = self.lim_new_line()
            line["name"] = os.path.splitext(os.path.basename(path))[0]
            self.limit_lines.append(line)
            k = len(self.limit_lines) - 1
        self.limit_lines[k]["points"] = sorted(pts, key=lambda p: p[0])
        self.limit_lines[k].pop("_auto", None)
        self.lim_refresh_lines(select=k)
        self.limits_changed()
    
    def lim_export_csv(self):
        k = self.lim_sel()
        if k is None or not self.limit_lines[k]["points"]:
            return
        line = self.limit_lines[k]
        safe = re.sub(r"[^\w.-]+", "_", line.get("name", "limit")).strip("_") or "limit"
        path = filedialog.asksaveasfilename(
            parent=self.lim_win, title="Export points", defaultextension=".csv",
            initialdir=self.settings.get("limit_dir") or None, initialfile=safe + ".csv",
            filetypes=[("CSV", "*.csv"), ("All files", "*.*")])
        if not path:
            return
        try:
            export_limit_points_csv(path, line)
        except Exception as exc:
            messagebox.showerror("Export failed", str(exc), parent=self.lim_win)
            return
        self.status(f"Exported {len(line['points'])} points to {os.path.basename(path)}.")
    
    def startup_limits(self):
        """Loads the start-up limit set, if one is set and still exists"""
        path = self.settings.get("startup_limit_file")
        if path and os.path.isfile(path):
            self.lim_open_file(path, quiet=True)
    
    def on_close(self):
        """Offers to save unsaved limit lines before the program closes"""
        if self.limit_dirty and self.limit_lines:
            ans = messagebox.askyesnocancel(
                "Limit lines", "Save the limit lines before closing?", parent=self.root)
            if ans is None or (ans and not self.lim_save()):
                return
        self.root.destroy()
    
    # ------------------------------------------------------------ Monte Carlo
    MC_DISTRIBUTIONS = MC_DISTRIBUTIONS
    MC_NOM_COLOR = '#109010'          # nominal response (green, as in Elsie)
    MC_HINT = "Set the tolerances, then click Run."
    
    def init_monte_carlo_state(self):
        self.mc_win = None
        self.mc_mk = []                  # Monte Carlo markers (dicts; see mc_markers_from_main)
        self.mc_mk_custom = False        # True once moved / added / removed in the MC window
        self.mc_mk_art, self.mc_mk_art_all = {}, []
        self._mc_drag = None
        self.mc_tol = {}                 # part name -> tolerance in % (individual setting)
        self.mc_default_tol = 5.0        # tolerance in % for parts without an individual setting
        self.mc_iter_var = tk.StringVar(value="500")
        self.mc_dist_var = tk.StringVar(value="uniform")
        self.mc_seed_var = tk.StringVar(value="")
        self.mc_display_var = tk.StringVar(value="all")
        self.mc_show = {k: tk.BooleanVar(value=(k == 'S21')) for k in ('S21', 'S11', 'GD')}
        self.mc_spec_var = tk.StringVar(value="")        # worst S11 yield spec (dB), blank = off
        self.mc_band_lo_var = tk.StringVar(value="")     # S11 band (MHz), blank = design pass band
        self.mc_band_hi_var = tk.StringVar(value="")
        self.mc_use_limits = tk.BooleanVar(value=True)   # test the limit lines in every trial
        self.mc_sens_view_var = tk.StringVar(value=MC_SENS_VIEWS[0][1])
        self.mc_sens_value_var = tk.StringVar(value=MC_SENS_VALUES[0][1])
        self.mc_data = None              # FilterMonteCarloRun
        self.mc_sens = None
        self.mc_running = False
        self.mc_after_id = None
        self.mc_target = 0
        self.mc_stopped = False
        self.mc_budget = 0.08
        self.mc_axes = {}
    
    def mc_tol_of(self, name):
        return self.mc_tol.get(name, self.mc_default_tol)
    
    def open_mc_window(self):
        """Monte Carlo window: part tolerances, run settings, its own plot, statistics and
        component sensitivity"""
        if getattr(self, 'current_netlist_info', None) is None:
            messagebox.showinfo("Monte Carlo", "Click 'Calculate & Analyze' first.")
            return
        if self.mc_win is not None:
            self.mc_win.lift()
            return
        win = tk.Toplevel(self.root)
        win.title("Monte Carlo tolerance analysis")
        win.geometry("1240x800+40+20")
        win.protocol("WM_DELETE_WINDOW", self.close_mc_window)
        self.mc_win = win
        win.columnconfigure(1, weight=1)
        win.rowconfigure(0, weight=1)
        left = ttk.Frame(win, padding=8)
        left.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        left.rowconfigure(0, weight=1)
        right = ttk.Frame(win, padding=(0, 8, 8, 8))
        right.grid(row=0, column=1, sticky=(tk.N, tk.S, tk.W, tk.E))
        right.columnconfigure(0, weight=1)
        right.rowconfigure(0, weight=1)
        
        # ---- part tolerances
        tf = ttk.LabelFrame(left, text="Part tolerances (step size)", padding=6)
        tf.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tf.rowconfigure(0, weight=1)
        cols = ('Part', 'Type', 'Value', 'Tol')
        tree = ttk.Treeview(tf, columns=cols, show='headings', height=8, selectmode='extended')
        for c, w, t in zip(cols, (50, 74, 92, 50), ('Part', 'Type', 'Value', '± %')):
            tree.heading(c, text=t)
            tree.column(c, width=w, anchor=tk.CENTER)
        tree.tag_configure('own', foreground='#1040a0')
        sb = ttk.Scrollbar(tf, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        sb.grid(row=0, column=1, sticky=(tk.N, tk.S))
        tree.bind('<Double-1>', self.mc_on_tree_double)
        self.mc_tree = tree
        er = ttk.Frame(tf)
        er.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(6, 2))
        ttk.Label(er, text="Tolerance ± %:").pack(side=tk.LEFT)
        self.mc_tol_entry_var = tk.StringVar(value=f"{self.mc_default_tol:g}")
        self.mc_tol_entry = ttk.Entry(er, textvariable=self.mc_tol_entry_var, width=7)
        self.mc_tol_entry.pack(side=tk.LEFT, padx=4)
        self.mc_tol_entry.bind('<Return>', lambda e: self.mc_set_tol('selected'))
        br = ttk.Frame(tf)
        br.grid(row=2, column=0, columnspan=2, sticky=tk.W)
        for i, (txt, which) in enumerate((("Apply to selected", 'selected'), ("Apply to all parts", 'all'),
                                          ("Apply to all L", 'L'), ("Apply to all C", 'C'))):
            ttk.Button(br, text=txt, command=lambda w=which: self.mc_set_tol(w)).grid(
                row=i // 2, column=i % 2, padx=2, pady=2, sticky=(tk.W, tk.E))
        ttk.Label(tf, text="Double-click a part to edit it; Ctrl/Shift-click\n"
                           "selects several. Blue = individual setting.", foreground='gray',
                  justify=tk.LEFT).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(4, 0))
        
        # ---- run settings
        rf = ttk.LabelFrame(left, text="Run", padding=6)
        rf.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(8, 0))
        ttk.Label(rf, text="Iterations:").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(rf, textvariable=self.mc_iter_var, width=7).grid(row=0, column=1, sticky=tk.W, padx=4)
        ttk.Label(rf, text="Seed:").grid(row=0, column=2, sticky=tk.E)
        ttk.Entry(rf, textvariable=self.mc_seed_var, width=8).grid(row=0, column=3, sticky=tk.W, padx=4)
        ttk.Label(rf, text="Distribution:").grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        for i, (key, txt) in enumerate(MC_DISTRIBUTIONS):
            ttk.Radiobutton(rf, text=txt, variable=self.mc_dist_var, value=key).grid(
                row=1 + i, column=1, columnspan=3, sticky=tk.W, pady=(4 if i == 0 else 0, 0))
        ttk.Label(rf, text="Show:").grid(row=3, column=0, sticky=tk.W, pady=(4, 0))
        shf = ttk.Frame(rf)
        shf.grid(row=3, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        for key, txt in (('S21', 'S21'), ('S11', 'S11'), ('GD', 'Group delay')):
            ttk.Checkbutton(shf, text=txt, variable=self.mc_show[key],
                            command=self.mc_redraw).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Label(rf, text="Display:").grid(row=4, column=0, sticky=tk.W, pady=(4, 0))
        dff = ttk.Frame(rf)
        dff.grid(row=4, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        for key, txt in (('all', 'All curves'), ('extremes', 'Extremes'), ('sens', 'Sensitivity')):
            ttk.Radiobutton(dff, text=txt, variable=self.mc_display_var, value=key,
                            command=self.mc_redraw).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Label(rf, text="Yield spec:").grid(row=5, column=0, sticky=tk.W, pady=(4, 0))
        spf = ttk.Frame(rf)
        spf.grid(row=5, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(spf, text="worst S11 ≤").pack(side=tk.LEFT)
        ent = ttk.Entry(spf, textvariable=self.mc_spec_var, width=6)
        ent.pack(side=tk.LEFT, padx=4)
        ent.bind('<Return>', lambda e: self.mc_show_stats())
        ttk.Label(spf, text="dB (blank = off)").pack(side=tk.LEFT)
        ttk.Label(rf, text="S11 band:").grid(row=6, column=0, sticky=tk.W, pady=(4, 0))
        bdf = ttk.Frame(rf)
        bdf.grid(row=6, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Entry(bdf, textvariable=self.mc_band_lo_var, width=8).pack(side=tk.LEFT)
        ttk.Label(bdf, text="to").pack(side=tk.LEFT, padx=3)
        ttk.Entry(bdf, textvariable=self.mc_band_hi_var, width=8).pack(side=tk.LEFT)
        ttk.Label(bdf, text="MHz (blank = pass band)").pack(side=tk.LEFT, padx=(4, 0))
        ttk.Label(rf, text="Sensitivity:").grid(row=7, column=0, sticky=tk.W, pady=(4, 0))
        sef = ttk.Frame(rf)
        sef.grid(row=7, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        for var, choices, width in ((self.mc_sens_view_var, MC_SENS_VIEWS, 17),
                                    (self.mc_sens_value_var, MC_SENS_VALUES, 15)):
            cb = ttk.Combobox(sef, textvariable=var, state='readonly', width=width,
                              values=[c[1] for c in choices])
            cb.pack(side=tk.LEFT, padx=(0, 4))
            cb.bind('<<ComboboxSelected>>', lambda e: self.mc_show_sensitivity_plot())
        ttk.Label(rf, text="Limit lines:").grid(row=8, column=0, sticky=tk.W, pady=(4, 0))
        self.mc_lim_check = ttk.Checkbutton(rf, variable=self.mc_use_limits,
                                            command=self.mc_limits_label)
        self.mc_lim_check.grid(row=8, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        bf = ttk.Frame(rf)
        bf.grid(row=9, column=0, columnspan=4, sticky=tk.W, pady=(8, 0))
        self.mc_run_btn = ttk.Button(bf, text="Run", command=self.mc_run)
        self.mc_run_btn.pack(side=tk.LEFT)
        self.mc_stop_btn = ttk.Button(bf, text="Stop", command=self.mc_stop, state='disabled')
        self.mc_stop_btn.pack(side=tk.LEFT, padx=4)
        ttk.Button(bf, text="Clear", command=self.mc_clear).pack(side=tk.LEFT)
        ttk.Button(bf, text="Close", command=self.close_mc_window).pack(side=tk.LEFT, padx=4)
        self.mc_status = ttk.Label(left, text="", foreground='#1040a0', wraplength=330, justify=tk.LEFT)
        self.mc_status.grid(row=2, column=0, sticky=tk.W, pady=(6, 0))
        
        # ---- plot, statistics and sensitivity
        self.mc_fig = Figure(figsize=(8, 5), dpi=100)
        self.mc_canvas = FigureCanvasTkAgg(self.mc_fig, master=right)
        self.mc_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tbf = ttk.Frame(right)
        tbf.grid(row=1, column=0, sticky=tk.W)
        self.mc_toolbar = NavigationToolbar2Tk(self.mc_canvas, tbf)
        self.mc_toolbar.update()
        self.mc_text_tabs = ttk.Notebook(right)
        self.mc_text_tabs.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(4, 0))
        boxes = []
        for title in ("Statistics", "Component sensitivity"):
            stf = ttk.Frame(self.mc_text_tabs)
            stf.columnconfigure(0, weight=1)
            self.mc_text_tabs.add(stf, text=f"  {title}  ")
            txt = tk.Text(stf, height=11, wrap='none', font=(self.mono_family(), 9),
                          relief='solid', borderwidth=1)
            txt.grid(row=0, column=0, sticky=(tk.W, tk.E))
            ss = ttk.Scrollbar(stf, orient=tk.VERTICAL, command=txt.yview)
            ss.grid(row=0, column=1, sticky=(tk.N, tk.S))
            hs = ttk.Scrollbar(stf, orient=tk.HORIZONTAL, command=txt.xview)
            hs.grid(row=1, column=0, sticky=(tk.W, tk.E))
            txt.configure(yscrollcommand=ss.set, xscrollcommand=hs.set, state='disabled')
            boxes.append(txt)
        self.mc_stats, self.mc_sens_text = boxes
        # Markers tab: spread at the markers, with buttons
        mkf = ttk.Frame(self.mc_text_tabs)
        mkf.columnconfigure(0, weight=1)
        self.mc_text_tabs.add(mkf, text="  Markers  ")
        txt = tk.Text(mkf, height=10, wrap='none', font=(self.mono_family(), 9),
                      relief='solid', borderwidth=1)
        txt.grid(row=0, column=0, sticky=(tk.W, tk.E))
        ss = ttk.Scrollbar(mkf, orient=tk.VERTICAL, command=txt.yview)
        ss.grid(row=0, column=1, sticky=(tk.N, tk.S))
        hs = ttk.Scrollbar(mkf, orient=tk.HORIZONTAL, command=txt.xview)
        hs.grid(row=1, column=0, sticky=(tk.W, tk.E))
        txt.configure(yscrollcommand=ss.set, xscrollcommand=hs.set, state='disabled')
        self.mc_mk_box = txt
        mkb = ttk.Frame(mkf)
        mkb.grid(row=2, column=0, sticky=tk.W, pady=(3, 0))
        ttk.Button(mkb, text="From main window", command=lambda: self.mc_mk_reset(True)).pack(side=tk.LEFT)
        ttk.Button(mkb, text="Clear markers", command=lambda: self.mc_mk_reset(False)).pack(side=tk.LEFT, padx=4)
        ttk.Label(mkb, text=self.MC_MK_HINT, foreground='gray').pack(side=tk.LEFT, padx=6)
        self.mc_canvas.mpl_connect('button_press_event', self.mc_mk_press)
        self.mc_canvas.mpl_connect('motion_notify_event', self.mc_mk_motion)
        self.mc_live = LiveReadout(self.mc_canvas, lambda: list((getattr(self, 'mc_axes', None) or {}).values()))
        self.mc_canvas.mpl_connect('button_release_event', self.mc_mk_release)
        ttk.Button(right, text="Copy table", command=self.mc_copy_stats).grid(
            row=3, column=0, sticky=tk.W, pady=(4, 0))
        self.mc_canvas.mpl_connect('resize_event', lambda e: self.mc_layout())
        self.mc_limits_label()
        self.mc_design_changed()
    
    def close_mc_window(self):
        self.mc_stop(finish=False)
        if self.mc_win is not None:
            self.mc_win.destroy()
        self.mc_win = None
        self.mc_data = None
    
    def mc_refresh_parts(self):
        if self.mc_win is None:
            return
        tree = self.mc_tree
        keep = tree.selection()
        tree.delete(*tree.get_children())
        arms = self.current_netlist_info['arms']
        for arm in arms:
            for lf in _leaves(arm['net']):
                unit = 'H' if lf['kind'] == 'L' else 'F'
                tree.insert('', tk.END, iid=lf['name'], values=(
                    lf['name'], f"{arm['pos']} {lf['kind']}",
                    lf.get('display') or format_value(lf['value'], unit),
                    f"{self.mc_tol_of(lf['name']):g}"),
                    tags=('own',) if lf['name'] in self.mc_tol else ())
        keep = [k for k in keep if tree.exists(k)]
        if keep:
            tree.selection_set(keep)
    
    def mc_on_tree_double(self, event):
        iid = self.mc_tree.identify_row(event.y)
        if not iid:
            return
        self.mc_tree.selection_set(iid)
        self.mc_tol_entry_var.set(f"{self.mc_tol_of(iid):g}")
        self.mc_tol_entry.focus_set()
        self.mc_tol_entry.select_range(0, tk.END)
    
    def mc_set_tol(self, which):
        try:
            tol = float(self.mc_tol_entry_var.get())
            if not 0 <= tol < 100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Monte Carlo", "Tolerance must be a number from 0 to 99 (%).",
                                 parent=self.mc_win)
            return
        leaves = mc_tree_leaves(self.current_netlist_info['arms'])
        if which == 'all':
            self.mc_tol.clear()
            self.mc_default_tol = tol
        elif which == 'selected':
            sel = self.mc_tree.selection()
            if not sel:
                self.mc_status.config(text="Select one or more parts first.")
                return
            for name in sel:
                self.mc_tol[name] = tol
        else:
            for lf in leaves:
                if lf['kind'] == which:
                    self.mc_tol[lf['name']] = tol
        # drop individual settings equal to the default
        self.mc_tol = {k: v for k, v in self.mc_tol.items() if v != self.mc_default_tol}
        self.mc_refresh_parts()
    
    def mc_s11_band(self, f_mhz):
        """(mask, text) of the band where the worst S11 is taken: the entries, or the design
        pass band when they are blank"""
        mk = self.mc_markers
        lo_t, hi_t = self.mc_band_lo_var.get().strip(), self.mc_band_hi_var.get().strip()
        if lo_t or hi_t:
            try:
                lo = float(lo_t) if lo_t else float(f_mhz[0])
                hi = float(hi_t) if hi_t else float(f_mhz[-1])
            except ValueError:
                raise ValueError("The S11 band must be two frequencies in MHz (or blank).")
            if hi <= lo:
                raise ValueError("The S11 band needs its upper frequency above the lower one.")
            return (f_mhz >= lo) & (f_mhz <= hi), f"{lo:g} – {hi:g} MHz"
        resp = mk['response']
        mask = mc_passband_mask(f_mhz, resp, mk.get('fc'), mk.get('f1'), mk.get('f2'))
        txt = {"Low-Pass": f"pass band, up to fc = {mk.get('fc'):g} MHz",
               "High-Pass": f"pass band, from fc = {mk.get('fc'):g} MHz",
               "Band-Pass": f"pass band {mk.get('f1', 0):.5g} – {mk.get('f2', 0):.5g} MHz",
               "Band-Stop": f"pass bands below {mk.get('f1', 0):.5g} and above "
                            f"{mk.get('f2', 0):.5g} MHz"}[resp]
        return mask, txt
    
    def mc_new_run(self, seed=None):
        info = self.current_netlist_info
        f = np.asarray(self.current_sparams['freq'], dtype=float) / 1e6
        mk = self.mc_markers
        band, band_txt = self.mc_s11_band(f)
        limits = self.valid_limits() if self.mc_use_limits.get() else []
        names = [lf['name'] for lf in mc_tree_leaves(info['arms'])]
        return FilterMonteCarloRun(
            info['arms'], info['impedance'], info['load_ohm'], f,
            [self.mc_tol_of(n) for n in names], self.mc_dist_var.get(), seed,
            mk['response'], mk['fref'], 'f0' if mk['response'] in ("Band-Pass", "Band-Stop") else 'fc',
            band, band_txt, (), (),     # markers: see the Markers tab (mc_mk_*)
            limits, want_gd=self.mc_show['GD'].get(), lines=mk['lines'])
    
    def mc_design_changed(self):
        """Called after every full analysis while the window is open: new nominal, old trials dropped"""
        if self.mc_win is None:
            return
        self.mc_stop(finish=False)
        try:
            self.mc_data = self.mc_new_run()
        except ValueError as exc:
            self.mc_data = None
            self.mc_status.config(text=str(exc))
            return
        self.mc_stopped = False
        self.mc_refresh_parts()
        mode = self.part_mode()
        self.mc_status.config(text=f"Nominal: {'exact' if mode == 'exact' else mode} part values. "
                                   f"{self.MC_HINT}")
        self.mc_set_stats("")
        if not self.mc_mk_custom:
            self.mc_mk = self.mc_markers_from_main()
        for m in self.mc_mk:
            m['stats'] = None
        self.mc_redraw()
        self.mc_mk_refresh()
    
    def mc_clear(self):
        self.mc_design_changed()
    
    def mc_stop(self, finish=True):
        if self.mc_after_id is not None:
            try:
                self.root.after_cancel(self.mc_after_id)
            except Exception:
                pass
            self.mc_after_id = None
        was_running = self.mc_running
        self.mc_running = False
        if self.mc_win is not None:
            self.mc_run_btn.config(state='normal')
            self.mc_stop_btn.config(state='disabled')
        if finish and was_running and self.mc_data is not None:
            self.mc_stopped = True
            self.mc_finish()
    
    def mc_run(self):
        if self.mc_running:
            return
        try:
            n = int(float(self.mc_iter_var.get()))
            if not 1 <= n <= MC_MAX_ITERATIONS:
                raise ValueError
        except ValueError:
            messagebox.showerror("Monte Carlo", f"Iterations must be 1 to {MC_MAX_ITERATIONS}.",
                                 parent=self.mc_win)
            return
        n_f = len(self.current_sparams['freq'])
        if n * n_f > MC_MAX_STORED:
            messagebox.showerror("Monte Carlo", f"{n} iterations × {n_f} sweep points is too much to "
                                 f"keep for plotting (limit {MC_MAX_STORED:,}). Use fewer iterations.",
                                 parent=self.mc_win)
            return
        seed_txt = self.mc_seed_var.get().strip()
        try:
            seed = int(seed_txt) if seed_txt else None
        except ValueError:
            messagebox.showerror("Monte Carlo", "Seed must be a whole number (or blank).", parent=self.mc_win)
            return
        try:
            self.mc_data = self.mc_new_run(seed)
        except ValueError as exc:
            messagebox.showerror("Monte Carlo", str(exc), parent=self.mc_win)
            return
        self.mc_refresh_parts()
        self.mc_target = n
        self.mc_stopped = False
        self.mc_running = True
        self.mc_budget = 0.08
        self.mc_run_btn.config(state='disabled')
        self.mc_stop_btn.config(state='normal')
        self.mc_set_stats("")
        if self.mc_display_var.get() == 'sens':
            self.mc_display_var.set('all')       # watch the trials come in
        for m in self.mc_mk:
            m['stats'] = None
        self.mc_redraw()
        self.mc_mk_refresh()
        self.mc_after_id = self.root.after(1, self.mc_step)
    
    def mc_step(self):
        """Runs a batch of trials, draws them, then yields to the GUI. The batch time follows
        the drawing time, so the run never stalls on redraws."""
        self.mc_after_id = None
        d = self.mc_data
        if not self.mc_running or d is None:
            return
        t_end = time.perf_counter() + self.mc_budget
        first = d.n
        while d.n < self.mc_target and time.perf_counter() < t_end:
            d.run(1)
        t_draw = time.perf_counter()
        self.mc_add_curves(first, d.n)
        self.mc_budget = min(1.0, max(0.08, 2.0 * (time.perf_counter() - t_draw)))
        self.mc_status.config(text=f"Running: {d.n} / {self.mc_target}")
        if d.n >= self.mc_target:
            self.mc_running = False
            self.mc_run_btn.config(state='normal')
            self.mc_stop_btn.config(state='disabled')
            self.mc_finish()
        else:
            self.mc_after_id = self.root.after(5, self.mc_step)
    
    def mc_finish(self):
        d = self.mc_data
        dist = dict(MC_DISTRIBUTIONS)[d.dist]
        self.mc_status.config(text=(f"Stopped after {d.n} of {self.mc_target} iterations"
                                    if self.mc_stopped else f"Finished: {d.n} iterations")
                              + f", {dist}.")
        self.mc_show_stats()
        self.mc_mk_compute()
        self.mc_mk_set_text(self.mc_mk_text())
        self.mc_redraw()
    
    def mc_spec(self):
        txt = self.mc_spec_var.get().strip()
        if not txt:
            return None
        try:
            return float(txt)
        except ValueError:
            self.mc_status.config(text="The yield spec must be a level in dB, or blank.")
            return None
    
    def mc_show_stats(self):
        if self.mc_data is not None and self.mc_data.n:
            d = self.mc_data
            self.mc_sens = mc_sensitivity(d)
            sens_text = (mc_sensitivity_text(self.mc_sens) if self.mc_sens else
                         f"Sensitivities need at least {len(d.parts) + MC_SENS_MIN_EXTRA} trials "
                         f"(the number of parts + {MC_SENS_MIN_EXTRA}); this run has {d.n}.")
            self.mc_set_stats(d.statistics(self.mc_spec()), sens_text)
            if self.mc_display_var.get() == 'sens':
                self.mc_redraw()
    
    def mc_set_stats(self, text, sens_text=None):
        """Fills the Statistics box; the sensitivity box gets sens_text (cleared if None)"""
        if self.mc_win is None:
            return
        if not text:
            self.mc_sens = None
        for box, t in ((self.mc_stats, text), (self.mc_sens_text, sens_text or "")):
            box.configure(state='normal')
            box.delete('1.0', tk.END)
            box.insert('1.0', t)
            box.configure(state='disabled')
    
    def mc_copy_stats(self):
        tab = self.mc_text_tabs.index(self.mc_text_tabs.select())
        box = (self.mc_stats, self.mc_sens_text, self.mc_mk_box)[tab]
        text = box.get('1.0', tk.END).strip()
        if text:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.mc_status.config(text=("Statistics", "Sensitivity table", "Marker table")[tab]
                                       + " copied to the clipboard.")
    
    def mc_limits_label(self):
        """Checkbox text: how many limit lines a run would test"""
        if self.mc_win is None:
            return
        n = sum(1 for l in self.valid_limits() if l.get("show", True))
        self.mc_lim_check.config(
            text=(f"test the {n} shown limit line{'s' if n != 1 else ''} in every trial" if n
                  else "none defined (Edit… next to Limits in the main window)"),
            state='normal' if n else 'disabled')
    
    def mc_show_sensitivity_plot(self):
        """Choosing what the sensitivity bars show also switches the plot to them"""
        self.mc_display_var.set('sens')
        self.mc_redraw()
    
    def mc_panels(self):
        return [k for k in ('S21', 'S11', 'GD') if self.mc_show[k].get()] or ['S21']
    
    def mc_title(self):
        info = self.current_netlist_info
        return info['title'].split(', ')[0] if info else "Filter"
    
    def mc_conv(self, key):
        """Stored values -> plot units: |S| -> dB or linear (main window setting), delay ns -> unit"""
        if key == 'GD':
            return lambda v: np.asarray(v, dtype=float) / self.mc_gd_scale
        if self.yscale_var.get() == "dB":
            return lambda v: 20 * np.log10(np.maximum(np.asarray(v, dtype=float), 1e-15))
        return lambda v: np.asarray(v, dtype=float)
    
    def mc_redraw(self):
        """Rebuild the Monte Carlo plot from the stored run"""
        if self.mc_win is None or self.mc_data is None:
            return
        d = self.mc_data
        fig = self.mc_fig
        if self.mc_display_var.get() == 'sens' and not self.mc_running:
            view = next(c[0] for c in MC_SENS_VIEWS if c[1] == self.mc_sens_view_var.get())
            value = next(c[0] for c in MC_SENS_VALUES if c[1] == self.mc_sens_value_var.get())
            mc_draw_sensitivity(fig, self.mc_sens, self.mc_title(), view, value)
            self.mc_axes = {}
            if self.mc_sens:
                self.mc_text_tabs.select(1)
            self.mc_layout()
            return
        fig.clear()
        f = d.f
        x_log = self.xscale_var.get() == "Log"
        y_db = self.yscale_var.get() == "dB"
        panels = self.mc_panels()
        n_runs = d.n
        self.mc_gd_scale, gd_unit = 1.0, 'ns'
        if d.nominal['GD'] is not None and np.isfinite(d.nominal['GD']).any():
            sc, gd_unit = _delay_unit(np.nanmax(np.abs(d.nominal['GD'])) * 1e-9)
            self.mc_gd_scale = sc * 1e9                  # ns per display unit
        axes = fig.subplots(len(panels), 1, sharex=True, squeeze=False)[:, 0]
        self.mc_axes = dict(zip(panels, axes))
        extremes = self.mc_display_var.get() == 'extremes' and not self.mc_running and n_runs > 0
        lin = (lambda v: v) if y_db else (lambda v: 10 ** (np.asarray(v, dtype=float) / 20))
        for i, (key, ax) in enumerate(zip(panels, axes)):
            ax.grid(True, which='both', alpha=0.3)
            if x_log:
                ax.set_xscale('log')
            ax.set_xlim(f[0], f[-1])
            conv = self.mc_conv(key)
            color = MC_TRACE_COLORS[key]
            if key == 'GD':
                ax.set_ylabel(f"Group delay ({gd_unit})")
            else:
                ax.set_ylabel(f"{key} (dB)" if y_db else f"|{key}|")
                if y_db and key == 'S21':
                    pool = [conv(d.nominal['S21'])]
                    if d.runs['S21']:
                        with np.errstate(all='ignore'):
                            pool.append(np.nanmin(conv(np.array(d.runs['S21'])), axis=0))
                    ax.set_ylim(db_axis_bottom(*pool), 5)
                else:
                    ax.set_ylim(*([-60, 5] if y_db else [0, 1.05]))
                if y_db:
                    self.apply_db_scale(ax, key, [conv(d.nominal[key])] if d.nominal[key] is not None else [])
            for kind, fm in d.marker_lines:
                if f[0] <= fm <= f[-1]:
                    ax.axvline(fm, color='gray', linestyle=':' if kind == 'edge' else '--',
                               linewidth=0.9, alpha=0.8)
            if key == 'S21':
                ax.axhline(-3 if y_db else 1 / math.sqrt(2), color='red', linestyle='--',
                           linewidth=0.8, alpha=0.5)
            runs = d.runs[key]
            if key == 'GD' and not runs and n_runs:
                ax.text(0.5, 0.5, "Group delay was not selected when the run started -\n"
                                  "tick it and click Run again.", transform=ax.transAxes,
                        ha='center', va='center', color='gray')
            if runs:
                ys = conv(np.array(runs))
                if extremes:
                    with np.errstate(all='ignore'):
                        lo, hi = np.nanmin(ys, axis=0), np.nanmax(ys, axis=0)
                    ax.fill_between(f, lo, hi, color=color, alpha=0.12, linewidth=0)
                    hover_tag(ax.plot(f, lo, color=color, linewidth=1.1)[0], 'trials min')
                    hover_tag(ax.plot(f, hi, color=color, linewidth=1.1)[0], 'trials max')
                else:
                    mc_add_collection(ax, f, ys[:MC_MAX_DRAWN], color)
                ax._hover_extra = (lambda x, key=key, color=color: self.mc_hover_band(key, x, color)) \
                    if not extremes else None
            nom = d.nominal[key]
            if nom is not None:
                hover_tag(ax.plot(f, conv(nom), color=self.MC_NOM_COLOR, linewidth=1.7, zorder=5)[0],
                          'nominal')
            # limit lines of this panel
            panel_lims = [l for l in d.limits if (l['plot'] == 'gd') == (key == 'GD')
                          and (key == 'GD' or l['target'] == key)]
            for line in panel_lims:
                draw_limit_shape(ax, line, f, (lambda v: np.asarray(v, float) / self.mc_gd_scale)
                                 if key == 'GD' else lin, zorder=6)
            if key == 'GD':
                pool = [conv(nom)] if nom is not None else []
                if runs:
                    pool.append(np.ravel(conv(np.array(runs))))
                vals = np.concatenate([np.ravel(v) for v in pool]) if pool else np.array([])
                vals = vals[np.isfinite(vals)]
                if vals.size:
                    top = np.percentile(vals, 99.5)
                    ax.set_ylim(min(0.0, np.percentile(vals, 0.5)), top * 1.15 if top > 0 else 1)
            if i == 0:
                from matplotlib.lines import Line2D
                handles = [Line2D([], [], color=self.MC_NOM_COLOR, linewidth=1.7, label='nominal')]
                if n_runs or self.mc_running:
                    handles.append(Line2D([], [], color=color, linewidth=1.1,
                                          label='min / max' if extremes else 'Monte Carlo trials'))
                if d.limits:
                    handles.append(Line2D([], [], color=d.limits[0]['color'], linewidth=1.8,
                                          label='limit lines'))
                ax.legend(handles=handles, loc='lower left', fontsize=8)
                title = self.mc_title()
                if n_runs:
                    title += f" — {n_runs} trial{'s' if n_runs != 1 else ''}"
                    if extremes:
                        title += " (extremes)"
                    elif n_runs > MC_MAX_DRAWN:
                        title += f" (first {MC_MAX_DRAWN} drawn)"
                badge = bool(n_runs and d.limits)
                ax.set_title(title, fontsize=10 if badge else 11, fontweight='bold',
                             loc='left' if badge else 'center')
                if badge:
                    ly = d.limit_yield()
                    if ly is not None:
                        y_all = 100 * ly[1]
                        col = "#008a00" if y_all >= 99.95 else ("#d00000" if y_all < 90 else "#b06000")
                        t = ax.text(1.0, 1.012, f"Mask yield {y_all:.1f} %", transform=ax.transAxes,
                                    ha='right', va='bottom', fontsize=9, fontweight='bold', color=col,
                                    zorder=8, bbox=dict(boxstyle='round,pad=0.2', fc='white', ec=col,
                                                        lw=1.0))
                        t.set_in_layout(False)
        axes[-1].set_xlabel("Frequency (MHz)")
        self.mc_draw_markers()
        self.mc_layout()
    
    def mc_hover_band(self, key, x, color):
        """Live readout rows: lowest and highest of all the trials at frequency x"""
        d = self.mc_data
        if d is None or not d.runs.get(key):
            return []
        n = len(d.runs[key])
        cache = getattr(self, '_mc_band_cache', None)
        if not cache or cache[0] != (id(d), key, n, self.yscale_var.get(), self.mc_gd_scale):
            with np.errstate(all='ignore'):
                ys = self.mc_conv(key)(np.array(d.runs[key]))
                cache = ((id(d), key, n, self.yscale_var.get(), self.mc_gd_scale), np.nanmin(ys, axis=0), np.nanmax(ys, axis=0))
            self._mc_band_cache = cache
        f = np.asarray(d.f, float)
        if not (f[0] <= x <= f[-1]):
            return []
        lo, hi = float(np.interp(x, f, cache[1])), float(np.interp(x, f, cache[2]))
        return [(color, f'trials min ({n})', lo, None), (color, f'trials max ({n})', hi, None)]
    
    def mc_add_curves(self, first, last):
        """Add the trials first..last-1 to the plot while running"""
        last = min(last, MC_MAX_DRAWN)
        if self.mc_win is None or last <= first:
            return
        d = self.mc_data
        f = d.f
        for key, ax in self.mc_axes.items():
            runs = d.runs[key][first:last]
            if runs:
                mc_add_collection(ax, f, self.mc_conv(key)(np.array(runs)), MC_TRACE_COLORS[key])
        self.mc_canvas.draw()
    
    def mc_layout(self):
        if self.mc_win is None:
            return
        try:
            self.mc_fig.tight_layout(rect=(0, 0.03, 1, 1) if self.mc_display_var.get() == 'sens' else None)
        except Exception:
            pass
        self.mc_canvas.draw_idle()
    
    # ------------------------------------------------------------ Monte Carlo markers
    MC_MK_HINT = ("Double-click the plot to add a marker, drag a marker line to move it, "
                  "right-click it to remove it.")
    
    def mc_markers_from_main(self):
        """Markers of the main window as Monte Carlo markers (level markers on S21 / S11 stay
        level markers; their crossing frequency is what varies)"""
        out = []
        for it in getattr(self, '_marker_items', []):
            spec = it['spec']
            m = {'slot': it['k'], 'label': it['label'], 'colour': it['colour'], 'f': it.get('f')}
            if spec['kind'] == 'level' and spec['key'] in ('S21', 'S11'):
                m.update(kind='level', key=spec['key'], level=spec['level'], n=spec['n'] or 1,
                         desc=it['desc'])
            else:
                if it.get('f') is None:
                    continue
                m.update(kind='freq', desc=f"{it['f']:.6g} MHz")
            out.append(m)
        return out
    
    def mc_mk_reset(self, from_main=True):
        self.mc_mk = self.mc_markers_from_main() if from_main else []
        self.mc_mk_custom = not from_main
        self.mc_mk_refresh()
    
    def mc_mk_compute(self, only=None):
        """Nominal value and spread over the trials at every marker (exact recalculation)"""
        d = self.mc_data
        if d is None:
            return
        for m in self.mc_mk:
            if only is not None and m is not only:
                continue
            try:
                if m['kind'] == 'freq':
                    m['stats'] = d.values_at(m['f'])
                else:
                    nom, arr = d.crossing_at(m['key'], m['level'], m['n'])
                    m['stats'] = {'F': (nom, arr)}
                    m['f'] = nom if np.isfinite(nom) else m.get('f')
            except Exception as exc:          # a marker must never stop the window
                m['stats'] = None
                m['error'] = str(exc)
    
    def mc_mk_refresh(self, only=None):
        """Recompute the marker statistics, rewrite the Markers table and redraw the markers"""
        if self.mc_win is None:
            return
        self.mc_mk_compute(only)
        self.mc_mk_set_text(self.mc_mk_text())
        self.mc_draw_markers()
        self.mc_canvas.draw_idle()
    
    def mc_mk_text(self):
        d = self.mc_data
        if not self.mc_mk:
            return ("No markers.  " + self.MC_MK_HINT + "\n'From main window' copies the markers "
                    "of the main window (frequency and level markers).")
        n = d.n if d is not None else 0
        head = (f"Spread at the markers over {n} trial{'s' if n != 1 else ''}" if n else
                "Nominal values at the markers (run the analysis for the spread)")
        lines = [head + "  —  frequency markers: response at a fixed frequency; level markers: "
                        "frequency where the level is crossed", "",
                 f"{'':4}{'Set by':20}{'Quantity':18}{'nominal':>10}{'mean':>10}{'σ':>10}"
                 f"{'min':>10}{'max':>10}"]
        names = {'S21': 'S21 (dB)', 'S11': 'S11 (dB)', 'GD': 'Group delay (ns)', 'F': 'Frequency (MHz)'}
        for m in sorted(self.mc_mk, key=lambda m: m['slot']):
            st = m.get('stats')
            desc = m['desc'] if m['kind'] == 'level' else f"{m['f']:.6g} MHz"
            if not st:
                lines.append(f"{m['label']:4}{desc:20}" + (m.get('error') or "not available"))
                continue
            first = True
            for key, (nom, arr) in st.items():
                lab = f"{m['label']:4}{desc[:19]:20}" if first else " " * 24
                first = False
                fmt = (lambda v: f"{v:10.5g}") if key == 'F' else (
                    lambda v: f"{'< -100':>10}" if v < -100 else f"{v:10.3f}" if key == 'GD'
                    else f"{v:10.2f}")
                nom_t = f"{'not reached':>10}" if not np.isfinite(nom) else fmt(nom)
                vals = arr[np.isfinite(arr)]
                if vals.size == 0:
                    lines.append(f"{lab}{names[key]:18}{nom_t}")
                    if arr.size:
                        lines.append(" " * 24 + f"(not reached in any of the {arr.size} trials)")
                    continue
                sd = vals.std(ddof=1) if vals.size > 1 else 0.0
                txt = (f"{lab}{names[key]:18}{nom_t}{fmt(vals.mean())}{sd:10.4g}{fmt(vals.min())}"
                       f"{fmt(vals.max())}")
                if key == 'F' and np.isfinite(nom) and nom:
                    txt += f"  ({(vals.min() / nom - 1) * 100:+.2f} / {(vals.max() / nom - 1) * 100:+.2f} %)"
                elif np.isfinite(nom):
                    txt += f"  ({vals.min() - nom:+.3g} / {vals.max() - nom:+.3g})"
                lines.append(txt)
                missing = arr.size - vals.size
                if missing:
                    lines.append(" " * 24 + f"({missing} trial{'s' if missing != 1 else ''} without "
                                 f"the crossing, excluded)")
        lines += ["", self.MC_MK_HINT]
        return "\n".join(lines)
    
    def mc_mk_set_text(self, text):
        box = self.mc_mk_box
        box.configure(state='normal')
        box.delete('1.0', tk.END)
        box.insert('1.0', text)
        box.configure(state='disabled')
    
    def mc_draw_markers(self):
        """Marker lines and labels on the Monte Carlo plot, with the min-max spread: a bar
        at the marker frequency (frequency markers) or along the level (level markers)"""
        for a in getattr(self, 'mc_mk_art_all', []):
            try:
                a.remove()
            except Exception:
                pass
        self.mc_mk_art_all, self.mc_mk_art = [], {}
        if not self.mc_axes or self.mc_data is None:
            return
        d = self.mc_data
        f_lo, f_hi = d.f[0], d.f[-1]
        y_db = self.yscale_var.get() == "dB"
        conv = {'S21': (lambda v: v) if y_db else (lambda v: 10 ** (np.asarray(v, float) / 20)),
                'S11': (lambda v: v) if y_db else (lambda v: 10 ** (np.asarray(v, float) / 20)),
                'GD': lambda v: np.asarray(v, float) / self.mc_gd_scale}
        first_ax = next(iter(self.mc_axes.values()))
        placed = []
        for m in sorted(self.mc_mk, key=lambda m: m['slot']):
            fm, col = m.get('f'), m['colour']
            art = {'vl': [], 'lab': None, 'extra': []}
            keep = lambda a: (self.mc_mk_art_all.append(a), a)[1]
            if fm is None or not np.isfinite(fm) or not f_lo <= fm <= f_hi:
                self.mc_mk_art[m['slot']] = art
                continue
            for key, ax in self.mc_axes.items():
                art['vl'].append(keep(ax.axvline(fm, color=col, linestyle=':', linewidth=1.3, zorder=7)))
            st = m.get('stats') or {}
            if m['kind'] == 'freq':
                for key, ax in self.mc_axes.items():
                    if key not in st:
                        continue
                    nom, arr = st[key]
                    vals = arr[np.isfinite(arr)]
                    if vals.size:
                        art['extra'].append(keep(ax.plot([fm, fm], conv[key]([vals.min(), vals.max()]),
                                                         color=col, lw=6, alpha=0.4,
                                                         solid_capstyle='butt', zorder=8)[0]))
                    if np.isfinite(nom):
                        art['extra'].append(keep(ax.plot([fm], [conv[key](nom)], 'o', ms=5.5,
                                                         mfc='white', mec=col, mew=1.5, zorder=9)[0]))
            elif 'F' in st and m['key'] in self.mc_axes:
                ax = self.mc_axes[m['key']]
                nom, arr = st['F']
                vals = arr[np.isfinite(arr)]
                y = conv[m['key']](m['level'])
                art['extra'].append(keep(ax.axhline(y, color=col, linestyle=':', linewidth=0.9,
                                                    alpha=0.7, zorder=6)))
                if vals.size:
                    art['extra'].append(keep(ax.plot([vals.min(), vals.max()], [y, y], color=col, lw=6,
                                                     alpha=0.4, solid_capstyle='butt', zorder=8)[0]))
                    for fx in (vals.min(), vals.max()):
                        for a2 in self.mc_axes.values():
                            art['extra'].append(keep(a2.axvline(fx, color=col, linestyle='-',
                                                                linewidth=0.7, alpha=0.45, zorder=6)))
                art['extra'].append(keep(ax.plot([fm], [y], 'o', ms=5.5, mfc='white', mec=col,
                                                 mew=1.5, zorder=9)[0]))
            xf = first_ax.transAxes.inverted().transform(first_ax.transData.transform((fm, 0)))[0]
            row = 0
            while any(r == row and abs(xf - x0) < 0.045 for x0, r in placed):
                row += 1
            placed.append((xf, row))
            art['lab'] = keep(first_ax.annotate(
                m['label'], (fm, 1.0), xycoords=("data", "axes fraction"),
                xytext=(0, -3 - 14 * row), textcoords="offset points", ha="center", va="top",
                annotation_clip=False, fontsize=8, fontweight="bold", color=col, zorder=10,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=col, lw=0.8)))
            self.mc_mk_art[m['slot']] = art
    
    # ---- mouse: add / drag / remove Monte Carlo markers
    def mc_mk_axes_at(self, event):
        if event.x is None or not getattr(self, 'mc_axes', None):
            return None
        for ax in self.mc_axes.values():
            if ax.bbox.contains(event.x, event.y):
                return ax
        return None
    
    def mc_mk_hit(self, event):
        ax = self.mc_mk_axes_at(event)
        if ax is None:
            return None
        best = None
        for m in self.mc_mk:
            fm = m.get('f')
            if fm is None or not np.isfinite(fm) or not self.mc_mk_art.get(m['slot'], {}).get('vl'):
                continue
            dx = abs(ax.transData.transform((fm, 0))[0] - event.x)
            if dx <= self.MK_GRAB_PX and (best is None or dx < best[0]):
                best = (dx, m)
        return None if best is None else best[1]
    
    def mc_mk_freq(self, ax, event):
        f = ax.transData.inverted().transform((event.x, event.y))[0]
        d = self.mc_data
        return float(min(max(f, d.f[0]), d.f[-1]))
    
    def mc_mk_press(self, event):
        if (self.mc_data is None or self.mc_running or self.mk_toolbar_busy(getattr(self, 'mc_toolbar', None))):
            return
        ax = self.mc_mk_axes_at(event)
        if ax is None:
            return
        m = self.mc_mk_hit(event)
        if event.button == 3 and m is not None:
            self.mc_mk.remove(m)
            self.mc_mk_custom = True
            self.mc_mk_refresh()
            return
        if event.button != 1:
            return
        if event.dblclick and m is None:
            used = {mm['slot'] for mm in self.mc_mk}
            free = [k for k in range(MAX_MARKERS) if k not in used]
            if not free:
                self.mc_status.config(text="All six markers are in use; remove one first (right-click it).")
                return
            d = self.mc_data
            f = self.mk_round(self.mc_mk_freq(ax, event), d.f[0], d.f[-1])
            k = free[0]
            self.mc_mk.append({'slot': k, 'label': f"M{k + 1}", 'colour': MARKER_COLORS[k],
                               'kind': 'freq', 'f': f, 'desc': f"{f:.6g} MHz"})
            self.mc_mk_custom = True
            self.mc_mk_refresh(only=self.mc_mk[-1])
            self.mc_text_tabs.select(2)
            return
        if m is not None:
            self._mc_drag = {'m': m, 'ax': ax, 'f': m['f'], 'moved': False}
            self.mc_canvas.get_tk_widget().config(cursor='sb_h_double_arrow')
    
    def mc_mk_motion(self, event):
        drag = getattr(self, '_mc_drag', None)
        if drag is None:
            if self.mc_data is not None and not self.mk_toolbar_busy(getattr(self, 'mc_toolbar', None)):
                want = 'sb_h_double_arrow' if self.mc_mk_hit(event) is not None else ''
                w = self.mc_canvas.get_tk_widget()
                if str(w.cget('cursor')) != want:
                    w.config(cursor=want)
            return
        if event.x is None:
            return
        f = self.mc_mk_freq(drag['ax'], event)
        drag['f'], drag['moved'] = f, True
        art = self.mc_mk_art.get(drag['m']['slot'], {})
        for vl in art.get('vl', []):
            vl.set_xdata([f, f])
        for a in art.get('extra', []):
            a.set_visible(False)              # the spread is recalculated on release
        if art.get('lab') is not None:
            art['lab'].xy = (f, 1.0)
        self.mc_status.config(text=f"{drag['m']['label']}: {f:.6g} MHz — release to place the marker")
        self.mc_canvas.draw_idle()
    
    def mc_mk_release(self, event):
        drag = getattr(self, '_mc_drag', None)
        if drag is None:
            return
        self._mc_drag = None
        self.mc_canvas.get_tk_widget().config(cursor='')
        if not drag['moved']:
            return
        d = self.mc_data
        m = drag['m']
        f = self.mk_round(drag['f'], d.f[0], d.f[-1])
        was_level = m['kind'] == 'level'
        m.update(kind='freq', f=f, desc=f"{f:.6g} MHz")
        for k in ('key', 'level', 'n'):
            m.pop(k, None)
        self.mc_mk_custom = True
        self.mc_mk_refresh(only=m)
        self.mc_text_tabs.select(2)
        self.mc_status.config(text=f"{m['label']} moved to {f:.6g} MHz"
                                   + (" (now a frequency marker)" if was_level else "") + ".")
    
    # ------------------------------------------------------------ design save / recall
    DESIGN_FILE_TYPES = [("Filter design", "*.lcd"), ("JSON", "*.json"), ("All files", "*.*")]
    DESIGN_FORMAT = "RF Filter LC Designer design"
    # earlier names, still accepted when loading
    LEGACY_DESIGN_FORMATS = ("Filter L/C Calculator design", "RF Filter L/C Calculator design")
    
    def design_to_dict(self):
        """Everything needed to recreate the current design"""
        def q_out(v):
            return "inf" if v == math.inf else v
        return {
            "format": self.DESIGN_FORMAT,
            "version": 1,
            "saved": datetime.datetime.now().isoformat(timespec='seconds'),
            "prototype": {
                "filter_type": self.filter_type.get(),
                "order": self.filter_order.get(),
                "ripple_db": self.ripple_var.get(),
                "stopband_db": self.stopband_var.get(),
                "values": self.prototype_var.get(),
                "even_order_terminations": self.even_mode_var.get(),
                "terminations": self.terms_var.get(),
            },
            "input": {
                "impedance_ohm": self.impedance_var.get(),
                "cutoff_mhz": self.cutoff_var.get(),
                "center_mhz": self.center_freq_var.get(),
                "bandwidth_mhz": self.bandwidth_var.get(),
                "response": self.analyze_type.get(),
                "topology": self.topology_var.get(),
                "part_values": self.part_mode(),
            },
            "component_q": {
                "inductor_q": self.q_l_var.get().strip(),
                "capacitor_q": self.q_c_var.get().strip(),
                "individual": {name: q_out(q) for name, q in sorted(self.q_overrides.items())},
            },
            "tuning": {name: r for name, r in sorted(self.tune_ratio.items()) if abs(r - 1) > 1e-12},
            "edited_values": {name: [kind, v] for name, (kind, v) in sorted(self.value_overrides.items())},
            "markers": {
                "entries": [v.get().strip() for v in self.marker_vars],
                "level_trace": self.level_trace_var.get(),
                "level_db": self.level_db_var.get(),
            },
            "limit_lines": {
                "lines": [dict(l, points=[list(p) for p in l["points"]]) for l in self.valid_limits()],
                "file": self.limit_file or "",
                "description": self.limit_desc,
                "draw": self.show_limits_var.get(),
            },
            "monte_carlo": {
                "yield_s11_db": self.mc_spec_var.get(),
                "s11_band_mhz": [self.mc_band_lo_var.get(), self.mc_band_hi_var.get()],
                "test_limit_lines": self.mc_use_limits.get(),
                "sensitivity_view": self.mc_sens_view_var.get(),
                "sensitivity_value": self.mc_sens_value_var.get(),
                "default_tolerance_pct": self.mc_default_tol,
                "individual_tolerance_pct": dict(sorted(self.mc_tol.items())),
                "iterations": self.mc_iter_var.get(),
                "distribution": self.mc_dist_var.get(),
                "seed": self.mc_seed_var.get(),
                "display": self.mc_display_var.get(),
                "show": {k: v.get() for k, v in self.mc_show.items()},
            },
            "voltages_currents": self.stress_settings(),
            "plot": {
                "auto_range": self.auto_range_var.get(),
                "start_mhz": self.start_freq_var.get(),
                "stop_mhz": self.stop_freq_var.get(),
                "start_mult": self.mult_lo_var.get(),
                "stop_mult": self.mult_hi_var.get(),
                "sweep_mode": self.sweep_mode_var.get(),
                "sweep_points": self.sweep_points_var.get(),
                "sweep_step_mhz": self.sweep_step_var.get(),
                "db_scale": self.db_scale,
                "x_axis": self.xscale_var.get(),
                "magnitude": self.yscale_var.get(),
                "show": {k: v.get() for k, v in self.show_vars.items()},
            },
        }
    
    def apply_design_dict(self, d):
        """Restore a design saved by design_to_dict (missing items keep their current value)"""
        if d.get("format") not in (self.DESIGN_FORMAT,) + self.LEGACY_DESIGN_FORMATS:
            raise ValueError("This file is not an RF Filter LC Designer design file.")
        proto = d.get("prototype", {})
        inp = d.get("input", {})
        qd = d.get("component_q", {})
        plot = d.get("plot", {})
        
        def put(var, value):
            if value is not None:
                var.set(value)
        
        # Prototype selection (set ripple / stopband first; changing the type regenerates
        # the prototype, then the saved values are put back so Custom / edited values survive)
        put(self.ripple_var, proto.get("ripple_db"))
        put(self.even_mode_var, proto.get("even_order_terminations"))
        self.terms_var.set(proto.get("terminations", "double")
                           if proto.get("terminations") in ("double", "src", "load") else "double")
        put(self.stopband_var, proto.get("stopband_db"))
        put(self.filter_order, proto.get("order"))
        put(self.filter_type, proto.get("filter_type"))
        put(self.analyze_type, inp.get("response"))
        self.on_analyze_type_change()
        self.on_filter_type_change()
        put(self.prototype_var, proto.get("values"))
        
        # Input parameters
        put(self.impedance_var, inp.get("impedance_ohm"))
        put(self.cutoff_var, inp.get("cutoff_mhz"))
        put(self.center_freq_var, inp.get("center_mhz"))
        put(self.bandwidth_var, inp.get("bandwidth_mhz"))
        if inp.get("topology"):
            self.update_topology_choices()
            if inp["topology"] in COUPLED_TOPOLOGIES and self.analyze_type.get() != "Band-Pass":
                raise ValueError(f"Topology {inp['topology']} needs the Band-Pass response.")
            self.topology_var.set(inp["topology"])
        
        if inp.get("part_values") in PART_VALUE_MODES:
            self.parts_var.set({v: k for k, v in PART_MODE_OF.items()}[inp["part_values"]])
        
        # Component Q
        put(self.q_l_var, qd.get("inductor_q"))
        put(self.q_c_var, qd.get("capacitor_q"))
        self.q_overrides = {}
        self.value_overrides = {}        # part name -> (kind, exact value typed by the user)
        for name, q in qd.get("individual", {}).items():
            self.q_overrides[name] = math.inf if q in ("inf", None) else float(q)
        self.tune_ratio = {name: float(r) for name, r in d.get("tuning", {}).items()}
        self.value_overrides = {name: (kv[0], float(kv[1])) for name, kv in d.get("edited_values", {}).items()
                                if isinstance(kv, list) and len(kv) == 2 and kv[0] in ('L', 'C')}
        
        # Plot markers
        mk = d.get("markers", {})
        if mk:
            entries = list(mk.get("entries", []))[:MAX_MARKERS]
            for k, var in enumerate(self.marker_vars):
                var.set(entries[k] if k < len(entries) and entries[k] else "")
            if mk.get("level_trace") in MARKER_TRACES:
                self.level_trace_var.set(mk["level_trace"])
            put(self.level_db_var, mk.get("level_db"))
        
        # Limit lines saved with the design (they replace the current ones)
        ld = d.get("limit_lines")
        if ld:
            lines, skipped = [], 0
            for l in ld.get("lines", []):
                try:
                    lines.append(normalize_limit_line(l))
                except (ValueError, TypeError):
                    skipped += 1
            self.limit_lines = [dict(l, points=list(l["points"])) for l in lines]
            f = ld.get("file") or None
            self.limit_file = f if f and os.path.isfile(f) else None
            self.limit_desc = ld.get("description", "")
            self.limit_dirty = False
            self.show_limits_var.set(bool(ld.get("draw", True)))
            if self.lim_win is not None:
                self.lim_desc_var.set(self.limit_desc)
                self.lim_refresh_lines(select=0 if self.limit_lines else None)
                self.lim_show_file()
        
        # Monte Carlo settings
        mc = d.get("monte_carlo", {})
        if mc:
            self.mc_default_tol = float(mc.get("default_tolerance_pct", self.mc_default_tol))
            self.mc_tol = {k: float(v) for k, v in mc.get("individual_tolerance_pct", {}).items()}
            put(self.mc_iter_var, mc.get("iterations"))
            if mc.get("distribution") in dict(self.MC_DISTRIBUTIONS):
                self.mc_dist_var.set(mc["distribution"])
            put(self.mc_seed_var, mc.get("seed"))
            put(self.mc_spec_var, mc.get("yield_s11_db"))
            band = mc.get("s11_band_mhz")
            if isinstance(band, list) and len(band) == 2:
                self.mc_band_lo_var.set(band[0] or "")
                self.mc_band_hi_var.set(band[1] or "")
            if "test_limit_lines" in mc:
                self.mc_use_limits.set(bool(mc["test_limit_lines"]))
            if mc.get("sensitivity_view") in [v for _, v in MC_SENS_VIEWS]:
                self.mc_sens_view_var.set(mc["sensitivity_view"])
            if mc.get("sensitivity_value") in [v for _, v in MC_SENS_VALUES]:
                self.mc_sens_value_var.set(mc["sensitivity_value"])
            if mc.get("display") in ("all", "extremes", "sens"):
                self.mc_display_var.set(mc["display"])
            for k, v in mc.get("show", {}).items():
                if k in self.mc_show:
                    self.mc_show[k].set(bool(v))
            if self.mc_win is not None:
                self.mc_tol_entry_var.set(f"{self.mc_default_tol:g}")
        
        # Element voltage / current settings
        self.apply_stress_settings(d.get("voltages_currents"))
        
        # Plot settings
        if plot:
            put(self.auto_range_var, plot.get("auto_range"))
            put(self.start_freq_var, plot.get("start_mhz"))
            put(self.stop_freq_var, plot.get("stop_mhz"))
            put(self.mult_lo_var, plot.get("start_mult"))
            put(self.mult_hi_var, plot.get("stop_mult"))
            put(self.sweep_mode_var, plot.get("sweep_mode"))
            put(self.sweep_points_var, plot.get("sweep_points"))
            put(self.sweep_step_var, plot.get("sweep_step_mhz"))
            dbs = plot.get("db_scale")
            if isinstance(dbs, dict):
                for key in ('S21', 'S11'):
                    v = dbs.get(key) or {}
                    self.db_scale[key] = {'div': v.get('div'), 'top': v.get('top')}
                self.update_db_scale_label()
            put(self.xscale_var, plot.get("x_axis"))
            put(self.yscale_var, plot.get("magnitude"))
            for k, v in plot.get("show", {}).items():
                if k in self.show_vars:
                    self.show_vars[k].set(bool(v))
            self.update_range_widgets()
            self.sweep_entry.config(textvariable=self.sweep_step_var if self.sweep_mode_var.get() == "step"
                                    else self.sweep_points_var)
    
    def save_design(self, save_as=False):
        """Save the design to a .lcd file (JSON text)"""
        path = self.design_path
        if save_as or not path:
            ftype = self.filter_type.get().split()[0].lower()
            default = (f"{ftype}_{self.analyze_type.get().lower()}_n{self.filter_order.get()}.lcd")
            path = filedialog.asksaveasfilename(
                parent=self.root, title="Save filter design", defaultextension=".lcd",
                initialfile=os.path.basename(self.design_path) if self.design_path else default,
                filetypes=self.DESIGN_FILE_TYPES)
            if not path:
                return
        try:
            with open(path, 'w', encoding='utf-8') as fh:
                json.dump(self.design_to_dict(), fh, indent=2)
        except OSError as e:
            messagebox.showerror("Save Design", f"Could not save the design.\n\n{e}")
            return
        self.design_path = path
        self.root.title(app_title(os.path.basename(path)))
    
    def load_design(self, path=None):
        """Read a design file and recalculate"""
        if path is None:
            path = filedialog.askopenfilename(parent=self.root, title="Open filter design",
                                              filetypes=self.DESIGN_FILE_TYPES)
            if not path:
                return
        try:
            with open(path, 'r', encoding='utf-8') as fh:
                d = json.load(fh)
            if self.tune_win is not None:
                self.close_tune_window()
            self.apply_design_dict(d)
        except (OSError, ValueError, TypeError, AttributeError) as e:
            messagebox.showerror("Open Design", f"Could not read the design file.\n\n{e}")
            return
        self.design_path = path
        self.root.title(app_title(os.path.basename(path)))
        self.calculate()
    
    def show_spice_netlist(self, fmt="cir"):
        """Show the SPICE export of the displayed filter - a netlist (.cir) or an LTspice
        schematic (.asc), selectable - with Copy and Save buttons"""
        info = getattr(self, 'current_netlist_info', None)
        if info is None:
            messagebox.showinfo("SPICE Export", "Click 'Calculate & Analyze' first.")
            return
        
        def content(kind):
            if kind == "sch":
                return generate_usimmics_sch(info['arms'], info['impedance'], info['title'],
                                             info['sweep'], info.get('q_ref'),
                                             load_ohm=info.get('load_ohm'))
            if kind == "asc":
                return build_ltspice_asc(info['arms'], info['impedance'], info['title'], info['sweep'],
                                         info.get('q_ref'), load_ohm=info.get('load_ohm'))
            return generate_spice_netlist(info['arms'], info['impedance'],
                                          info['title'], info['sweep'], info.get('q_ref'),
                                          load_ohm=info.get('load_ohm'))
        
        labels = dict(SPICE_EXPORT_FORMATS)
        key_of = {v: k for k, v in SPICE_EXPORT_FORMATS}
        win = tk.Toplevel(self.root)
        win.title("SPICE Export")
        win.geometry("660x540")
        top = ttk.Frame(win, padding=(5, 5, 5, 0))
        top.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        ttk.Label(top, text="Format:").pack(side=tk.LEFT)
        fmt_var = tk.StringVar(value=labels.get(fmt, labels["cir"]))
        fmt_box = ttk.Combobox(top, textvariable=fmt_var, values=[v for _, v in SPICE_EXPORT_FORMATS],
                               state='readonly', width=24)
        fmt_box.pack(side=tk.LEFT, padx=5)
        hint = ttk.Label(top, text="", foreground='gray')
        hint.pack(side=tk.LEFT, padx=5)
        text = tk.Text(win, font=('Courier New', 10), wrap='none')
        scroll_y = ttk.Scrollbar(win, orient=tk.VERTICAL, command=text.yview)
        scroll_x = ttk.Scrollbar(win, orient=tk.HORIZONTAL, command=text.xview)
        text.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scroll_y.grid(row=1, column=1, sticky=(tk.N, tk.S))
        scroll_x.grid(row=2, column=0, sticky=(tk.W, tk.E))
        win.columnconfigure(0, weight=1)
        win.rowconfigure(1, weight=1)
        
        def current():
            return key_of[fmt_var.get()]
        
        def refresh(event=None):
            text.delete('1.0', tk.END)
            text.insert('1.0', content(current()))
            hint.config(text={"asc": "open in LTspice, then Run",
                              "sch": "open in uSimmics / QucsStudio, then Simulate"}.get(
                current(), "LTspice / ngspice / PSpice"))
        fmt_box.bind('<<ComboboxSelected>>', refresh)
        refresh()
        
        def copy():
            win.clipboard_clear()
            win.clipboard_append(text.get('1.0', 'end-1c'))
        
        def save():
            stem = os.path.splitext(info['file'])[0]
            if current() == "sch":
                path = filedialog.asksaveasfilename(
                    parent=win, title="Save uSimmics schematic", initialfile=stem + ".sch",
                    defaultextension=".sch",
                    filetypes=[("uSimmics / QucsStudio schematic", "*.sch"), ("All files", "*.*")])
            elif current() == "asc":
                path = filedialog.asksaveasfilename(
                    parent=win, title="Save LTspice schematic", initialfile=stem + ".asc",
                    defaultextension=".asc",
                    filetypes=[("LTspice schematic", "*.asc"), ("All files", "*.*")])
            else:
                path = filedialog.asksaveasfilename(
                    parent=win, title="Save SPICE netlist", initialfile=stem + ".cir",
                    defaultextension=".cir",
                    filetypes=[("SPICE netlist", "*.cir *.net *.sp *.spi"), ("All files", "*.*")])
            if path:
                # LTspice reads plain ASCII; the netlist is ASCII anyway
                with open(path, 'w', encoding='ascii', errors='replace', newline='\n') as f:
                    f.write(text.get('1.0', 'end-1c'))
        
        buttons = ttk.Frame(win, padding=5)
        buttons.grid(row=3, column=0, columnspan=2, sticky=tk.E)
        ttk.Button(buttons, text="Copy", command=copy).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons, text="Save As...", command=save).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons, text="Close", command=win.destroy).pack(side=tk.LEFT, padx=5)
    
    # ------------------------------------------------------------------
    # Step Response tab: step / impulse / carrier-step (RF envelope) of the design
    # ------------------------------------------------------------------
    STEP_COLORS = {'S21': '#1f77b4', 'S11': '#d62728', 'S22': '#2ca02c'}
    
    def build_step_tab(self, parent):
        self.step_src = None          # design to analyze (set after every analysis)
        self.step_dirty = True
        self.step_after_id = None
        self.step_last = None         # last computed traces (CSV export, cursor readout)
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        
        bar = ttk.LabelFrame(parent, text="Time-Domain Settings", padding="5")
        bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Row 0: input signal
        r0 = ttk.Frame(bar)
        r0.grid(row=0, column=0, sticky=tk.W)
        ttk.Label(r0, text="Input:").pack(side=tk.LEFT, padx=5)
        self.step_mode = tk.StringVar(value="step")
        for val, txt in (("step", "Step"), ("impulse", "Impulse"),
                         ("carrier", "Carrier step (RF envelope)")):
            ttk.Radiobutton(r0, text=txt, variable=self.step_mode, value=val,
                            command=self.step_settings_changed).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Label(r0, text="Carrier (MHz):").pack(side=tk.LEFT, padx=(8, 2))
        self.step_f0_var = tk.StringVar(value="")
        self.step_entry(r0, self.step_f0_var, 9).pack(side=tk.LEFT)
        self.step_f0_hint = ttk.Label(r0, text="(blank = auto)", foreground='gray')
        self.step_f0_hint.pack(side=tk.LEFT, padx=6)
        
        # Row 1: traces and display options
        r1 = ttk.Frame(bar)
        r1.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(r1, text="Show:").pack(side=tk.LEFT, padx=5)
        self.step_show = {}
        for key, default in (('S21', True), ('S11', True), ('S22', False)):
            var = tk.BooleanVar(value=default)
            self.step_show[key] = var
            ttk.Checkbutton(r1, text=key, variable=var,
                            command=self.step_settings_changed).pack(side=tk.LEFT, padx=4)
        self.step_tdr = tk.BooleanVar(value=True)
        self.step_norm = tk.BooleanVar(value=False)
        self.step_rf = tk.BooleanVar(value=False)
        self.step_exact = tk.BooleanVar(value=True)
        for var, txt in ((self.step_tdr, "TDR impedance"),
                         (self.step_norm, "Normalize S21"),
                         (self.step_rf, "RF waveform"),
                         (self.step_exact, "Exact overlay")):
            ttk.Checkbutton(r1, text=txt, variable=var,
                            command=self.step_settings_changed).pack(side=tk.LEFT, padx=(10, 0))
        
        # Row 2: transform and time axis
        r2 = ttk.Frame(bar)
        r2.grid(row=2, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(r2, text="Window:").pack(side=tk.LEFT, padx=(5, 2))
        self.step_window_var = tk.StringVar(value="hann")
        cb = ttk.Combobox(r2, textvariable=self.step_window_var, values=list(TD_WINDOWS),
                          state='readonly', width=9)
        cb.pack(side=tk.LEFT)
        cb.bind('<<ComboboxSelected>>', lambda e: self.step_settings_changed())
        ttk.Label(r2, text="Kaiser β:").pack(side=tk.LEFT, padx=(8, 2))
        self.step_beta_var = tk.StringVar(value="6")
        self.step_entry(r2, self.step_beta_var, 4).pack(side=tk.LEFT)
        ttk.Label(r2, text="Zero-pad ×").pack(side=tk.LEFT, padx=(8, 2))
        self.step_up_var = tk.StringVar(value="2")
        self.step_entry(r2, self.step_up_var, 3).pack(side=tk.LEFT)
        ttk.Label(r2, text="Settling ±%:").pack(side=tk.LEFT, padx=(10, 2))
        self.step_settle_var = tk.StringVar(value="1")
        self.step_entry(r2, self.step_settle_var, 4).pack(side=tk.LEFT)
        
        # Row 3: time axis and actions
        r3 = ttk.Frame(bar)
        r3.grid(row=3, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(r3, text="Time from (ns):").pack(side=tk.LEFT, padx=(5, 2))
        self.step_tmin_var = tk.StringVar(value="")
        self.step_entry(r3, self.step_tmin_var, 8).pack(side=tk.LEFT)
        ttk.Label(r3, text="to:").pack(side=tk.LEFT, padx=(6, 2))
        self.step_tmax_var = tk.StringVar(value="")
        self.step_entry(r3, self.step_tmax_var, 8).pack(side=tk.LEFT)
        ttk.Label(r3, text="(blank = auto)", foreground='gray').pack(side=tk.LEFT, padx=(4, 10))
        ttk.Button(r3, text="Update", command=self.step_update).pack(side=tk.LEFT, padx=2)
        ttk.Button(r3, text="Save Figure...", command=self.step_save_fig).pack(side=tk.LEFT, padx=2)
        ttk.Button(r3, text="Export CSV...", command=self.step_export_csv).pack(side=tk.LEFT, padx=2)
        ttk.Button(r3, text="Copy Results", command=self.step_copy_results).pack(side=tk.LEFT, padx=2)
        
        # Plot (left) and results (right)
        body = ttk.PanedWindow(parent, orient=tk.HORIZONTAL)
        body.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        plot_frame = ttk.LabelFrame(body, text="Time Response", padding="5")
        plot_frame.columnconfigure(0, weight=1)
        plot_frame.rowconfigure(0, weight=1)
        res_frame = ttk.LabelFrame(body, text="Results", padding="5")
        res_frame.columnconfigure(0, weight=1)
        res_frame.rowconfigure(0, weight=1)
        body.add(plot_frame, weight=1)
        body.add(res_frame, weight=0)
        
        self.step_fig = Figure(figsize=(5.5, 5), dpi=100)
        self.step_canvas = FigureCanvasTkAgg(self.step_fig, master=plot_frame)
        self.step_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tb_frame = ttk.Frame(plot_frame)
        tb_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        NavigationToolbar2Tk(self.step_canvas, tb_frame).update()
        self.step_cursor = ttk.Label(plot_frame, text="Hover over plot for cursor values",
                                     relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 9))
        self.step_cursor.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=2)
        self.step_canvas.mpl_connect('motion_notify_event', self.step_on_mouse_move)
        self.step_live = LiveReadout(self.step_canvas,
                                     lambda: self.step_fig.axes if self.step_last is not None else [])
        self.step_canvas.mpl_connect('resize_event', lambda e: self.step_relayout())
        
        self.step_text = tk.Text(res_frame, width=34, height=10, wrap=tk.NONE,
                                 font=(self.mono_family(), 9), state=tk.DISABLED)
        sy = ttk.Scrollbar(res_frame, orient=tk.VERTICAL, command=self.step_text.yview)
        sx = ttk.Scrollbar(res_frame, orient=tk.HORIZONTAL, command=self.step_text.xview)
        self.step_text.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        self.step_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        sy.grid(row=0, column=1, sticky=(tk.N, tk.S))
        sx.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.step_placeholder("Click 'Calculate & Analyze' to analyze a design")
    
    def step_entry(self, parent, var, width):
        e = ttk.Entry(parent, textvariable=var, width=width)
        e.bind('<Return>', lambda ev: self.step_update())
        e.bind('<FocusOut>', lambda ev: self.step_settings_changed())
        return e
    
    def step_visible(self):
        try:
            return self.main_tabs.select() == str(self.step_tab)
        except tk.TclError:
            return False
    
    def on_main_tab_changed(self, event=None):
        if self._tab_visible(self.sch_tab) and self.sch_dirty:
            self.sch_tab_update()
        if self.step_visible() and self.step_dirty:
            self.step_update()
        if self.smith_tab_visible() and self.smith_tab_dirty:
            self.smith_tab_update()
        if self._tab_visible(self.gd_tab) and self.gd_tab_dirty:
            self.gd_tab_update()
        if self._tab_visible(self.sp_tab) and self.sp_tab_dirty:
            self.sp_tab_update()
    
    def step_set_source(self, **kw):
        """Called after every analysis (and every Tune step): new design for the time response"""
        if 'arms' in kw and len(kw) == 1:
            if self.step_src is None:
                return
            self.step_src = dict(self.step_src, arms=kw['arms'])
        else:
            self.step_src = kw
        self.step_settings_changed(delay=60)
    
    def step_settings_changed(self, delay=150):
        self.step_dirty = True
        if not self.step_visible():
            return
        if self.step_after_id is not None:
            self.root.after_cancel(self.step_after_id)
        self.step_after_id = self.root.after(delay, self.step_update)
    
    def step_relayout(self):
        try:
            self.step_fig.tight_layout()
        except Exception:
            pass
    
    def step_placeholder(self, msg):
        self.step_fig.clear()
        ax = self.step_fig.add_subplot(111)
        ax.set_title('Step Response', fontsize=11, fontweight='bold')
        ax.set_xlabel('Time (ns)', fontsize=10)
        ax.grid(True, alpha=0.3)
        ax.tick_params(labelleft=False, labelbottom=False)
        ax.text(0.5, 0.5, msg, transform=ax.transAxes, ha='center', va='center',
                fontsize=10, color='gray')
        self.step_fig.tight_layout()
        self.step_canvas.draw_idle()
        self.step_last = None
        self.step_set_text("")
    
    def step_set_text(self, text):
        self.step_text.config(state=tk.NORMAL)
        self.step_text.delete('1.0', tk.END)
        self.step_text.insert(tk.END, text)
        self.step_text.config(state=tk.DISABLED)
    
    @staticmethod
    def step_num(var, default, cast=float):
        s = var.get().strip()
        if not s:
            return default
        try:
            return cast(s)
        except ValueError:
            return default
    
    def step_default_carrier(self, src):
        """Carrier frequency (Hz) used when the entry is blank"""
        r, fc = src['response'], src['fc']
        if r in ("Band-Pass", "Band-Stop"):
            return fc                                  # center frequency
        return 0.5 * fc if r == "Low-Pass" else 2.0 * fc
    
    @staticmethod
    def exact_arms(arms):
        """Copy of the arms with every part at its exact (calculated) value"""
        arms_x = copy.deepcopy(arms)
        for arm in arms_x:
            for lf in _leaves(arm['net']):
                if lf.get('exact') is not None:
                    lf['value'] = lf['exact']
        return arms_x
    
    def step_update(self):
        if self.step_after_id is not None:
            try:
                self.root.after_cancel(self.step_after_id)
            except tk.TclError:
                pass
            self.step_after_id = None
        self.step_dirty = False
        src = self.step_src
        if src is None:
            self.step_placeholder("Click 'Calculate & Analyze' to analyze a design")
            return
        mode = self.step_mode.get()
        keys = [k for k in ('S21', 'S11', 'S22') if self.step_show[k].get()]
        if not keys:
            self.step_placeholder("Select S21, S11 or S22")
            return
        window = self.step_window_var.get()
        beta = self.step_num(self.step_beta_var, 6.0)
        up = min(16, max(1, self.step_num(self.step_up_var, 2, lambda s: int(float(s)))))
        tol = max(1e-4, self.step_num(self.step_settle_var, 1.0) / 100.0)
        f0 = self.step_num(self.step_f0_var, None)
        f0 = f0 * 1e6 if f0 else self.step_default_carrier(src)
        self.step_f0_hint.config(text=f"(blank = auto: {self.step_default_carrier(src) / 1e6:g} MHz)")
        z0, z_load = src['z0'], src['z_load']
        single = isinstance(z_load, SingleTerm)
        band = dict(fc=src['fc'], f1=src.get('f1'), f2=src.get('f2'))
        self.root.config(cursor='watch')
        self.root.update_idletasks()
        try:
            res = time_response(src['arms'], z0, z_load, src['response'], mode=mode, keys=keys,
                                f0=f0, window=window, beta=beta, upsample=up, **band)
            res_x = None
            if self.step_exact.get() and src.get('parts_mode', 'exact') != 'exact':
                res_x = time_response(self.exact_arms(src['arms']), z0, z_load, src['response'],
                                      mode=mode, keys=keys, f0=f0, window=window, beta=beta,
                                      upsample=up, record=res['record'], **band)
        except Exception as exc:
            self.root.config(cursor='')
            self.step_placeholder(f"Could not calculate the time response:\n{exc}")
            return
        finally:
            self.root.config(cursor='')
        
        t = res['t']
        carrier = mode == 'carrier'
        tdr = self.step_tdr.get() and mode == 'step'
        norm = self.step_norm.get() and mode != 'impulse'
        
        def values(tr, key):
            """(curve, settled value, unit) of one trace as plotted"""
            if mode == 'impulse':
                return tr['impulse'].real * 1e-9, 0.0, "1/ns"
            if carrier:
                y, fin = np.abs(tr['step']), abs(tr['final'])
                if key == 'S21' and norm and fin > 1e-9:
                    return y / fin, 1.0, "normalized"
                return y, fin, "|envelope|"
            y, fin = tr['step'].real, float(np.real(tr['final']))
            if key != 'S21':
                if tdr:
                    zr = z0 * (1 + np.clip(y, -0.999, 0.999)) / (1 - np.clip(y, -0.999, 0.999))
                    fz = z0 * (1 + fin) / (1 - fin) if abs(fin) < 0.999 else math.inf
                    return zr, fz, "Ω"
                return y, fin, "ρ"
            if norm and abs(fin) > 1e-9:
                return y / fin, 1.0, "normalized"
            return y, fin, "V/V"
        
        traces = []
        for key in keys:
            y, fin, unit = values(res['traces'][key], key)
            yx = values(res_x['traces'][key], key)[0] if res_x is not None else None
            traces.append({'key': key, 'y': y, 'final': fin, 'unit': unit, 'y_exact': yx,
                           'raw': res['traces'][key]})
        
        # Time window: user entries (ns) or until the responses have settled
        span_end = t[-1] * 0.95
        ends = []
        for tr in traces:
            fin = tr['final'] if np.isfinite(tr['final']) else 0.0
            yy = tr['y'] if np.all(np.isfinite(tr['y'])) else np.nan_to_num(tr['y'])
            if tr['unit'] == "Ω":                   # settle on the reflection, not the ohms
                yy, fin = tr['raw']['step'].real, float(np.real(tr['raw']['final']))
            e = td_activity_end(t, yy, fin, 0.01)
            if e is not None:
                ends.append(e)
        tmax_auto = min(1.3 * max(ends), span_end) if ends else 0.2 * t[-1]
        if tmax_auto <= 0:
            tmax_auto = 0.2 * t[-1]
        tmax = self.step_num(self.step_tmax_var, tmax_auto * 1e9) * 1e-9
        tmin = self.step_num(self.step_tmin_var, -0.05 * tmax * 1e9) * 1e-9
        if tmax <= tmin:
            tmin, tmax = -0.05 * tmax_auto, tmax_auto
        unit_t, scale_t = (("ps", 1e12) if max(abs(tmin), abs(tmax)) < 2e-9 else
                           ("ns", 1e9) if max(abs(tmin), abs(tmax)) < 2e-6 else ("µs", 1e6))
        
        # Panels: transmission and reflections
        trans = [tr for tr in traces if tr['key'] == 'S21']
        refl = [tr for tr in traces if tr['key'] != 'S21']
        panels = (['trans'] if trans else []) + (['refl'] if refl else [])
        fig = self.step_fig
        fig.clear()
        axs = fig.subplots(len(panels), 1, sharex=True, squeeze=False)[:, 0]
        axes = dict(zip(panels, axs))
        sel = (t >= tmin - 0.02 * (tmax - tmin)) & (t <= tmax + 0.02 * (tmax - tmin))
        ts = t[sel]
        name = {'step': "step", 'impulse': "impulse", 'carrier': "carrier step envelope"}[mode]
        for tr in traces:
            ax = axes['trans' if tr['key'] == 'S21' else 'refl']
            c = self.STEP_COLORS[tr['key']]
            if carrier and tr['key'] == 'S21' and self.step_rf.get():
                tw, yw = self.step_rf_waveform(t, tr['raw']['step'], f0, tmin, tmax,
                                               1.0 / abs(tr['raw']['final'])
                                               if tr['unit'] == "normalized" else 1.0)
                tw, yw = td_decimate(tw, yw)
                ax.plot(tw * scale_t, yw, color=c, lw=0.5, alpha=0.45, label="S21 RF output")
            if tr['y_exact'] is not None:
                tx, yx = td_decimate(ts, tr['y_exact'][sel])
                ax.plot(tx * scale_t, yx, '--', color=c, lw=1.0, alpha=0.6,
                        label=f"{tr['key']} exact values")
            tt, yy = td_decimate(ts, tr['y'][sel])
            ax.plot(tt * scale_t, yy, color=c, lw=1.4, label=f"{tr['key']} {name}")
            if mode != 'impulse' and np.isfinite(tr['final']) and tr['unit'] != "Ω":
                ax.axhline(tr['final'], color=c, ls=':', lw=0.9, alpha=0.7)
            if carrier and tr['key'] == 'S21' and self.step_rf.get():
                ax.plot(tt * scale_t, -yy, color=c, lw=1.0, alpha=0.6)
        for key, ax in axes.items():
            ax.set_xlim(tmin * scale_t, tmax * scale_t)
            ax.grid(True, alpha=0.3)
            ax.legend(loc='best', fontsize=8)
            self.step_autoscale(ax, tmin * scale_t, tmax * scale_t)
            if key == 'trans':
                ax.set_ylabel({"1/ns": "h(t) (1/ns)", "normalized": "S21 (normalized)",
                               "|envelope|": "S21 envelope", "V/V": "S21 step"}[trans[0]['unit']],
                              fontsize=10)
                ax.set_title(f"Transmission {name}", fontsize=10, fontweight='bold')
            else:
                u = refl[0]['unit']
                ax.set_ylabel({"Ω": "TDR impedance (Ω)", "ρ": "Reflected step (ρ)",
                               "1/ns": "h(t) (1/ns)", "|envelope|": "|ρ| envelope",
                               "normalized": "|ρ| envelope"}[u], fontsize=10)
                ax.set_title("TDR impedance" if u == "Ω" else f"Reflection {name}",
                             fontsize=10, fontweight='bold')
                if u == "Ω":
                    ax.axhline(z0, color='gray', ls=':', lw=0.9)
                    lo, hi = ax.get_ylim()          # an open / short end would stretch the axis
                    ax.set_ylim(max(lo, -0.05 * z0), min(hi, 6 * z0))
        axs[-1].set_xlabel(f"Time ({unit_t})", fontsize=10)
        info = (f"{src['title']}\nwindow {window}" + (f" (β={beta:g})" if window == 'kaiser' else "")
                + f", zero-pad ×{up}" + (f", carrier {f0 / 1e6:g} MHz" if carrier else ""))
        fig.suptitle(info, fontsize=8.5, color='#444')
        try:
            fig.tight_layout()
        except Exception:
            pass
        self.step_canvas.draw_idle()
        
        self.step_last = {'t': t, 'traces': traces, 'tlim': (tmin, tmax), 'mode': mode,
                          'scale_t': scale_t, 'unit_t': unit_t, 'axes': axes, 'f0': f0}
        self.step_set_text(self.step_results_text(src, res, traces, mode, tol, f0, single))
    
    @staticmethod
    def step_rf_waveform(t, g, f0, tmin, tmax, scale=1.0, max_points=400000):
        """Real RF output Re{exp(j w0 t) g(t)} on a grid fine enough for the carrier"""
        n = int(min(max_points, max(2000, 24 * f0 * (tmax - tmin))))
        tw = np.linspace(tmin, tmax, n)
        gw = np.interp(tw, t, g.real) + 1j * np.interp(tw, t, g.imag)
        return tw, scale * np.real(np.exp(2j * np.pi * f0 * tw) * gw)
    
    @staticmethod
    def step_autoscale(ax, x0, x1):
        lo, hi = np.inf, -np.inf
        for ln in ax.get_lines():
            x, y = ln.get_xdata(), ln.get_ydata()
            if len(x) < 3:
                continue
            x, y = np.asarray(x, float), np.asarray(y, float)
            s = (x >= x0) & (x <= x1) & np.isfinite(y)
            if s.any():
                lo, hi = min(lo, y[s].min()), max(hi, y[s].max())
        for ln in ax.get_lines():          # final-value lines stay in view
            y = np.asarray(ln.get_ydata(), float)
            if len(y) == 2 and np.isfinite(y).all():
                lo, hi = min(lo, y.min()), max(hi, y.max())
        if np.isfinite(lo) and np.isfinite(hi):
            pad = 0.06 * (hi - lo) if hi > lo else max(abs(hi) * 0.05, 1e-3)
            ax.set_ylim(lo - pad, hi + pad)
    
    def step_results_text(self, src, res, traces, mode, tol, f0, single):
        import textwrap
        L = textwrap.wrap(src['title'], 33) + [""]
        
        def ft(x):
            return "≈ 0" if (x is not None and abs(x) < res['dt']) else fmt_time(x)
        if mode == 'carrier':
            L.append(f"Input: cos(2π·{f0 / 1e6:g} MHz·t), t ≥ 0")
        else:
            L.append(f"Input: unit {mode} at t = 0")
        if single:
            L.append("S21 = normalized transfer (singly terminated)")
        L.append("")
        for tr in traces:
            key, raw = tr['key'], tr['raw']
            t = self.step_last['t']
            if mode == 'impulse':
                h = raw['impulse'].real
                i = int(np.argmax(np.abs(h)))
                L.append(f"{key} impulse response")
                L.append(f"  peak        {h[i] * 1e-9:+.4g} /ns")
                L.append(f"  at          {ft(t[i])}")
                L.append(f"  area (DC)   {np.real(raw['final']):+.4f}")
                L.append("")
                continue
            if mode == 'carrier':
                y, fin = np.abs(raw['step']), abs(raw['final'])
                db = 20 * math.log10(max(fin, 1e-12))
                L.append(f"{key} envelope (carrier {f0 / 1e6:g} MHz)")
                L.append(f"  final       {fin:.4f}" + (f" ({db:.2f} dB)" if fin > 1e-9 else " (null)"))
            else:
                y, fin = raw['step'].real, float(np.real(raw['final']))
                L.append(f"{key} step response")
                if key == 'S21':
                    L.append(f"  final (DC)  {fin:+.4f}")
                else:
                    z = src['z0'] * (1 + fin) / (1 - fin) if abs(fin) < 0.999 else math.inf
                    ztxt = f"{z:.4g} Ω" if np.isfinite(z) else "∞"
                    if fin <= -0.999:
                        ztxt = "0 Ω"
                    L.append(f"  final ρ     {fin:+.4f} (Z {ztxt})")
                    if self.step_tdr.get() and mode == 'step':
                        zs = tr['y'][t >= 0]
                        L.append(f"  Z range     {np.nanmin(zs):.4g} .. {np.nanmax(zs):.4g} Ω")
            if key == 'S21' or mode == 'carrier':
                m = td_metrics(t, y, fin, tol)
                if m is None:
                    L.append("  (no response)")
                elif m['kind'] == 'peak':
                    e = td_activity_end(t, y, fin, tol)
                    L.append(f"  settles to  0")
                    L.append(f"  peak        {m['peak']:+.4f} at {ft(m['t_peak'])}")
                    L.append(f"  ±{tol * 100:g}% of peak after {ft(e)}")
                else:
                    L.append(f"  delay 50%   {ft(m['delay'])}")
                    L.append(f"  rise 10-90% {ft(m['rise'])}")
                    L.append(f"  overshoot   {m['overshoot']:.2f} %" +
                             (f" at {ft(m['t_peak'])}" if m['overshoot'] > 0.005 else ""))
                    st = m['settle']
                    L.append(f"  settle ±{tol * 100:g}%  " +
                             (ft(st) if st is not None else "beyond the record"))
            L.append("")
        L.append(f"Record {fmt_time(res['record'])}, Δt {fmt_time(res['dt'])}")
        if mode == 'carrier':
            L.append(f"Spectrum {(f0 - (res['fmax'] - f0)) / 1e6:g}..{res['fmax'] / 1e6:g} MHz")
        else:
            L.append(f"Spectrum DC..{res['fmax'] / 1e6:g} MHz")
        L.append(f"Δf {res['df'] / 1e6:.4g} MHz")
        if res['limited']:
            L += ["Note: record limited by the", "point count; late ringing may", "wrap around."]
        return "\n".join(L)
    
    def step_on_mouse_move(self, event):
        last = self.step_last
        if last is None or event.inaxes is None or event.xdata is None:
            if event.inaxes is None:
                self.step_cursor.config(text="Hover over plot for cursor values")
            return
        t = last['t']
        x = event.xdata / last['scale_t']
        i = int(np.argmin(np.abs(t - x)))
        parts = [f"t = {t[i] * last['scale_t']:.5g} {last['unit_t']}"]
        for tr in last['traces']:
            v = tr['y'][i]
            u = tr['unit']
            unit = {"Ω": " Ω", "1/ns": " /ns"}.get(u, "")
            parts.append(f"{tr['key']}: {v:.5g}{unit}")
        self.step_cursor.config(text="  |  ".join(parts))
    
    def step_save_fig(self):
        if self.step_last is None:
            return
        p = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png",
                                         filetypes=[("PNG", "*.png"), ("PDF", "*.pdf"),
                                                    ("SVG", "*.svg")])
        if p:
            self.step_fig.savefig(p, dpi=150)
    
    def step_export_csv(self):
        last = self.step_last
        if last is None:
            return
        p = filedialog.asksaveasfilename(parent=self.root, defaultextension=".csv",
                                         filetypes=[("CSV", "*.csv")])
        if not p:
            return
        tmin, tmax = last['tlim']
        t = last['t']
        sel = (t >= tmin) & (t <= tmax)
        keys = [tr['key'] for tr in last['traces']]
        with open(p, 'w', encoding='utf-8') as f:
            f.write("# " + (self.step_src or {}).get('title', '') + "\n")
            f.write(f"# {last['mode']} response" +
                    (f", carrier {last['f0'] / 1e6:g} MHz" if last['mode'] == 'carrier' else "") + "\n")
            f.write("time_s," + ",".join(f"{tr['key']}_{tr['unit'].replace('/', 'per').replace('|', '')}"
                                          for tr in last['traces']) + "\n")
            cols = [tr['y'][sel] for tr in last['traces']]
            for k, tv in enumerate(t[sel]):
                f.write(f"{tv:.6e}," + ",".join(f"{c[k]:.6g}" for c in cols) + "\n")
    
    def step_copy_results(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.step_text.get('1.0', 'end-1c'))
    
    # ------------------------------------------------------------------
    # Element voltages and currents (component stress)
    # ------------------------------------------------------------------
    STRESS_COLS = (('Part', 40), ('Type', 84), ('Value', 76), ('Vpk', 66), ('Vrms', 66),
                   ('fV', 62), ('Ipk', 70), ('Irms', 70), ('fI', 62), ('Ploss', 68), ('fP', 62))
    STRESS_HEAD = {'Part': 'Part', 'Type': 'Type', 'Value': 'Value', 'Vpk': 'V peak', 'Vrms': 'V rms',
                   'fV': 'at (MHz)', 'Ipk': 'I peak', 'Irms': 'I rms', 'fI': 'at (MHz)',
                   'Ploss': 'Loss (W)', 'fP': 'at (MHz)'}
    
    def init_stress_state(self):
        self.stress_win = None
        self.stress_mk = []              # markers of the voltage / current plot
        self.stress_mk_custom = False    # True once changed in that window
        self.stress_mk_art = {}
        self._stress_drag = None
        self.stress_power_var = tk.StringVar(value="1")
        self.stress_unit_var = tk.StringVar(value="W")
        self.stress_load_mode = tk.StringVar(value="design")    # design / impedance / file
        self.stress_r_var = tk.StringVar(value="50")
        self.stress_x_var = tk.StringVar(value="0")
        self.stress_file_var = tk.StringVar(value="")
        self.stress_flo_var = tk.StringVar(value="")
        self.stress_fhi_var = tk.StringVar(value="")
        self.stress_ts = None             # TouchstoneLoad of the chosen file
        self.stress_rows = []
        self.stress_data = None
    
    def stress_settings(self):
        return {"power": self.stress_power_var.get(), "unit": self.stress_unit_var.get(),
                "load": self.stress_load_mode.get(), "r_ohm": self.stress_r_var.get(),
                "x_ohm": self.stress_x_var.get(), "touchstone": self.stress_file_var.get(),
                "range_mhz": [self.stress_flo_var.get(), self.stress_fhi_var.get()]}
    
    def apply_stress_settings(self, st):
        if not st:
            return
        for var, key in ((self.stress_power_var, "power"), (self.stress_r_var, "r_ohm"),
                         (self.stress_x_var, "x_ohm"), (self.stress_file_var, "touchstone")):
            if st.get(key) is not None:
                var.set(str(st[key]))
        if st.get("unit") in ("W", "dBm"):
            self.stress_unit_var.set(st["unit"])
        if st.get("load") in ("design", "impedance", "file"):
            self.stress_load_mode.set(st["load"])
        rng = st.get("range_mhz")
        if isinstance(rng, list) and len(rng) == 2:
            self.stress_flo_var.set(rng[0] or "")
            self.stress_fhi_var.set(rng[1] or "")
        self.stress_ts = None
    
    def open_stress_window(self):
        """Window for the voltages across and currents through the filter parts"""
        if getattr(self, 'current_netlist_info', None) is None:
            messagebox.showinfo("Voltages & currents", "Click 'Calculate & Analyze' first.")
            return
        if self.stress_win is not None:
            self.stress_win.lift()
            return
        win = tk.Toplevel(self.root)
        win.title("Element voltages and currents")
        win.geometry("1280x820+50+10")
        win.protocol("WM_DELETE_WINDOW", self.close_stress_window)
        self.stress_win = win
        win.columnconfigure(1, weight=1)
        win.rowconfigure(0, weight=1)
        left = ttk.Frame(win, padding=8)
        left.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W))
        right = ttk.Frame(win, padding=(0, 8, 8, 8))
        right.grid(row=0, column=1, sticky=(tk.N, tk.S, tk.W, tk.E))
        right.columnconfigure(0, weight=1)
        right.rowconfigure(2, weight=1)
        
        # ---- drive
        df = ttk.LabelFrame(left, text="Drive (available power)", padding=6)
        df.grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Label(df, text="Power:").grid(row=0, column=0, sticky=tk.W)
        pe = ttk.Entry(df, textvariable=self.stress_power_var, width=9)
        pe.grid(row=0, column=1, sticky=tk.W, padx=4)
        pe.bind('<Return>', lambda e: self.stress_update())
        uc = ttk.Combobox(df, textvariable=self.stress_unit_var, values=["W", "dBm"],
                          state='readonly', width=5)
        uc.grid(row=0, column=2, sticky=tk.W)
        uc.bind('<<ComboboxSelected>>', lambda e: self.stress_unit_changed())
        self.stress_drive_lbl = ttk.Label(df, text="", foreground='#1F4E79', justify=tk.LEFT,
                                          wraplength=300)
        self.stress_drive_lbl.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(4, 0))
        
        # ---- load
        lf = ttk.LabelFrame(left, text="Load impedance", padding=6)
        lf.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(8, 0))
        self.stress_design_rb = ttk.Radiobutton(lf, text="Design termination", value="design",
                                                variable=self.stress_load_mode,
                                                command=self.stress_update)
        self.stress_design_rb.grid(row=0, column=0, columnspan=4, sticky=tk.W)
        ttk.Radiobutton(lf, text="Impedance:", value="impedance", variable=self.stress_load_mode,
                        command=self.stress_update).grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        zr = ttk.Frame(lf)
        zr.grid(row=1, column=1, columnspan=3, sticky=tk.W, pady=(4, 0))
        ttk.Label(zr, text="R").pack(side=tk.LEFT)
        for var, txt in ((self.stress_r_var, "Ω  + jX"), (self.stress_x_var, "Ω")):
            e = ttk.Entry(zr, textvariable=var, width=7)
            e.pack(side=tk.LEFT, padx=2)
            e.bind('<Return>', lambda ev: (self.stress_load_mode.set("impedance"), self.stress_update()))
            ttk.Label(zr, text=txt).pack(side=tk.LEFT)
        ttk.Radiobutton(lf, text="Touchstone file (.s1p, or S11 of .s2p):", value="file",
                        variable=self.stress_load_mode,
                        command=self.stress_update).grid(row=2, column=0, columnspan=4,
                                                         sticky=tk.W, pady=(4, 0))
        fr = ttk.Frame(lf)
        fr.grid(row=3, column=0, columnspan=4, sticky=(tk.W, tk.E))
        ttk.Entry(fr, textvariable=self.stress_file_var, width=30).pack(side=tk.LEFT, padx=(18, 4))
        ttk.Button(fr, text="Browse...", command=self.stress_browse).pack(side=tk.LEFT)
        self.stress_load_lbl = ttk.Label(lf, text="", foreground='gray', justify=tk.LEFT,
                                         wraplength=300)
        self.stress_load_lbl.grid(row=4, column=0, columnspan=4, sticky=tk.W, pady=(4, 0))
        
        # ---- frequency range
        rf = ttk.LabelFrame(left, text="Frequency range", padding=6)
        rf.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(8, 0))
        ttk.Label(rf, text="From").grid(row=0, column=0, sticky=tk.W)
        for col, var in ((1, self.stress_flo_var), (3, self.stress_fhi_var)):
            e = ttk.Entry(rf, textvariable=var, width=8)
            e.grid(row=0, column=col, padx=3)
            e.bind('<Return>', lambda ev: self.stress_update())
        ttk.Label(rf, text="to").grid(row=0, column=2)
        ttk.Label(rf, text="MHz").grid(row=0, column=4, sticky=tk.W)
        self.stress_range_lbl = ttk.Label(rf, text="", foreground='gray', justify=tk.LEFT,
                                          wraplength=300)
        self.stress_range_lbl.grid(row=1, column=0, columnspan=5, sticky=tk.W, pady=(4, 0))
        
        # ---- actions
        af = ttk.Frame(left)
        af.grid(row=3, column=0, sticky=tk.W, pady=(10, 0))
        ttk.Button(af, text="Calculate", command=self.stress_update).grid(row=0, column=0, padx=2, pady=2,
                                                                       sticky=(tk.W, tk.E))
        ttk.Button(af, text="Copy table", command=self.stress_copy).grid(row=0, column=1, padx=2, pady=2,
                                                                      sticky=(tk.W, tk.E))
        ttk.Button(af, text="Export CSV...", command=self.stress_export).grid(row=1, column=0, padx=2,
                                                                           pady=2, sticky=(tk.W, tk.E))
        ttk.Button(af, text="Close", command=self.close_stress_window).grid(row=1, column=1, padx=2,
                                                                         pady=2, sticky=(tk.W, tk.E))
        ttk.Label(left, text="Worst case = largest value over the frequency\nrange (CW, steady state). "
                             "Peak = √2 × rms.\nSelect rows to plot them; Ctrl/Shift-click\nselects "
                             "several. Losses need finite Q.", foreground='gray',
                  justify=tk.LEFT).grid(row=4, column=0, sticky=tk.W, pady=(10, 0))
        
        # ---- table
        self.stress_title = ttk.Label(right, text="", font=('Arial', 10, 'bold'))
        self.stress_title.grid(row=0, column=0, sticky=tk.W)
        tf = ttk.Frame(right)
        tf.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(4, 6))
        tf.columnconfigure(0, weight=1)
        cols = [c for c, _ in self.STRESS_COLS]
        tree = ttk.Treeview(tf, columns=cols, show='headings', height=9, selectmode='extended')
        for c, w in self.STRESS_COLS:
            tree.heading(c, text=self.STRESS_HEAD[c])
            tree.column(c, width=w, anchor=tk.CENTER, stretch=True)
        tree.tag_configure('odd', background='#E8F5E9')
        tree.tag_configure('top', foreground='#B00000')
        sb = ttk.Scrollbar(tf, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.grid(row=0, column=0, sticky=(tk.W, tk.E))
        sb.grid(row=0, column=1, sticky=(tk.N, tk.S))
        tree.bind('<<TreeviewSelect>>', lambda e: self.stress_plot())
        self.stress_tree = tree
        self.stress_sum_lbl = ttk.Label(tf, text="", justify=tk.LEFT, foreground='#1F4E79')
        self.stress_sum_lbl.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(4, 0))
        
        # ---- plot
        pf = ttk.Frame(right)
        pf.grid(row=2, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        pf.columnconfigure(0, weight=1)
        pf.rowconfigure(0, weight=1)
        self.stress_fig = Figure(figsize=(7, 4), dpi=100)
        self.stress_canvas = FigureCanvasTkAgg(self.stress_fig, master=pf)
        self.stress_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tb = ttk.Frame(pf)
        tb.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.stress_toolbar = NavigationToolbar2Tk(self.stress_canvas, tb)
        self.stress_toolbar.update()
        # marker buttons in the toolbar row
        ttk.Label(self.stress_toolbar, text="   Markers:").pack(side=tk.LEFT)
        ttk.Button(self.stress_toolbar, text="From main window",
                   command=lambda: self.stress_mk_reset(True)).pack(side=tk.LEFT, padx=2)
        ttk.Button(self.stress_toolbar, text="Clear",
                   command=lambda: self.stress_mk_reset(False)).pack(side=tk.LEFT, padx=2)
        ttk.Label(self.stress_toolbar, text="(double-click: add, drag: move, right-click: remove)",
                  foreground='gray').pack(side=tk.LEFT, padx=4)
        mkf = ttk.Frame(pf)
        mkf.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(2, 0))
        mkf.columnconfigure(0, weight=1)
        self.stress_mk_tree = ttk.Treeview(mkf, columns=('Marker', 'Freq'), show='headings', height=1)
        self.stress_mk_tree.grid(row=0, column=0, sticky=(tk.W, tk.E))
        hs = ttk.Scrollbar(mkf, orient=tk.HORIZONTAL, command=self.stress_mk_tree.xview)
        hs.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.stress_mk_tree.configure(xscrollcommand=hs.set)
        self.stress_mk_frame = mkf
        mkf.grid_remove()
        self.stress_canvas.mpl_connect('button_press_event', self.stress_mk_press)
        self.stress_canvas.mpl_connect('motion_notify_event', self.stress_mk_motion)
        self.stress_live = LiveReadout(self.stress_canvas, lambda: self.stress_fig.axes, per_panel=True)
        self.stress_canvas.mpl_connect('button_release_event', self.stress_mk_release)
        if not self.stress_mk_custom:
            self.stress_mk = self.stress_markers_from_main()
        self.stress_update()
    
    def close_stress_window(self):
        if self.stress_win is not None:
            self.stress_win.destroy()
        self.stress_win = None
        self.stress_data = None
    
    def stress_unit_changed(self):
        """Convert the entered power to the new unit"""
        try:
            v = float(self.stress_power_var.get())
            if self.stress_unit_var.get() == "dBm":
                self.stress_power_var.set(f"{watts_to_dbm(v):.6g}")
            else:
                self.stress_power_var.set(f"{dbm_to_watts(v):.6g}")
        except ValueError:
            pass
        self.stress_update()
    
    def stress_power_w(self):
        v = float(self.stress_power_var.get())
        if self.stress_unit_var.get() == "dBm":
            return dbm_to_watts(v)
        if v <= 0:
            raise ValueError("The drive power must be greater than 0 W.")
        return v
    
    def stress_browse(self):
        p = filedialog.askopenfilename(parent=self.stress_win, title="Load impedance (Touchstone)",
                                       filetypes=[("Touchstone", "*.s1p *.s2p *.s3p *.s4p *.S1P *.S2P"),
                                                  ("All files", "*.*")])
        if p:
            self.stress_file_var.set(p)
            self.stress_ts = None
            self.stress_load_mode.set("file")
            self.stress_update()
    
    def stress_design_load_text(self, z0, z_load):
        if isinstance(z_load, SingleTerm):
            if z_load.mode == 'load':
                return f"{z_load.r:g} Ω (ideal {'voltage' if z_load.far == 'vsrc' else 'current'} source)"
            return "open circuit (high-Z load)" if z_load.far == 'open' else "short circuit"
        return f"{(z0 if z_load is None else z_load):.4g} Ω"
    
    def stress_update(self):
        if self.stress_win is None:
            return
        info = getattr(self, 'current_netlist_info', None)
        sp = getattr(self, 'current_sparams', None)
        if not info or not sp:
            return
        arms, z0, z_load = info['arms'], info['impedance'], info['load_ohm']
        self.stress_design_rb.config(text="Design termination: " + self.stress_design_load_text(z0, z_load))
        f = np.asarray(sp['freq'], dtype=float)
        try:
            p_w = self.stress_power_w()
            drive = drive_for(p_w, z0, z_load)
            lo = float(self.stress_flo_var.get()) * 1e6 if self.stress_flo_var.get().strip() else None
            hi = float(self.stress_fhi_var.get()) * 1e6 if self.stress_fhi_var.get().strip() else None
            mode = self.stress_load_mode.get()
            notes = []
            if mode == "design":
                zfn = lambda ff: design_load_impedance(z0, z_load, len(ff))
                load_txt = self.stress_design_load_text(z0, z_load)
                self.stress_load_lbl.config(text="")
            elif mode == "impedance":
                zl = complex(float(self.stress_r_var.get()), float(self.stress_x_var.get()))
                if zl.real < 0:
                    raise ValueError("The load resistance must not be negative.")
                zfn = lambda ff: np.full(len(ff), zl)
                load_txt = f"{zl.real:g} {'+' if zl.imag >= 0 else '−'} j{abs(zl.imag):g} Ω"
                self.stress_load_lbl.config(text="Constant over frequency.")
            else:
                path = self.stress_file_var.get().strip()
                if not path:
                    raise ValueError("Choose a Touchstone file for the load.")
                if self.stress_ts is None or self.stress_ts.path != path:
                    self.stress_ts = TouchstoneLoad(path)
                ts = self.stress_ts
                zfn = ts
                load_txt = os.path.basename(path)
                self.stress_load_lbl.config(text=ts.describe())
                inside = ts.covers(f)
                if not inside.any():
                    raise ValueError("The Touchstone file does not cover the analysis frequency range "
                                     f"({f[0] / 1e6:g}–{f[-1] / 1e6:g} MHz).")
                if not inside.all():
                    notes.append(f"limited to the file's range {ts.freq[0] / 1e6:g}–{ts.freq[-1] / 1e6:g} MHz")
                f = f[inside]
            if lo is not None:
                f = f[f >= lo]
            if hi is not None:
                f = f[f <= hi]
            if f.size < 2:
                raise ValueError("No analysis frequencies in the chosen range.")
            rows, data = stress_summary(arms, f, drive, zfn)
            self.stress_ctx = (arms, drive, zfn)
        except (ValueError, OSError) as exc:
            self.stress_title.config(text=f"⚠ {exc}", foreground='#B00000')
            return
        self.stress_title.config(foreground='black', text=(
            f"{info['title']}  —  {p_w:.4g} W ({watts_to_dbm(p_w):.2f} dBm), load {load_txt}"))
        if drive.kind == 'norton':
            dtxt = (f"{p_w:.4g} W = {watts_to_dbm(p_w):.2f} dBm\nIdeal current source "
                    f"{drive.amp:.4g} A peak ({drive.amp / math.sqrt(2):.4g} A rms)")
        elif drive.rg == 0:
            dtxt = (f"{p_w:.4g} W = {watts_to_dbm(p_w):.2f} dBm\nIdeal voltage source "
                    f"{drive.amp:.4g} V peak ({drive.amp / math.sqrt(2):.4g} V rms)")
        else:
            dtxt = (f"{p_w:.4g} W = {watts_to_dbm(p_w):.2f} dBm\nEMF {drive.amp:.4g} V peak "
                    f"({drive.amp / math.sqrt(2):.4g} V rms) behind {drive.rg:g} Ω")
        self.stress_drive_lbl.config(text=dtxt)
        self.stress_range_lbl.config(text=(
            f"{f[0] / 1e6:g}–{f[-1] / 1e6:g} MHz, {f.size} sweep points (main window sweep"
            + (", " + "; ".join(notes) if notes else "") + "); maxima refined between points."))
        self.stress_rows, self.stress_data = rows, data
        if not self.stress_mk_custom:
            self.stress_mk = self.stress_markers_from_main()
        # table
        tree = self.stress_tree
        keep = tree.selection()
        tree.delete(*tree.get_children())
        v_top = max(r['v_pk'] for r in rows)
        i_top = max(r['i_pk'] for r in rows)
        kind_txt = {('L', 'series'): "Series L", ('C', 'series'): "Series C",
                    ('L', 'shunt'): "Shunt-arm L", ('C', 'shunt'): "Shunt-arm C"}
        for k, r in enumerate(rows):
            tags = ['odd'] if k % 2 else []
            if r['v_pk'] >= v_top * (1 - 1e-9) or r['i_pk'] >= i_top * (1 - 1e-9):
                tags.append('top')
            tree.insert('', tk.END, iid=r['name'], tags=tags, values=(
                r['name'], kind_txt.get((r['kind'], r['pos']), r['kind']), r['display'],
                eng_text(r['v_pk'], 'V'), eng_text(r['v_pk'] / math.sqrt(2), 'V'), f"{r['f_v'] / 1e6:.5g}",
                eng_text(r['i_pk'], 'A'), eng_text(r['i_pk'] / math.sqrt(2), 'A'), f"{r['f_i'] / 1e6:.5g}",
                eng_text(r['p_loss'], 'W') if r['p_loss'] > 0 else "—",
                f"{r['f_p'] / 1e6:.5g}" if r['p_loss'] > 0 else ""))
        sel = [i for i in keep if tree.exists(i)]
        if sel:
            tree.selection_set(sel)
        # load / input power summary
        with np.errstate(all='ignore'):
            p_load = np.nan_to_num(0.5 * np.real(data['v_out'] * np.conj(data['i_out'])))
            p_in = np.nan_to_num(0.5 * np.real(data['v_in'] * np.conj(data['i_in'])))
            v_load = np.nan_to_num(np.abs(data['v_out']))
        ff = data['freq']
        il, ii_, iv = int(np.argmax(p_load)), int(np.argmax(p_in)), int(np.argmax(v_load))
        self.stress_sum_lbl.config(text=(
            f"Load: max {eng_text(p_load[il], 'W')} at {ff[il] / 1e6:.5g} MHz, max "
            f"{eng_text(v_load[iv], 'V')} peak at {ff[iv] / 1e6:.5g} MHz.    Filter input: max "
            f"{eng_text(p_in[ii_], 'W')} at {ff[ii_] / 1e6:.5g} MHz.\n"
            f"Red rows: the part(s) with the highest voltage or current."))
        self.stress_plot()
    
    def stress_plot(self):
        if self.stress_win is None or self.stress_data is None:
            return
        data, rows = self.stress_data, self.stress_rows
        names = list(self.stress_tree.selection()) or [r['name'] for r in rows]
        f = data['freq'] / 1e6
        fig = self.stress_fig
        fig.clear()
        ax_v, ax_i = fig.subplots(2, 1, sharex=True)
        self.stress_axes = (ax_v, ax_i)
        self.stress_plot_names = names
        cyc = matplotlib.rcParams['axes.prop_cycle'].by_key()['color']
        if len(names) > len(cyc):
            cyc = [matplotlib.colormaps['tab20'](k) for k in range(20)]
        for k, name in enumerate(names):
            V, I = data['leaves'][name]
            c = cyc[k % len(cyc)]
            av, ai = np.nan_to_num(np.abs(V)), np.nan_to_num(np.abs(I))
            ax_v.plot(f, av, color=c, lw=1.1, label=name)
            ax_i.plot(f, ai, color=c, lw=1.1, label=name)
            iv, ii = int(np.argmax(av)), int(np.argmax(ai))
            ax_v.plot([f[iv]], [av[iv]], 'o', color=c, ms=4)
            ax_i.plot([f[ii]], [ai[ii]], 'o', color=c, ms=4)
        log_x = self.xscale_var.get() == "Log" and f[0] > 0
        for ax, lab in ((ax_v, "Voltage (V peak)"), (ax_i, "Current (A peak)")):
            ax.set_xscale('log' if log_x else 'linear')
            ax.set_ylabel(lab, fontsize=9)
            ax.grid(True, which='both', alpha=0.3)
            ax.set_ylim(bottom=0)
        ax_i.set_xlabel("Frequency (MHz)", fontsize=9)
        ax_v.set_title("Voltage across and current through each part (dots = maximum)",
                       fontsize=10, fontweight='bold')
        ncol = 1 + (len(names) - 1) // 12
        ax_v.legend(loc='upper left', bbox_to_anchor=(1.01, 1.0), fontsize=7, ncol=ncol,
                    borderaxespad=0)
        self.stress_draw_markers(ax_v, ax_i, names, None)
        try:
            fig.tight_layout()
        except Exception:
            pass
        self.stress_canvas.draw_idle()
    
    # ---- markers on the voltage / current plot (drag, double-click to add, right-click to remove)
    def stress_markers_from_main(self):
        out = []
        for it in getattr(self, '_marker_items', []):
            if it.get('f') is not None:
                out.append({'slot': it['k'], 'label': it['label'], 'colour': it['colour'], 'f': it['f']})
        return out
    
    def stress_mk_reset(self, from_main=True):
        self.stress_mk = self.stress_markers_from_main() if from_main else []
        self.stress_mk_custom = not from_main
        self.stress_plot()
    
    def stress_mk_values(self, f_mhz):
        """Exact peak |V| and |I| of every part at one frequency: {name: (V, I)}"""
        ctx = getattr(self, 'stress_ctx', None)
        if not ctx:
            return {}
        arms, drive, zfn = ctx
        ff = np.array([float(f_mhz) * 1e6])
        res = element_stress(arms, ff, drive, zfn(ff))
        return {n: (float(np.nan_to_num(abs(V[0]))), float(np.nan_to_num(abs(I[0]))))
                for n, (V, I) in res['leaves'].items()}
    
    def stress_draw_markers(self, ax_v, ax_i, names, colours):
        """Marker lines, labels, dots on the plotted curves and the readout table"""
        self.stress_mk_art = {}
        d = self.stress_data
        f_lo, f_hi = d['freq'][0] / 1e6, d['freq'][-1] / 1e6
        placed = []
        for m in sorted(self.stress_mk, key=lambda m: m['slot']):
            fm, col = m['f'], m['colour']
            if fm is None or not f_lo <= fm <= f_hi:
                continue
            vals = self.stress_mk_values(fm)
            art = {'vl': [ax.axvline(fm, color=col, linestyle=':', linewidth=1.3, zorder=7)
                          for ax in (ax_v, ax_i)], 'dots': [], 'lab': None}
            for name in names:
                if name in vals:
                    v, i = vals[name]
                    for ax, y, q in ((ax_v, v, 'V'), (ax_i, i, 'I')):
                        dot, = ax.plot([fm], [y], 'o', ms=5.5, mfc='white', mec=col, mew=1.5, zorder=9)
                        art['dots'].append((name, q, dot))
            xf = ax_v.transAxes.inverted().transform(ax_v.transData.transform((fm, 0)))[0]
            row = 0
            while any(r == row and abs(xf - x0) < 0.045 for x0, r in placed):
                row += 1
            placed.append((xf, row))
            art['lab'] = ax_v.annotate(m['label'], (fm, 1.0), xycoords=("data", "axes fraction"),
                                       xytext=(0, -3 - 14 * row), textcoords="offset points",
                                       ha="center", va="top", annotation_clip=False, fontsize=8,
                                       fontweight="bold", color=col, zorder=10,
                                       bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=col, lw=0.8))
            self.stress_mk_art[m['slot']] = art
        self.stress_mk_table(names)
    
    def stress_mk_table(self, names, live=None):
        """Readout: one row per marker, one column per plotted part (peak V / peak I).
        live = (slot, f, values) while a marker is dragged."""
        tree = self.stress_mk_tree
        cols = ('Marker', 'Freq') + tuple(names)
        if tuple(tree['columns']) != cols:
            tree.configure(columns=cols)
            tree.heading('Marker', text='Marker')
            tree.column('Marker', width=58, minwidth=50, stretch=False, anchor=tk.CENTER)
            tree.heading('Freq', text='Freq (MHz)')
            tree.column('Freq', width=86, minwidth=60, stretch=False, anchor=tk.CENTER)
            for n in names:
                tree.heading(n, text=f"{n}  V pk / I pk")
                tree.column(n, width=124, minwidth=90, stretch=False, anchor=tk.CENTER)
            for k, c in enumerate(MARKER_COLORS):
                tree.tag_configure(f"m{k}", foreground=c)
        tree.delete(*tree.get_children())
        d = self.stress_data
        f_lo, f_hi = d['freq'][0] / 1e6, d['freq'][-1] / 1e6
        rows = 0
        for m in sorted(self.stress_mk, key=lambda m: m['slot']):
            if live is not None and live[0] == m['slot']:
                fm, vals = live[1], live[2]
            else:
                fm = m['f']
                if fm is None or not f_lo <= fm <= f_hi:
                    continue
                vals = self.stress_mk_values(fm)
            cells = [f"{eng_text(vals[n][0], 'V', 3)} / {eng_text(vals[n][1], 'A', 3)}" if n in vals else ""
                     for n in names]
            tree.insert('', tk.END, values=(m['label'], f"{fm:.6g}", *cells), tags=(f"m{m['slot']}",))
            rows += 1
        if rows:
            tree.configure(height=min(rows, MAX_MARKERS))
            self.stress_mk_frame.grid()
        else:
            self.stress_mk_frame.grid_remove()
    
    def stress_mk_axes_at(self, event):
        if event.x is None:
            return None
        for ax in getattr(self, 'stress_axes', ()):
            if ax.bbox.contains(event.x, event.y):
                return ax
        return None
    
    def stress_mk_hit(self, event):
        ax = self.stress_mk_axes_at(event)
        if ax is None:
            return None
        best = None
        for m in self.stress_mk:
            if m['slot'] not in getattr(self, 'stress_mk_art', {}):
                continue
            dx = abs(ax.transData.transform((m['f'], 0))[0] - event.x)
            if dx <= self.MK_GRAB_PX and (best is None or dx < best[0]):
                best = (dx, m)
        return None if best is None else best[1]
    
    def stress_mk_freq(self, ax, event):
        d = self.stress_data
        f = ax.transData.inverted().transform((event.x, event.y))[0]
        return float(min(max(f, d['freq'][0] / 1e6), d['freq'][-1] / 1e6))
    
    def stress_mk_press(self, event):
        if self.stress_data is None or self.mk_toolbar_busy(getattr(self, 'stress_toolbar', None)):
            return
        ax = self.stress_mk_axes_at(event)
        if ax is None:
            return
        m = self.stress_mk_hit(event)
        d = self.stress_data
        f_lo, f_hi = d['freq'][0] / 1e6, d['freq'][-1] / 1e6
        if event.button == 3 and m is not None:
            self.stress_mk.remove(m)
            self.stress_mk_custom = True
            self.stress_plot()
            return
        if event.button != 1:
            return
        if event.dblclick and m is None:
            used = {mm['slot'] for mm in self.stress_mk}
            free = [k for k in range(MAX_MARKERS) if k not in used]
            if not free:
                return
            f = self.mk_round(self.stress_mk_freq(ax, event), f_lo, f_hi)
            k = free[0]
            self.stress_mk.append({'slot': k, 'label': f"M{k + 1}", 'colour': MARKER_COLORS[k], 'f': f})
            self.stress_mk_custom = True
            self.stress_plot()
            return
        if m is not None:
            self._stress_drag = {'m': m, 'ax': ax, 'f': m['f'], 'moved': False}
            self.stress_canvas.get_tk_widget().config(cursor='sb_h_double_arrow')
    
    def stress_mk_motion(self, event):
        drag = getattr(self, '_stress_drag', None)
        if drag is None:
            if self.stress_data is not None and not self.mk_toolbar_busy(getattr(self, 'stress_toolbar', None)):
                want = 'sb_h_double_arrow' if self.stress_mk_hit(event) is not None else ''
                w = self.stress_canvas.get_tk_widget()
                if str(w.cget('cursor')) != want:
                    w.config(cursor=want)
            return
        if event.x is None:
            return
        f = self.stress_mk_freq(drag['ax'], event)
        drag['f'], drag['moved'] = f, True
        art = self.stress_mk_art.get(drag['m']['slot'], {})
        vals = self.stress_mk_values(f)
        for vl in art.get('vl', []):
            vl.set_xdata([f, f])
        if art.get('lab') is not None:
            art['lab'].xy = (f, 1.0)
        for name, q, dot in art.get('dots', []):
            if name in vals:
                dot.set_data([f], [vals[name][0 if q == 'V' else 1]])
        self.stress_mk_table(self.stress_plot_names, live=(drag['m']['slot'], f, vals))
        self.stress_canvas.draw_idle()
    
    def stress_mk_release(self, event):
        drag = getattr(self, '_stress_drag', None)
        if drag is None:
            return
        self._stress_drag = None
        self.stress_canvas.get_tk_widget().config(cursor='')
        if not drag['moved']:
            return
        d = self.stress_data
        drag['m']['f'] = self.mk_round(drag['f'], d['freq'][0] / 1e6, d['freq'][-1] / 1e6)
        self.stress_mk_custom = True
        self.stress_plot()
    
    def stress_table_text(self, sep="\t"):
        head = [self.STRESS_HEAD[c] for c, _ in self.STRESS_COLS]
        lines = [sep.join(head)]
        for iid in self.stress_tree.get_children():
            lines.append(sep.join(str(v) for v in self.stress_tree.item(iid, 'values')))
        return "\n".join(lines)
    
    def stress_copy(self):
        if not self.stress_rows:
            return
        txt = self.stress_title.cget('text') + "\n" + self.stress_table_text() + "\n" + \
            self.stress_sum_lbl.cget('text')
        self.root.clipboard_clear()
        self.root.clipboard_append(txt)
    
    def stress_export(self):
        if not self.stress_rows:
            return
        p = filedialog.asksaveasfilename(parent=self.stress_win, defaultextension=".csv",
                                         filetypes=[("CSV", "*.csv")])
        if not p:
            return
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write("# " + self.stress_title.cget('text') + "\n")
            fh.write("# " + self.stress_drive_lbl.cget('text').replace("\n", "; ") + "\n")
            fh.write("part,type,value,v_peak_V,v_rms_V,f_v_MHz,i_peak_A,i_rms_A,f_i_MHz,loss_W,f_loss_MHz\n")
            for r in self.stress_rows:
                fh.write(f"{r['name']},{r['kind']} ({r['pos']}),{r['display']},{r['v_pk']:.6g},"
                         f"{r['v_pk'] / math.sqrt(2):.6g},{r['f_v'] / 1e6:.6g},{r['i_pk']:.6g},"
                         f"{r['i_pk'] / math.sqrt(2):.6g},{r['f_i'] / 1e6:.6g},{r['p_loss']:.6g},"
                         f"{r['f_p'] / 1e6:.6g}\n")
    
    # ------------------------------------------------------------------
    # Smith Chart tab: S11 and / or S22 of the displayed design
    # ------------------------------------------------------------------
    SMITH_COLORS = {'S11': '#d62728', 'S22': '#1f77b4'}
    
    def build_smith_tab(self, parent):
        self.smith_tab_dirty = True
        self.smith_tab_after = None
        self.smith_tab_traces = []        # [(name, freq MHz, gamma, zref)] for the cursor readout
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        bar = ttk.LabelFrame(parent, text="Smith Chart Settings", padding="5")
        bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        r0 = ttk.Frame(bar)
        r0.grid(row=0, column=0, sticky=tk.W)
        ttk.Label(r0, text="Show:").pack(side=tk.LEFT, padx=5)
        self.smith_show = {'S11': tk.BooleanVar(value=True), 'S22': tk.BooleanVar(value=True)}
        for key, txt in (('S11', 'S11 (input)'), ('S22', 'S22 (output)')):
            ttk.Checkbutton(r0, text=txt, variable=self.smith_show[key],
                            command=self.smith_tab_changed).pack(side=tk.LEFT, padx=4)
        self.smith_adm_var = tk.BooleanVar(value=False)
        self.smith_mk_var = tk.BooleanVar(value=True)
        self.smith_vswr_var = tk.StringVar(value="")
        ttk.Checkbutton(r0, text="Admittance grid", variable=self.smith_adm_var,
                        command=self.smith_tab_changed).pack(side=tk.LEFT, padx=(14, 4))
        ttk.Checkbutton(r0, text="Markers", variable=self.smith_mk_var,
                        command=self.smith_tab_changed).pack(side=tk.LEFT, padx=4)
        ttk.Label(r0, text="VSWR circle:").pack(side=tk.LEFT, padx=(14, 2))
        e = ttk.Entry(r0, textvariable=self.smith_vswr_var, width=6)
        e.pack(side=tk.LEFT)
        e.bind('<Return>', lambda ev: self.smith_tab_changed())
        e.bind('<FocusOut>', lambda ev: self.smith_tab_changed())
        r1 = ttk.Frame(bar)
        r1.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(r1, text="Frequency from").pack(side=tk.LEFT, padx=5)
        self.smith_flo_var = tk.StringVar(value="")
        self.smith_fhi_var = tk.StringVar(value="")
        for var, txt in ((self.smith_flo_var, "to"), (self.smith_fhi_var, "MHz  (blank = the analysis sweep)")):
            e = ttk.Entry(r1, textvariable=var, width=9)
            e.pack(side=tk.LEFT, padx=2)
            e.bind('<Return>', lambda ev: self.smith_tab_changed())
            ttk.Label(r1, text=txt).pack(side=tk.LEFT, padx=2)
        ttk.Button(r1, text="Save Figure...", command=self.smith_tab_save).pack(side=tk.LEFT, padx=(16, 2))
        pf = ttk.LabelFrame(parent, text="Smith Chart", padding="5")
        pf.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        pf.columnconfigure(0, weight=1)
        pf.rowconfigure(0, weight=1)
        self.smith_tab_fig = Figure(figsize=(6, 6), dpi=100)
        self.smith_tab_canvas = FigureCanvasTkAgg(self.smith_tab_fig, master=pf)
        self.smith_tab_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tbf = ttk.Frame(pf)
        tbf.grid(row=1, column=0, sticky=(tk.W, tk.E))
        NavigationToolbar2Tk(self.smith_tab_canvas, tbf).update()
        self.smith_tab_readout = ttk.Label(pf, text="Hover over a trace for its values",
                                           relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 9))
        self.smith_tab_readout.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=2)
        self.smith_tab_canvas.mpl_connect('motion_notify_event', self.smith_tab_motion)
        self.smith_live = LiveReadout(self.smith_tab_canvas, lambda: self.smith_tab_fig.axes[:1])
        self.smith_tab_canvas.mpl_connect('resize_event', lambda e: self.smith_tab_layout())
        self.smith_tab_update()
    
    def smith_tab_visible(self):
        try:
            return self.main_tabs.select() == str(self.smith_tab)
        except (tk.TclError, AttributeError):
            return False
    
    def smith_tab_changed(self, delay=60):
        """Mark for redraw; redraw soon if the tab is showing"""
        self.smith_tab_dirty = True
        if not self.smith_tab_visible():
            return
        if self.smith_tab_after is not None:
            try:
                self.root.after_cancel(self.smith_tab_after)
            except tk.TclError:
                pass
        self.smith_tab_after = self.root.after(delay, self.smith_tab_update)
    
    def smith_tab_layout(self):
        try:
            self.smith_tab_fig.tight_layout()
        except Exception:
            pass
    
    @staticmethod
    def draw_smith_admittance_grid(ax):
        """Constant-G circles and constant-B arcs (the impedance grid turned by 180°)"""
        grid = dict(color='#C9A27E', linewidth=0.5, linestyle='--')
        x_sweep = np.concatenate([-np.logspace(3, -3, 300), [0.0], np.logspace(-3, 3, 300)])
        r_sweep = np.concatenate([[0.0], np.logspace(-3, 3, 400)])
        for g0 in (0.2, 0.5, 1.0, 2.0, 5.0):
            y = g0 + 1j * x_sweep
            gm = -(y - 1) / (y + 1)
            ax.plot(gm.real, gm.imag, **grid)
        for b in (0.2, 0.5, 1.0, 2.0, 5.0):
            for sb in (b, -b):
                y = r_sweep + 1j * sb
                gm = -(y - 1) / (y + 1)
                ax.plot(gm.real, gm.imag, **grid)
    
    def smith_tab_update(self):
        if self.smith_tab_after is not None:
            try:
                self.root.after_cancel(self.smith_tab_after)
            except tk.TclError:
                pass
            self.smith_tab_after = None
        self.smith_tab_dirty = False
        fig = self.smith_tab_fig
        fig.clear()
        ax = fig.add_subplot(111)
        draw_smith_grid(ax)
        if self.smith_adm_var.get():
            self.draw_smith_admittance_grid(ax)
        self.smith_tab_traces = []
        sp = getattr(self, 'current_sparams', None)
        info = getattr(self, 'current_netlist_info', None)
        keys = [k for k in ('S11', 'S22') if self.smith_show[k].get()]
        if not sp or not info:
            ax.set_title("Smith Chart", fontsize=11, fontweight='bold')
            ax.text(0, -0.3, "Click 'Calculate & Analyze' to analyze a design", ha='center',
                    color='gray', fontsize=10)
        elif not keys:
            ax.set_title("Smith Chart", fontsize=11, fontweight='bold')
            ax.text(0, -0.3, "Select S11 and / or S22", ha='center', color='gray', fontsize=10)
        else:
            # own fine sweep over the chosen range (the design as displayed, Tune included)
            src = getattr(self, 'step_src', None) or {}
            arms = src.get('arms', info['arms'])
            z0 = src.get('z0', info['impedance'])
            zl = src.get('z_load', info['load_ohm'])
            f_sw = np.asarray(sp['freq'], dtype=float) / 1e6
            lo, hi = f_sw[0], f_sw[-1]
            try:
                if self.smith_flo_var.get().strip():
                    lo = max(float(self.smith_flo_var.get()), 1e-6)
                if self.smith_fhi_var.get().strip():
                    hi = float(self.smith_fhi_var.get())
            except ValueError:
                pass
            if not hi > lo:
                lo, hi = f_sw[0], f_sw[-1]
            log_sweep = self.xscale_var.get() == "Log" and lo > 0
            f = (np.geomspace(lo, hi, 2001) if log_sweep else np.linspace(lo, hi, 2001))
            f[f <= 0] = hi * 1e-9
            s_fine = calculate_s_parameters(arms, z0, f * 1e6, zl)
            sel = np.ones(f.size, bool)
            zref = {'S11': z0, 'S22': zl if isinstance(zl, (int, float)) and not isinstance(zl, bool) else z0}
            for key in keys:
                g = np.asarray(s_fine[key])[sel]
                ff = f[sel]
                col = self.SMITH_COLORS[key]
                ax.plot(g.real, g.imag, color=col, linewidth=1.4,
                        label=f"{key} (Z0 = {zref[key]:.4g} Ω)", zorder=5)
                ax.plot(g.real[0], g.imag[0], 'o', color=col, ms=5, zorder=6)
                ax.plot(g.real[-1], g.imag[-1], 's', color=col, ms=5, zorder=6)
                self.smith_tab_traces.append((key, ff, g, zref[key]))
            ax._hover_provider = lambda x, y: smith_hover_spec(
                [(k, self.SMITH_COLORS[k], ff_, g_, z_) for k, ff_, g_, z_ in self.smith_tab_traces], x, y)
            # VSWR circle
            try:
                v = float(self.smith_vswr_var.get()) if self.smith_vswr_var.get().strip() else None
            except ValueError:
                v = None
            if v and v > 1:
                rho = (v - 1) / (v + 1)
                th = np.linspace(0, 2 * np.pi, 361)
                ax.plot(rho * np.cos(th), rho * np.sin(th), color='#2ca02c', linestyle=':',
                        linewidth=1.1, label=f"VSWR {v:g} (RL {-20 * math.log10(rho):.1f} dB)")
            # markers of the main window, exact at their frequencies
            if self.smith_mk_var.get():
                for it in getattr(self, '_marker_items', []):
                    fm = it.get('f')
                    if fm is None or not f[sel][0] <= fm <= f[sel][-1]:
                        continue
                    s = s_at(arms, z0, fm, zl)
                    for key in keys:
                        gm = s[key]
                        ax.plot(gm.real, gm.imag, 'o', ms=6.5, mfc='white', mec=it['colour'], mew=1.6,
                                zorder=8)
                        ax.annotate(it['label'], (gm.real, gm.imag), xytext=(5, 4), textcoords="offset points",
                                    fontsize=7.5, fontweight='bold', color=it['colour'], zorder=9)
            title = info['title']
            ax.set_title(title, fontsize=9.5, fontweight='bold')
            ax.text(-1.12, -1.17, f"● start {f[sel][0]:.5g} MHz    ■ stop {f[sel][-1]:.5g} MHz",
                    fontsize=8, color='#444', ha='left', va='top')
            ax.legend(loc='upper left', bbox_to_anchor=(1.0, 1.0), fontsize=8, framealpha=0.9)
        self.smith_tab_layout()
        self.smith_tab_canvas.draw_idle()
    
    def smith_tab_motion(self, event):
        if event.inaxes is None or event.xdata is None or not self.smith_tab_traces:
            return
        p = complex(event.xdata, event.ydata)
        best = None
        for key, ff, g, zref in self.smith_tab_traces:
            d = np.abs(g - p)
            i = int(np.nanargmin(d))
            if best is None or d[i] < best[0]:
                best = (d[i], key, ff[i], g[i], zref)
        if best is None:
            return
        _d, key, fm, gm, zref = best
        mag = abs(gm)
        with np.errstate(all='ignore'):
            z = zref * (1 + gm) / (1 - gm)
        ztxt = (f"{z.real:.4g} {'+' if z.imag >= 0 else '−'} j{abs(z.imag):.4g} Ω"
                if np.isfinite(z) and abs(z) < 1e6 * zref else "∞ (open)")
        vswr = (1 + mag) / (1 - mag) if mag < 1 - 1e-9 else float('inf')
        rl = -20 * math.log10(max(mag, 1e-12))
        self.smith_tab_readout.config(text=(
            f"{key}  at {fm:.6g} MHz:  |Γ| {mag:.4f} ∠{math.degrees(np.angle(gm)):.1f}°  |  "
            f"{20 * math.log10(max(mag, 1e-12)):.2f} dB (return loss {rl:.2f} dB)  |  Z = {ztxt}  |  "
            + (f"VSWR {vswr:.3f}" if vswr < 1000 else "VSWR > 1000")))
    
    def smith_tab_save(self):
        p = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png",
                                         filetypes=[("PNG", "*.png"), ("PDF", "*.pdf"), ("SVG", "*.svg")])
        if p:
            self.smith_tab_fig.savefig(p, dpi=150)
    
    # ------------------------------------------------------------------
    # Group Delay and S-Parameter Table tabs
    # ------------------------------------------------------------------
    def aux_design(self):
        """(arms, z0, z_load, info) of the displayed design (Tune changes included), or None"""
        info = getattr(self, 'current_netlist_info', None)
        if not info or not getattr(self, 'current_sparams', None):
            return None
        src = getattr(self, 'step_src', None) or {}
        return (src.get('arms', info['arms']), src.get('z0', info['impedance']),
                src.get('z_load', info['load_ohm']), info)
    
    def aux_range(self, lo_var, hi_var):
        """(lo, hi) MHz from two entries, blank = the analysis sweep"""
        f_sw = np.asarray(self.current_sparams['freq'], dtype=float) / 1e6
        lo, hi = f_sw[0], f_sw[-1]
        try:
            if lo_var.get().strip():
                lo = float(lo_var.get())
            if hi_var.get().strip():
                hi = float(hi_var.get())
        except ValueError:
            pass
        if not hi > lo or lo <= 0:
            lo, hi = f_sw[0], f_sw[-1]
        return lo, hi
    
    def aux_tabs_changed(self, delay=60):
        """A new analysis: the Smith, Group Delay and S-parameter tabs redraw when shown"""
        self.smith_tab_changed(delay)
        self.gd_tab_changed(delay)
        self.sp_tab_changed(delay)
    
    def _tab_visible(self, tab):
        try:
            return self.main_tabs.select() == str(tab)
        except (tk.TclError, AttributeError):
            return False
    
    def _range_row(self, parent, lo_var, hi_var, callback, text="Frequency from"):
        ttk.Label(parent, text=text).pack(side=tk.LEFT, padx=5)
        for var, txt in ((lo_var, "to"), (hi_var, "MHz")):
            e = ttk.Entry(parent, textvariable=var, width=9)
            e.pack(side=tk.LEFT, padx=2)
            e.bind('<Return>', lambda ev: callback())
            ttk.Label(parent, text=txt).pack(side=tk.LEFT, padx=2)
    
    # ---- Group Delay tab
    def build_gd_tab(self, parent):
        self.gd_tab_dirty, self.gd_tab_after, self.gd_tab_data = True, None, None
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        bar = ttk.LabelFrame(parent, text="Group Delay Settings", padding="5")
        bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        r0 = ttk.Frame(bar)
        r0.grid(row=0, column=0, sticky=tk.W)
        self.gd_flo_var, self.gd_fhi_var = tk.StringVar(value=""), tk.StringVar(value="")
        self._range_row(r0, self.gd_flo_var, self.gd_fhi_var, self.gd_tab_changed)
        ttk.Label(r0, text="(blank = analysis sweep)", foreground='gray').pack(side=tk.LEFT, padx=4)
        self.gd_s21_var = tk.BooleanVar(value=True)
        self.gd_mk_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(r0, text="S21 (dB) on right axis", variable=self.gd_s21_var,
                        command=self.gd_tab_changed).pack(side=tk.LEFT, padx=(14, 4))
        ttk.Checkbutton(r0, text="Markers", variable=self.gd_mk_var,
                        command=self.gd_tab_changed).pack(side=tk.LEFT, padx=4)
        r1 = ttk.Frame(bar)
        r1.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        self.gd_blo_var, self.gd_bhi_var = tk.StringVar(value=""), tk.StringVar(value="")
        self._range_row(r1, self.gd_blo_var, self.gd_bhi_var, self.gd_tab_changed,
                        text="Delay statistics band")
        ttk.Label(r1, text="(blank = pass band)", foreground='gray').pack(side=tk.LEFT, padx=4)
        ttk.Button(r1, text="Save Figure...", command=lambda: self.aux_save_fig(self.gd_fig)).pack(
            side=tk.LEFT, padx=(16, 2))
        pf = ttk.LabelFrame(parent, text="Group Delay", padding="5")
        pf.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        pf.columnconfigure(0, weight=1)
        pf.rowconfigure(0, weight=1)
        self.gd_fig = Figure(figsize=(7, 5), dpi=100)
        self.gd_canvas = FigureCanvasTkAgg(self.gd_fig, master=pf)
        self.gd_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tbf = ttk.Frame(pf)
        tbf.grid(row=1, column=0, sticky=(tk.W, tk.E))
        NavigationToolbar2Tk(self.gd_canvas, tbf).update()
        self.gd_stats_lbl = ttk.Label(pf, text="", justify=tk.LEFT, foreground='#1F4E79',
                                      wraplength=760)
        self.gd_stats_lbl.grid(row=2, column=0, sticky=tk.W, pady=(2, 0))
        self.gd_readout = ttk.Label(pf, text="Hover over the plot for values", relief=tk.SUNKEN,
                                    anchor=tk.W, font=('Arial', 9))
        self.gd_readout.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        self.gd_canvas.mpl_connect('motion_notify_event', self.gd_tab_motion)
        self.gd_live = LiveReadout(self.gd_canvas, lambda: self.gd_fig.axes)
        self.gd_canvas.mpl_connect('resize_event', lambda e: self.aux_layout(self.gd_fig))
        self.gd_tab_update()
    
    def gd_tab_changed(self, delay=60):
        self.gd_tab_dirty = True
        if not self._tab_visible(getattr(self, 'gd_tab', None)):
            return
        if self.gd_tab_after is not None:
            try:
                self.root.after_cancel(self.gd_tab_after)
            except tk.TclError:
                pass
        self.gd_tab_after = self.root.after(delay, self.gd_tab_update)
    
    @staticmethod
    def aux_layout(fig):
        try:
            fig.tight_layout()
        except Exception:
            pass
    
    def aux_save_fig(self, fig):
        p = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png",
                                         filetypes=[("PNG", "*.png"), ("PDF", "*.pdf"), ("SVG", "*.svg")])
        if p:
            fig.savefig(p, dpi=150)
    
    def gd_passband(self, info_src):
        """Default band for the delay statistics: the design pass band (MHz)"""
        r = info_src.get('response')
        fc = (info_src.get('fc') or 0) / 1e6
        f1, f2 = (info_src.get('f1') or 0) / 1e6, (info_src.get('f2') or 0) / 1e6
        if r == "Band-Pass":
            return f1, f2, "pass band"
        if r == "Low-Pass":
            return 0.0, fc, "pass band (up to fc)"
        if r == "High-Pass":
            return fc, math.inf, "pass band (from fc)"
        return None, None, "pass bands"
    
    def gd_tab_update(self):
        if self.gd_tab_after is not None:
            try:
                self.root.after_cancel(self.gd_tab_after)
            except tk.TclError:
                pass
            self.gd_tab_after = None
        self.gd_tab_dirty = False
        fig = self.gd_fig
        fig.clear()
        ax = fig.add_subplot(111)
        self.gd_tab_data = None
        des = self.aux_design()
        if des is None:
            ax.set_title("Group Delay", fontsize=11, fontweight='bold')
            ax.text(0.5, 0.5, "Click 'Calculate & Analyze' to analyze a design", transform=ax.transAxes,
                    ha='center', color='gray')
            ax.grid(True, alpha=0.3)
            self.gd_stats_lbl.config(text="")
            self.aux_layout(fig)
            self.gd_canvas.draw_idle()
            return
        arms, z0, zl, info = des
        lo, hi = self.aux_range(self.gd_flo_var, self.gd_fhi_var)
        log_x = self.xscale_var.get() == "Log"
        f = np.geomspace(lo, hi, 2001) if log_x else np.linspace(lo, hi, 2001)
        tau = calculate_group_delay(arms, z0, f * 1e6, Z_load=zl)
        s21 = calculate_s_parameters(arms, z0, f * 1e6, zl)['S21_db']
        finite = tau[np.isfinite(tau)]
        scale, unit = _delay_unit(np.nanmax(np.abs(finite)) if finite.size else 1e-9)
        y = tau / scale
        ax.plot(f, y, color='#008080', lw=1.5, label='Group delay')
        if log_x:
            ax.set_xscale('log')
        ax.set_xlim(lo, hi)
        ax.set_xlabel("Frequency (MHz)")
        ax.set_ylabel(f"Group delay ({unit})")
        ax.grid(True, which='both', alpha=0.3)
        # robust y range: ignore the spikes at transmission zeros
        if finite.size:
            # scale to the delay where the filter passes signal (|S21| within 20 dB of its peak);
            # the spikes at transmission zeros and deep in the stop band are left off the scale
            ok = np.isfinite(y) & (s21 > np.nanmax(s21) - 20)
            if not ok.any():
                ok = np.isfinite(y)
            top = float(np.nanmax(y[ok]))
            bot = min(0.0, float(np.nanmin(y[ok])))
            ax.set_ylim(bot, top * 1.12 if top > 0 else 1)
        src = getattr(self, 'step_src', None) or {}
        # band edges / f0
        for kind, fm in (getattr(self, 'mc_markers', {}) or {}).get('lines', []):
            if lo <= fm <= hi:
                ax.axvline(fm, color='gray', linestyle='--' if kind != 'edge' else ':', lw=0.9)
        ax2 = None
        if self.gd_s21_var.get():
            ax2 = ax.twinx()
            ax2.plot(f, s21, color='blue', lw=1.0, alpha=0.55, label='S21 (dB)')
            ax2.set_ylabel("S21 (dB)", color='blue')
            ax2.set_ylim(max(db_axis_bottom(s21), -120), 5)
            ax2.tick_params(axis='y', colors='blue')
        # markers
        if self.gd_mk_var.get():
            for it in getattr(self, '_marker_items', []):
                fm = it.get('f')
                if fm is None or not lo <= fm <= hi:
                    continue
                tm = calculate_group_delay(arms, z0, np.array([fm * 1e6]), Z_load=zl)[0]
                ax.axvline(fm, color=it['colour'], linestyle=':', lw=1.2)
                if np.isfinite(tm):
                    ax.plot([fm], [tm / scale], 'o', ms=6, mfc='white', mec=it['colour'], mew=1.6, zorder=8)
                    ax.annotate(f"{it['label']} {tm / scale:.4g} {unit}", (fm, tm / scale), xytext=(6, 6),
                                textcoords='offset points', fontsize=8, fontweight='bold', color=it['colour'])
        ax.set_title(info['title'], fontsize=9.5, fontweight='bold')
        # statistics over a band
        b_lo, b_hi, b_txt = self.gd_passband(src)
        try:
            if self.gd_blo_var.get().strip() or self.gd_bhi_var.get().strip():
                b_lo = float(self.gd_blo_var.get()) if self.gd_blo_var.get().strip() else lo
                b_hi = float(self.gd_bhi_var.get()) if self.gd_bhi_var.get().strip() else hi
                b_txt = f"{b_lo:g} – {b_hi:g} MHz"
        except ValueError:
            pass
        stats = ""
        if b_lo is not None:
            mask = (f >= b_lo) & (f <= b_hi) & np.isfinite(tau)
            if mask.sum() >= 2:
                t_in = tau[mask]
                i_min, i_max = int(np.argmin(t_in)), int(np.argmax(t_in))
                fb = f[mask]
                ref_f = (src.get('fc') if src.get('response') in ("Band-Pass", "Band-Stop") else None)
                ref_txt = ""
                if ref_f:
                    t0 = calculate_group_delay(arms, z0, np.array([ref_f]), Z_load=zl)[0]
                    ref_txt = f"   at f0: {t0 / scale:.4g} {unit}"
                stats = (f"Delay in the {b_txt} ({fb[0]:.5g} – {fb[-1]:.5g} MHz): min {t_in[i_min] / scale:.4g} "
                         f"{unit} at {fb[i_min]:.5g} MHz, max {t_in[i_max] / scale:.4g} {unit} at "
                         f"{fb[i_max]:.5g} MHz, variation {(t_in[i_max] - t_in[i_min]) / scale:.4g} {unit}"
                         + ref_txt)
                ax.axvspan(max(b_lo, lo), min(b_hi, hi), color='#008080', alpha=0.06, lw=0)
        self.gd_stats_lbl.config(text=stats or "Delay statistics: set a band (this response has no single "
                                                "pass band)")
        self.gd_tab_data = (f, tau, s21, scale, unit, ax, ax2)
        self.aux_layout(fig)
        self.gd_canvas.draw_idle()
    
    def gd_tab_motion(self, event):
        d = self.gd_tab_data
        if d is None or event.inaxes is None or event.xdata is None:
            return
        f, tau, s21, scale, unit, ax, ax2 = d
        x = ax.transData.inverted().transform((event.x, event.y))[0]
        i = int(np.argmin(np.abs(f - x)))
        t = tau[i]
        self.gd_readout.config(text=f"Frequency: {f[i]:.6g} MHz  |  Group delay: "
                                    + (f"{t / scale:.5g} {unit}" if np.isfinite(t) else "—")
                                    + f"  |  S21: {s21[i]:.3f} dB")
    
    # ---- S-Parameter Table tab
    SP_FORMATS = (("dB / angle", "db"), ("Magnitude / angle", "ma"), ("Real / imaginary", "ri"))
    
    def build_sp_tab(self, parent):
        self.sp_tab_dirty, self.sp_tab_after, self.sp_tab_rows = True, None, []
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        bar = ttk.LabelFrame(parent, text="S-Parameter Table Settings", padding="5")
        bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        r0 = ttk.Frame(bar)
        r0.grid(row=0, column=0, sticky=tk.W)
        self.sp_flo_var, self.sp_fhi_var = tk.StringVar(value=""), tk.StringVar(value="")
        self._range_row(r0, self.sp_flo_var, self.sp_fhi_var, self.sp_tab_changed)
        ttk.Label(r0, text="Points:").pack(side=tk.LEFT, padx=(10, 2))
        self.sp_n_var = tk.StringVar(value="101")
        e = ttk.Entry(r0, textvariable=self.sp_n_var, width=6)
        e.pack(side=tk.LEFT)
        e.bind('<Return>', lambda ev: self.sp_tab_changed())
        self.sp_spacing_var = tk.StringVar(value="auto")
        ttk.Label(r0, text="Spacing:").pack(side=tk.LEFT, padx=(10, 2))
        cb = ttk.Combobox(r0, textvariable=self.sp_spacing_var, values=["auto", "linear", "log"],
                          state='readonly', width=7)
        cb.pack(side=tk.LEFT)
        cb.bind('<<ComboboxSelected>>', lambda e: self.sp_tab_changed())
        r1 = ttk.Frame(bar)
        r1.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        ttk.Label(r1, text="Format:").pack(side=tk.LEFT, padx=5)
        self.sp_fmt_var = tk.StringVar(value="db")
        for txt, key in self.SP_FORMATS:
            ttk.Radiobutton(r1, text=txt, value=key, variable=self.sp_fmt_var,
                            command=self.sp_tab_changed).pack(side=tk.LEFT, padx=(0, 6))
        self.sp_extra_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(r1, text="Group delay, VSWR, Zin", variable=self.sp_extra_var,
                        command=self.sp_tab_changed).pack(side=tk.LEFT, padx=(10, 4))
        self.sp_mk_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(r1, text="Marker rows", variable=self.sp_mk_var,
                        command=self.sp_tab_changed).pack(side=tk.LEFT, padx=4)
        tf = ttk.LabelFrame(parent, text="S-Parameters", padding="5")
        tf.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tf.columnconfigure(0, weight=1)
        tf.rowconfigure(1, weight=1)
        self.sp_title_lbl = ttk.Label(tf, text="", font=('Arial', 9, 'bold'), wraplength=760)
        self.sp_title_lbl.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 3))
        # the table sits in a frame of fixed requested size, so its many columns scroll instead
        # of widening the window
        box = ttk.Frame(tf, width=500, height=300)
        box.grid(row=1, column=0, columnspan=2, sticky=(tk.N, tk.S, tk.W, tk.E))
        box.grid_propagate(False)
        box.columnconfigure(0, weight=1)
        box.rowconfigure(0, weight=1)
        self.sp_tree = ttk.Treeview(box, columns=('f',), show='headings')
        sy = ttk.Scrollbar(box, orient=tk.VERTICAL, command=self.sp_tree.yview)
        sx = ttk.Scrollbar(box, orient=tk.HORIZONTAL, command=self.sp_tree.xview)
        self.sp_tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        self.sp_tree.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        sy.grid(row=0, column=1, sticky=(tk.N, tk.S))
        sx.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.sp_tree.tag_configure('odd', background='#EEF4FA')
        for k, c in enumerate(MARKER_COLORS):
            self.sp_tree.tag_configure(f"m{k}", foreground=c, background='#FFF6D8')
        bf = ttk.Frame(tf)
        bf.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(3, 0))
        ttk.Button(bf, text="Copy", command=self.sp_copy).pack(side=tk.LEFT, padx=(0, 2))
        ttk.Button(bf, text="Export CSV...", command=self.sp_export_csv).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="Touchstone...", command=self.export_touchstone).pack(side=tk.LEFT, padx=2)
        self.sp_note_lbl = ttk.Label(bf, text="", foreground='gray', wraplength=560, justify=tk.LEFT)
        self.sp_note_lbl.pack(side=tk.LEFT, padx=8)
        self.sp_tab_update()
    
    def sp_tab_changed(self, delay=60):
        self.sp_tab_dirty = True
        if not self._tab_visible(getattr(self, 'sp_tab', None)):
            return
        if self.sp_tab_after is not None:
            try:
                self.root.after_cancel(self.sp_tab_after)
            except tk.TclError:
                pass
        self.sp_tab_after = self.root.after(delay, self.sp_tab_update)
    
    def sp_tab_update(self):
        if self.sp_tab_after is not None:
            try:
                self.root.after_cancel(self.sp_tab_after)
            except tk.TclError:
                pass
            self.sp_tab_after = None
        self.sp_tab_dirty = False
        tree = self.sp_tree
        tree.delete(*tree.get_children())
        self.sp_tab_rows = []
        des = self.aux_design()
        if des is None:
            self.sp_title_lbl.config(text="Click 'Calculate & Analyze' to analyze a design")
            return
        arms, z0, zl, info = des
        lo, hi = self.aux_range(self.sp_flo_var, self.sp_fhi_var)
        try:
            n = int(float(self.sp_n_var.get()))
        except ValueError:
            n = 101
        n = min(max(n, 2), 20001)
        spacing = self.sp_spacing_var.get()
        log_sp = (self.xscale_var.get() == "Log") if spacing == "auto" else spacing == "log"
        f = np.geomspace(lo, hi, n) if log_sp else np.linspace(lo, hi, n)
        rows_f = [(float(x), None) for x in f]
        if self.sp_mk_var.get():
            for it in getattr(self, '_marker_items', []):
                if it.get('f') is not None and lo <= it['f'] <= hi:
                    rows_f.append((float(it['f']), it))
            rows_f.sort(key=lambda r: (r[0], r[1] is None))
        ff = np.array([r[0] for r in rows_f])
        sp = calculate_s_parameters(arms, z0, ff * 1e6, zl)
        fmt = self.sp_fmt_var.get()
        extra = self.sp_extra_var.get()
        gd = calculate_group_delay(arms, z0, ff * 1e6, Z_load=zl) if extra else None
        names = ('S11', 'S21', 'S12', 'S22')
        sub = {'db': ('dB', '∠°'), 'ma': ('|S|', '∠°'), 'ri': ('Re', 'Im')}[fmt]
        cols = ['f'] + [f"{nm} {s}" for nm in names for s in sub]
        if extra:
            cols += ['Delay (ns)', 'VSWR in', 'Zin (Ω)']
        cols = tuple(cols)
        tree.configure(columns=cols)
        for c in cols:
            tree.heading(c, text='Freq (MHz)' if c == 'f' else c)
            tree.column(c, width=96 if c == 'f' else (150 if c.startswith('Zin') else
                                                      84 if c.startswith('Delay') else 74),
                        anchor=tk.CENTER, stretch=False)
        self.sp_cols = cols
        for k, (fv, it) in enumerate(rows_f):
            vals = [f"{fv:.6g}" + (f"  {it['label']}" if it else "")]
            for nm in names:
                z = complex(sp[nm][k])
                if fmt == 'db':
                    vals += [db_text(z, 3), f"{math.degrees(np.angle(z)):.2f}"]
                elif fmt == 'ma':
                    vals += [f"{abs(z):.5f}", f"{math.degrees(np.angle(z)):.2f}"]
                else:
                    vals += [f"{z.real:+.5f}", f"{z.imag:+.5f}"]
            if extra:
                g11 = abs(complex(sp['S11'][k]))
                vswr = (1 + g11) / (1 - g11) if g11 < 1 - 1e-12 else float('inf')
                vals += [f"{gd[k] * 1e9:.4g}" if np.isfinite(gd[k]) else "—",
                         (f"{vswr:.3f}" if vswr < 1e4 else f"{vswr:.3g}") if np.isfinite(vswr) else "∞",
                         zin_text(complex(sp['Zin'][k]))]
            tag = f"m{it['k']}" if it else ('odd' if k % 2 else '')
            tree.insert('', tk.END, values=vals, tags=(tag,) if tag else ())
            self.sp_tab_rows.append(vals)
        single = isinstance(zl, SingleTerm)
        ref = (f"port 1 {z0:g} Ω, port 2 {zl:.4g} Ω" if not single and zl is not None
               else f"{z0:g} Ω")
        self.sp_title_lbl.config(text=f"{info['title']}  —  {len(f)} points, {lo:.6g} – {hi:.6g} MHz "
                                      f"({'log' if log_sp else 'linear'})")
        self.sp_note_lbl.config(text=(
            f"Reference impedances: {ref}." + (" Singly terminated: S21 / S12 are the normalized transfer "
                                                "(as plotted)." if single else "")
            + "  Marker rows (highlighted) are exact at the marker frequencies."))
    
    def sp_table_text(self, sep="\t"):
        head = ['Freq (MHz)' if c == 'f' else c for c in getattr(self, 'sp_cols', ())]
        return "\n".join([sep.join(head)] + [sep.join(r) for r in self.sp_tab_rows])
    
    def sp_copy(self):
        if self.sp_tab_rows:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.sp_title_lbl.cget('text') + "\n" + self.sp_table_text())
    
    def sp_export_csv(self):
        if not self.sp_tab_rows:
            return
        p = filedialog.asksaveasfilename(parent=self.root, defaultextension=".csv",
                                         filetypes=[("CSV", "*.csv")])
        if not p:
            return
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write("# " + self.sp_title_lbl.cget('text') + "\n")
            fh.write("# " + self.sp_note_lbl.cget('text') + "\n")
            fh.write(self.sp_table_text(sep=",").replace(" Ω", "") + "\n")
    
    # ------------------------------------------------------------------
    # Schematic tab (the schematic used to sit under the response plots)
    # ------------------------------------------------------------------
    def build_sch_tab(self, parent):
        self.sch_args = None             # (arms, filter label, topology, source R, load) of the analysis
        self.sch_dirty = True
        self.sch_after = None
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(0, weight=1)
        pf = ttk.LabelFrame(parent, text="Filter Schematic", padding="5")
        pf.grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        pf.columnconfigure(0, weight=1)
        pf.rowconfigure(0, weight=1)
        self.sch_fig = Figure(figsize=(9, 4), dpi=100)
        self.sch_canvas = FigureCanvasTkAgg(self.sch_fig, master=pf)
        self.sch_canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.N, tk.S, tk.W, tk.E))
        tbf = ttk.Frame(pf)
        tbf.grid(row=1, column=0, sticky=(tk.W, tk.E))
        tb = NavigationToolbar2Tk(self.sch_canvas, tbf)
        tb.update()
        ttk.Button(tb, text="Save Figure...", command=lambda: self.aux_save_fig(self.sch_fig)).pack(
            side=tk.LEFT, padx=(10, 2))
        ttk.Label(tb, text="  Labels are sized to the window; values in the component table when "
                           "space is short.", foreground='gray').pack(side=tk.LEFT)
        self.sch_canvas.mpl_connect('resize_event', lambda e: self.sch_tab_changed(200))
        self.ax_sch = None
        self.sch_tab_update()
    
    def sch_tab_changed(self, delay=30):
        self.sch_dirty = True
        if not self._tab_visible(getattr(self, 'sch_tab', None)):
            return
        if self.sch_after is not None:
            try:
                self.root.after_cancel(self.sch_after)
            except tk.TclError:
                pass
        self.sch_after = self.root.after(delay, self.sch_tab_update)
    
    def sch_tab_update(self):
        if self.sch_after is not None:
            try:
                self.root.after_cancel(self.sch_after)
            except tk.TclError:
                pass
            self.sch_after = None
        self.sch_dirty = False
        fig = self.sch_fig
        fig.clear()
        ax = fig.add_subplot(111)
        ax.axis('off')
        self.ax_sch = ax
        if self.sch_args is None:
            ax.set_title('Filter Schematic', fontsize=11, fontweight='bold')
            ax.text(0.5, 0.5, "The schematic is drawn here after an analysis", transform=ax.transAxes,
                    ha='center', va='center', fontsize=10, color='gray')
        else:
            arms, label, topology, src_ohm, load_ohm = self.sch_args
            # lay the figure out first so the labels are sized from the final axes size
            ax.set_title(' ', fontsize=11, fontweight='bold')
            try:
                fig.tight_layout()
            except Exception:
                pass
            draw_schematic(ax, arms, label, topology, source_ohm=src_ohm, load_ohm=load_ohm)
        try:
            fig.tight_layout()
        except Exception:
            pass
        self.sch_canvas.draw_idle()
    
    def on_mouse_move(self, event):
        """Update cursor readout with every displayed curve at the nearest frequency"""
        if (event.inaxes is not None and event.inaxes is getattr(self, 'ax_smith', None)
                and getattr(self, 'smith_gamma', None) is not None and event.xdata is not None):
            # Smith chart: nearest point of the S11 trace to the mouse
            g = self.smith_gamma
            idx = int(np.nanargmin(np.abs(g - complex(event.xdata, event.ydata))))
            z = self.smith_zin[idx]
            ztxt = (f"{z.real:.4g} {'+' if z.imag >= 0 else '−'} j{abs(z.imag):.4g} Ω"
                    if np.isfinite(z) and abs(z) < 1e6 * self.smith_z0 else "∞ (open)")
            mag = abs(g[idx])
            vswr = (1 + mag) / (1 - mag) if mag < 1 - 1e-9 else float('inf')
            self.cursor_label.config(text=(
                f"Frequency: {self.current_freq_data[idx]:.3f} MHz  |  "
                f"S11: {20 * np.log10(max(mag, 1e-12)):.2f} dB ∠{np.degrees(np.angle(g[idx])):.1f}°  |  "
                f"|Γ|: {mag:.4f}  |  Zin: {ztxt}  |  VSWR: {vswr:.3f}" if vswr < 1000 else
                f"Frequency: {self.current_freq_data[idx]:.3f} MHz  |  |Γ|: {mag:.4f}  |  Zin: {ztxt}  |  VSWR: >1000"))
            return
        if event.inaxes in self.cursor_axes and self.current_freq_data is not None:
            try:
                x_mouse = event.xdata
                if x_mouse is None:
                    return
                idx = np.argmin(np.abs(self.current_freq_data - x_mouse))
                parts = [f"Frequency: {self.current_freq_data[idx]:.3f} MHz"]
                for name, data, fmt in self.cursor_series:
                    v = data[idx]
                    if np.isfinite(v):
                        txt = fmt(v)
                    elif np.isinf(v):
                        txt = "∞ (open)"
                    else:
                        txt = "-"
                    parts.append(f"{name}: {txt}")
                self.cursor_label.config(text="  |  ".join(parts))
            except Exception:
                pass
        else:
            if not event.inaxes:
                self.cursor_label.config(text="Hover over plot for cursor values")

def main():
    root = tk.Tk()
    app = FilterCalculatorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()