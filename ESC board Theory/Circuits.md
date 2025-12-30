# ESC Board Internal Circuits

## 1. Voltage Divider Circuit

### **Purpose**: Feedback voltage sensing for TPS54331DDA regulator
### **Components**: R9 (10kΩ), R10 (3.3kΩ)
### **How it works**:
- Divides 3.3V output down to ~0.8V for VSENSE pin
- Formula: VOUT = VIN × (R2 / (R1 + R2))
- VOUT = 3.3V × (3.3kΩ / (10kΩ + 3.3kΩ)) = 0.82V
- Provides closed-loop feedback for voltage regulation

### **Connection**:
```
3.3V Output → R9 (10kΩ) → VSENSE Pin → R10 (3.3kΩ) → GND
```

---

## 2. Bootstrap Circuit

### **Purpose**: High-side gate drive for TPS54331DDA switching MOSFET
### **Components**: C1 (0.1μF capacitor)
### **How it works**:
- Creates floating voltage source that follows switching node
- When PH goes LOW: capacitor charges from VIN through internal diode
- When PH goes HIGH: capacitor provides extra voltage for gate drive
- Enables N-channel MOSFET to turn ON fully

### **Connection**:
```
BOOT Pin → C1 (0.1μF) → PH Pin
```

---

## 3. Slow-Start Circuit

### **Purpose**: Gradual output voltage ramp during startup
### **Components**: C2 (0.1μF capacitor)
### **How it works**:
- Capacitor connected to SS pin controls startup timing
- Prevents inrush current and output overshoot
- Capacitor value determines startup time
- Improves system stability during power-up

### **Connection**:
```
SS Pin → C2 (0.1μF) → GND
```

---

## 4. Compensation Network

### **Purpose**: Stabilizes feedback loop and prevents oscillations
### **Components**: R11 (22kΩ), C14 (470pF)
### **How it works**:
- Filters high-frequency noise in feedback loop
- Provides phase margin for stability
- Controls loop bandwidth for optimal response
- Prevents regulator oscillations

### **Connection**:
```
COMP Pin → R11 (22kΩ) → VSENSE Pin
           ↓
         C14 (470pF)
           ↓
          GND
```

---

## 5. Enable Circuit

### **Purpose**: Controls regulator ON/OFF state
### **Components**: R8 (100kΩ pull-up resistor)
### **How it works**:
- Pulls EN pin HIGH when VIN is present
- Keeps regulator always enabled during normal operation
- Weak pull-up prevents floating input
- Automatic enable/disable with power

### **Connection**:
```
VIN → R8 (100kΩ) → EN Pin
```

---

## 6. Buck Converter Circuit

### **Purpose**: 24V to 3.3V DC-DC conversion
### **Components**: U3 (TPS54331DDA), L1 (22μH), C1/C2 (220μF tantalum)
### **How it works**:
- High-side MOSFET switches between VIN and GND
- Inductor stores energy during ON time, releases during OFF time
- Output capacitors filter switching ripple
- PWM control adjusts duty cycle for regulation

### **Connection**:
```
VIN → U3 Pin 2 → U3 Pin 8 (PH) → L1 → 3.3V Output
```

---

## 7. Crystal Oscillator Circuit

### **Purpose**: Provides stable 25MHz clock for AX58100
### **Components**: Y1 (25MHz crystal), C11/C12 (18pF load capacitors)
### **How it works**:
- Crystal resonates at 25MHz with load capacitors
- Provides stable frequency reference
- Load capacitors set crystal frequency
- Essential for EtherCAT timing

### **Connection**:
```
XTAL_IN → Y1 Pin 1 → C11 (18pF) → GND
XTAL_OUT → Y1 Pin 2 → C12 (18pF) → GND
```

---

## 8. ESD Protection Circuit

### **Purpose**: Protects I/O lines from electrostatic discharge
### **Components**: D8-D11 (PESD3V3S1UL diodes)
### **How it works**:
- Clamps voltage spikes to safe levels
- Diverts ESD current to ground
- Protects sensitive IC inputs
- Required for external connectors

### **Connection**:
```
I/O Line → PESD3V3S1UL → GND
```

---

## 9. Power Distribution Circuit

### **Purpose**: Distributes 3.3V to all board sections
### **Components**: Multiple power rails and decoupling capacitors
### **How it works**:
- Single 3.3V source powers all digital circuits
- Decoupling capacitors provide local energy storage
- Reduces power supply noise
- Ensures stable operation

### **Connection**:
```
3.3V → C3-C10 (100nF) → GND (at each IC)
```

---

## 10. Overcurrent Protection Circuit

### **Purpose**: Protects board from overcurrent conditions
### **Components**: F1 (1812L075/24DR resettable fuse)
### **How it works**:
- PPTC (Polymeric Positive Temperature Coefficient) fuse
- Low resistance during normal operation
- High resistance when current exceeds 1.5A
- Automatically resets when fault is cleared

### **Connection**:
```
24V Input → F1 → VIN (U3)
```

---

## 11. Reverse Polarity Protection Circuit

### **Purpose**: Protects board from reverse polarity input
### **Components**: D2 (B340A-13-F Schottky diode)
### **How it works**:
- Schottky diode in series with power input
- Blocks reverse current flow
- Low forward voltage drop
- Protects downstream components

### **Connection**:
```
+24V Input → D2 Anode → D2 Cathode → F1
```

---

## 12. Overvoltage Protection Circuit

### **Purpose**: Protects EtherCAT interface from voltage spikes
### **Components**: D1 (SMAJ28CA TVS diode)
### **How it works**:
- Transient Voltage Suppressor (TVS) diode
- Clamps voltage spikes to 28V
- Fast response time
- Protects differential pairs

### **Connection**:
```
TX+ → D1 Anode → D1 Cathode → GND
```

---

## Circuit Integration

All these circuits work together to create a robust, reliable ESC board:

1. **Power Management**: Buck converter with feedback control
2. **Protection**: Multiple protection circuits for reliability
3. **Timing**: Crystal oscillator for precise timing
4. **Communication**: ESD protection for external interfaces
5. **Stability**: Compensation networks for stable operation

Each circuit serves a specific purpose while contributing to the overall system functionality and reliability.


# GND Terminals Layer 
in my design: GND functions as the negative terminal of your power supply

GND provides:
- Safety reference for chassis connection
- EMI shielding and noise reduction
- Common reference for all signals
- Protection against static discharge

*i can leave GND connections of capacitors into GND signs in schematics, because actually they will all be connected to GND (2nd) layer directly*

### floating voltage
floating voltage is a voltage source that "floats" or moves relative to ground, meaning its voltage level changes dynamically based on the circuit conditions

**voltage is only "floating" when it's not being actively driven by a source that can maintain it against circuit resistance**



# Pads

### TestPoints
TestPoints are essentially "measurement points" on your PCB that give you access to critical signals for testing, debugging, and validation. They're like small pads where you can touch a multimeter probe or oscilloscope to check if your circuit is working correctly

### MountingHolePad
MountingHolePad creates the mounting holes that allow your ESC board to be securely attached to the joint corpus using M3 bolts and L-shaped standoffs, while also providing EMI shielding through ground plane connection


The "vibration" feeling is caused by small current leakage through the resistance path from the negative terminal to the corpus to your hand, creating electrical stimulation of your nerves that feels like vibration or tingling
    the sensation of vibration or tingling can arise even when proper grounding exists, because current is distributed proportionally among all usable paths, not just the lowest-impedance one
         in DC circuits, "path with lowest impedance" is effectively the same as "path with lowest resistance"



# Hierarchical sheets
Hierarchical sheets allow you to break down complex designs into manageable, reusable sub-circuits


Sheet Pins for connection between sheets


KiCad uses a unified PCB design where all hierarchical sheets contribute to a single, synchronized PCB layout
for layers syncronization we just need to remember during the sheets encapsulated design phase: which layer is for which purpose

*Layer Assignment Strategy:*
Layer 1: High-speed signals (EtherCAT, SPI, clocks)
Layer 2: Ground plane (continuous)
Layer 3: General signals (I2C, UART, digital I/O)
Layer 4: General signals (configuration, status)
Layer 5: 3.3V power plane (dedicated)
Layer 6: Ground plane + 24V power routing