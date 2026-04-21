# ESP32 to Stepper Driver Pin Diagram (4-Axis)

This diagram matches the current FluidNC pin assignment in this workspace.

## 1) Control Signal Mapping (ESP32 -> Driver Inputs)

Use one external stepper driver per motor. The table below maps each axis from ESP32 to the driver control inputs.

| Axis | ESP32 Step | ESP32 Dir | ESP32 Enable | Driver Inputs |
|---|---:|---:|---:|---|
| X | GPIO26 | GPIO27 | GPIO25 | STEP, DIR, EN |
| Y | GPIO14 | GPIO12 | GPIO13 | STEP, DIR, EN |
| Z | GPIO33 | GPIO15 | GPIO32 | STEP, DIR, EN |
| A | GPIO4  | GPIO16 | GPIO17 | STEP, DIR, EN |

## 2) Wiring Diagram (Signals + Power)

```mermaid
flowchart LR
  subgraph ESP32[ESP32 Running FluidNC]
    XST[GPIO26 X_STEP]
    XDR[GPIO27 X_DIR]
    XEN[GPIO25 X_EN]

    YST[GPIO14 Y_STEP]
    YDR[GPIO12 Y_DIR]
    YEN[GPIO13 Y_EN]

    ZST[GPIO33 Z_STEP]
    ZDR[GPIO15 Z_DIR]
    ZEN[GPIO32 Z_EN]

    AST[GPIO4 A_STEP]
    ADR[GPIO16 A_DIR]
    AEN[GPIO17 A_EN]

    GNDESP[ESP32 GND]
  end

  subgraph XDRV[X Axis Stepper Driver]
    X_STEP_IN[STEP]
    X_DIR_IN[DIR]
    X_EN_IN[EN]
    XA[A+]
    XA2[A-]
    XB[B+]
    XB2[B-]
    XV[V+]
    XVM[V-]
  end

  subgraph YDRV[Y Axis Stepper Driver]
    Y_STEP_IN[STEP]
    Y_DIR_IN[DIR]
    Y_EN_IN[EN]
    YA[A+]
    YA2[A-]
    YB[B+]
    YB2[B-]
    YV[V+]
    YVM[V-]
  end

  subgraph ZDRV[Z Axis Stepper Driver]
    Z_STEP_IN[STEP]
    Z_DIR_IN[DIR]
    Z_EN_IN[EN]
    ZA[A+]
    ZA2[A-]
    ZB[B+]
    ZB2[B-]
    ZV[V+]
    ZVM[V-]
  end

  subgraph ADRV[A Axis Stepper Driver]
    A_STEP_IN[STEP]
    A_DIR_IN[DIR]
    A_EN_IN[EN]
    AA[A+]
    AA2[A-]
    AB[B+]
    AB2[B-]
    AV[V+]
    AVM[V-]
  end

  subgraph PSU[Motor Power Supply (Typical 24V)]
    PSV[+V]
    PSM[-V]
  end

  subgraph XMOTOR[X Stepper Motor]
    XMA[Coil A]
    XMB[Coil B]
  end

  subgraph YMOTOR[Y Stepper Motor]
    YMA[Coil A]
    YMB[Coil B]
  end

  subgraph ZMOTOR[Z Stepper Motor]
    ZMA[Coil A]
    ZMB[Coil B]
  end

  subgraph AMOTOR[A Stepper Motor]
    AMA[Coil A]
    AMB[Coil B]
  end

  XST --> X_STEP_IN
  XDR --> X_DIR_IN
  XEN --> X_EN_IN

  YST --> Y_STEP_IN
  YDR --> Y_DIR_IN
  YEN --> Y_EN_IN

  ZST --> Z_STEP_IN
  ZDR --> Z_DIR_IN
  ZEN --> Z_EN_IN

  AST --> A_STEP_IN
  ADR --> A_DIR_IN
  AEN --> A_EN_IN

  GNDESP --- XDRV
  GNDESP --- YDRV
  GNDESP --- ZDRV
  GNDESP --- ADRV

  PSV --> XV
  PSV --> YV
  PSV --> ZV
  PSV --> AV

  PSM --> XVM
  PSM --> YVM
  PSM --> ZVM
  PSM --> AVM

  XA --> XMA
  XA2 --> XMA
  XB --> XMB
  XB2 --> XMB

  YA --> YMA
  YA2 --> YMA
  YB --> YMB
  YB2 --> YMB

  ZA --> ZMA
  ZA2 --> ZMA
  ZB --> ZMB
  ZB2 --> ZMB

  AA --> AMA
  AA2 --> AMA
  AB --> AMB
  AB2 --> AMB
```

## 3) Driver Current for 2.4A Motors

- Set motor current on the driver hardware (DIP switches or Vref), not in FluidNC YAML.
- Start around 80-90% of rated current and tune upward while checking motor and driver temperature.
- Use drivers that can sustain your required phase current with thermal margin.

## 4) Important Notes

- ESP32 GPIO pins are control signals only. They do not power stepper motors.
- Keep a common signal reference between ESP32 and driver logic side unless your interface is fully isolated by design.
- If your driver requires 5V logic or optocoupler input current higher than ESP32 GPIO can supply, add a proper level-shifting or line-driver interface.
- Verify motor coil pairs with a multimeter before connecting to A+/A-/B+/B-.
