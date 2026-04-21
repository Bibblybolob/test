(4-AXIS CALIBRATION ROUTINE)
(Load this file and run each block one at a time.)
(Measure actual travel and use calc_steps.py to update steps_per_mm.)

G21            (mm)
G90            (absolute)
G94            (feed per min)

(----- X AXIS TEST -----)
G0 X0 Y0 Z20 A0
G1 X100 F600
M0 (Measure X travel: expected 100mm)
G0 X0

(----- Y AXIS TEST -----)
G1 Y100 F600
M0 (Measure Y travel: expected 100mm)
G0 Y0

(----- Z AXIS TEST -----)
G1 Z40 F300
M0 (Measure Z travel: expected 20mm from Z20 to Z40)
G0 Z20

(----- A AXIS TEST -----)
G1 A90 F300
M0 (Measure A rotation: expected 90 degrees)
G0 A0

M30
