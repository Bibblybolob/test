(DEPLOY ROUTINE FOR 4-AXIS FLUIDNC)
(Assumes A-axis controls deploy mechanism)
(Adjust A angle and feed to match your hardware)

G21            (metric mode)
G90            (absolute positioning)
G94            (feed per minute)

(Go to a safe pose before deploying)
G0 X0 Y0 Z20

(Deploy: rotate A to 90 degrees)
G1 A90 F600
G4 P1          (hold 1 second)

(Retract deployment)
G1 A0 F600

M30
