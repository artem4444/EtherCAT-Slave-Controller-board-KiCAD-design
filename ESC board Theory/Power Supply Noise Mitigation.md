# Power Supply Noise Mitigation for ESC Board

## Problem Statement
Power supply cables routing near the ESC board can introduce noise that affects:
- EtherCAT communication timing (AX58100)
- SPI communication integrity (25MHz)
- Crystal oscillator stability (25MHz)
- ADC/DAC performance

## Noise Sources
1. **Switching Noise**: DC-DC converter switching harmonics
2. **Motor Drive Noise**: PWM/SVPWM switching from motor control
3. **Gearbox Noise**: High-frequency harmonics from mechanical components
4. **Ground Bounce**: Common-mode noise in power distribution

## Mitigation Strategies

### Strategy 1: Enhanced Cable Routing and Shielding

#### Power Cable Specifications
- **Construction**: 18 AWG, 2-conductor, XLPE insulation
- **Shielding**: 360° aluminum foil + braided copper shield
- **Filtering**: 22μH ferrite beads on both ends
- **Protection**: SMAJ28CA TVS diode, 1812L075/24DR resettable fuse
- **Grounding**: Shield connected to corpus ground

#### Cable Channel Isolation
```
Cable Channel Layout:
┌─────────────────────────────────────────────────────────────┐
│                    CABLE CHANNEL ISOLATION                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Channel 1: Power Cables (24V)                            │
│  • Shielded cable with ferrite beads                      │
│  • Dedicated ground return conductor                      │
│  • 10mm separation from signal cables                     │
│                                                             │
│  Channel 2: EtherCAT Cables                               │
│  • Shielded twisted pair (STP)                            │
│  • 100Ω differential impedance                            │
│  • Ferrite beads on both ends                             │
│                                                             │
│  Channel 3: Module Interface Cables                       │
│  • Shielded ribbon cable                                  │
│  • ESD protection diodes                                  │
│  • Ferrite beads on both ends                             │
└─────────────────────────────────────────────────────────────┘
```

### Strategy 2: Enhanced ESC Board Power Supply

#### Input Filtering Chain
```
24V Input → Ferrite Bead (22μH) → TVS Diode (SMAJ28CA) → Resettable Fuse (1812L075/24DR) → TPS54331DDA
```

#### Power Regulator Enhancements
- **Input Filtering**: 100μF + 100nF ceramic capacitors
- **Output Filtering**: 220μF tantalum + 100nF ceramic capacitors
- **Additional Filtering**: Ferrite bead on regulator output

#### Decoupling Strategy
- **High-Frequency**: 100nF ceramic caps <5mm from each VCC pin
- **Mid-Frequency**: 10μF ceramic caps every 10mm
- **Low-Frequency**: 220μF tantalum caps for power supply stability
- **Power Traces**: Ferrite beads on all power traces

### Strategy 3: PCB Layout Enhancements

#### 6-Layer PCB Design
- **Layer 1**: Signal routing (high-speed signals)
- **Layer 2**: Ground plane (continuous)
- **Layer 3**: Signal routing (internal)
- **Layer 4**: Signal routing (internal)
- **Layer 5**: Power plane (3.3V dedicated)
- **Layer 6**: Ground plane + signal routing

#### Ground Plane Strategy
- **Continuous Ground Planes**: Layers 2 and 6
- **Ground Stitching**: Vias every 5mm for ground continuity
- **Power Plane Isolation**: Dedicated 3.3V plane on Layer 5
- **Thermal Vias**: 20x 0.2mm vias under AX58100 for heat dissipation

### Strategy 4: Alternative Remote Power Distribution

#### Remote Power Distribution Box
```
External 24V → Power Distribution Box → Filtered 24V → ESC Board
```

#### Power Distribution Box Features
- **Input**: 24V from external supply
- **Filtering**: LC filter + ferrite beads
- **Output**: Clean 24V to ESC board
- **Location**: Outside corpus, near end-cap
- **Benefits**: Complete noise isolation, easier maintenance

## Implementation Recommendations

### Primary Solution (Recommended)
1. **Enhanced Cable Routing**: Use shielded power cables with ferrite beads
2. **Cable Channel Isolation**: 10mm separation between power and signal cables
3. **Enhanced ESC Board**: Improved power supply filtering and decoupling
4. **PCB Layout**: 6-layer design with dedicated ground planes

### Alternative Solution (If Noise Persists)
1. **Remote Power Distribution**: External power distribution box
2. **Complete Noise Isolation**: Power filtering outside corpus
3. **Simplified Internal Routing**: Only signal cables inside corpus

## Testing and Validation

### Noise Measurement
- **Power Supply Ripple**: <50mV peak-to-peak at 3.3V output
- **EtherCAT Timing Jitter**: <1μs timing variation
- **SPI Communication**: Error-free communication at 25MHz
- **Crystal Stability**: <±50ppm frequency stability

### EMI Testing
- **Radiated Emissions**: FCC Class A compliance
- **Conducted Emissions**: EN 55011 Class A compliance
- **Immunity**: EN 61000-4-3 (10V/m) compliance

## Cost Analysis

### Enhanced Cable Solution
- **Shielded Power Cables**: $5-10 per joint
- **Ferrite Beads**: $2-5 per joint
- **Additional Filtering**: $3-8 per joint
- **Total**: $10-23 per joint

### Remote Power Distribution
- **Power Distribution Box**: $20-40 per joint
- **Additional Cabling**: $5-10 per joint
- **Total**: $25-50 per joint

## Conclusion

The enhanced cable routing and shielding solution provides the best balance of:
- **Noise Reduction**: Effective power supply noise mitigation
- **Cost Effectiveness**: Reasonable additional cost
- **Maintainability**: Standard cable replacement procedures
- **Reliability**: Proven industrial-grade components

This solution ensures reliable operation of the ESC board while maintaining the integrated design approach within the joint corpus.
