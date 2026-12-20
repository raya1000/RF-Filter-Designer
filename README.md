# RF Filter LC Designer

Python / Tkinter program for designing and analysing lumped-element (LC) RF filters, developed by Ray Anderson, WB6TPU, with assistance from Claude.ai.

Current release: **rev69** — `RF_filter_LC_designer_rev69.py`
Documentation: `README_RF_Filter_Designer_rev69.pdf`

## Features

- Butterworth, Chebyshev, Bessel, Gaussian, Cauer (elliptic), Legendre and Inverse Chebyshev prototypes, odd or even order
- Low-pass, high-pass, band-pass and band-stop; T / Pi ladders and coupled-resonator band-pass forms; doubly or singly terminated
- Exact or E24 / E48 / E96 part values, editable values and per-part Q
- S21 / S11 (magnitude and phase), group delay, VSWR, Zin, Smith chart, step response and S-parameter table
- Draggable markers, live cursor readout, limit lines, user dB scale, Tune mode (mouse wheel or arrow keys)
- Monte Carlo analysis with statistics and sensitivity, element voltage and current stress
- Export to SPICE (.cir), LTspice (.asc), uSimmics / QucsStudio (.sch) and Touchstone

## Requirements

Python 3 with tkinter, numpy, scipy and matplotlib:

    pip install numpy scipy matplotlib

## Run

    python RF_filter_LC_designer_rev69.py
