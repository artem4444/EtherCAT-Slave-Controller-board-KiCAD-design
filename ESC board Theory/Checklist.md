# 6-Layer PCB Design Comprehensive Checklist

## Pre-Design Phase
- [ ] **Design Requirements Review**
  - [ ] Functional requirements documented and verified
  - [ ] Performance specifications defined (speed, power, thermal)
  - [ ] Environmental conditions specified (temperature, humidity, vibration)
  - [ ] Compliance requirements identified (EMC, safety, regulatory)
  - [ ] Cost and timeline constraints established

- [ ] **Component Selection**
  - [ ] All components have valid part numbers and availability confirmed
  - [ ] Component datasheets reviewed for electrical specifications
  - [ ] Package types and footprints verified
  - [ ] Thermal characteristics analyzed
  - [ ] Cost and lead time considerations documented

## Layer Stack-up Design
- [ ] **Layer Assignment**
  - [ ] Layer 1: Signal (top) - high-speed signals, sensitive analog
  - [ ] Layer 2: Ground plane - solid, uninterrupted
  - [ ] Layer 3: Signal - internal routing layer
  - [ ] Layer 4: Power plane - main power distribution
  - [ ] Layer 5: Signal - internal routing layer
  - [ ] Layer 6: Signal (bottom) - low-speed signals, power traces

- [ ] **Stack-up Verification**
  - [ ] Impedance calculations completed for all signal layers
  - [ ] Target impedances: 50Ω single-ended, 100Ω differential
  - [ ] Stack-up thickness and dielectric constants verified
  - [ ] Via aspect ratio within manufacturing limits (< 8:1)
  - [ ] Copper weights appropriate for current requirements

## Schematic Design
- [ ] **Electrical Design**
  - [ ] All nets properly connected and labeled
  - [ ] Power and ground nets clearly identified
  - [ ] Decoupling capacitors placed near ICs
  - [ ] Pull-up/pull-down resistors sized correctly
  - [ ] Series termination resistors for high-speed signals
  - [ ] ESD protection devices where required

- [ ] **Signal Integrity**
  - [ ] Clock distribution network designed
  - [ ] Differential pair routing planned
  - [ ] Length matching requirements defined
  - [ ] Crosstalk analysis completed
  - [ ] Rise/fall time considerations addressed

- [ ] **Power Distribution**
  - [ ] Power tree analysis completed
  - [ ] Voltage regulator specifications verified
  - [ ] Current requirements calculated for all rails
  - [ ] Power sequencing requirements defined
  - [ ] Inrush current protection implemented

## PCB Layout Design
- [ ] **Component Placement**
  - [ ] Critical components placed first (connectors, crystals, regulators)
  - [ ] High-speed components grouped together
  - [ ] Analog and digital sections separated
  - [ ] Thermal considerations addressed
  - [ ] Mechanical constraints satisfied
  - [ ] Assembly and test access provided

- [ ] **Routing Guidelines**
  - [ ] High-speed signals routed on outer layers when possible
  - [ ] Differential pairs routed with proper spacing
  - [ ] Clock signals isolated from other traces
  - [ ] Power traces sized for current requirements
  - [ ] Via usage minimized for high-speed signals
  - [ ] 90-degree angles avoided in high-speed routing

- [ ] **Via Design**
  - [ ] Via sizes appropriate for current and manufacturing
  - [ ] Via-in-pad design reviewed for manufacturability
  - [ ] Blind/buried vias used only when necessary
  - [ ] Via stitching for power/ground planes
  - [ ] Anti-pad sizes adequate for impedance control

## Power Integrity
- [ ] **Power Plane Design**
  - [ ] Solid power planes for main voltages
  - [ ] Power plane splits designed to avoid signal crossing
  - [ ] Decoupling capacitor placement optimized
  - [ ] Power plane resonance analysis completed
  - [ ] Current density analysis performed

- [ ] **Ground System**
  - [ ] Solid ground planes on layers 2 and 4
  - [ ] Ground stitching vias placed regularly
  - [ ] Ground return paths for all signals verified
  - [ ] Ground plane splits minimized
  - [ ] Chassis ground connection planned

## Signal Integrity
- [ ] **High-Speed Design**
  - [ ] Trace impedance controlled (50Ω single, 100Ω differential)
  - [ ] Length matching within tolerance (±0.1mm for critical pairs)
  - [ ] Crosstalk analysis completed (<3% for adjacent traces)
  - [ ] Via stub effects minimized
  - [ ] Reference plane continuity maintained

- [ ] **EMI/EMC Considerations**
  - [ ] Clock signals kept away from board edges
  - [ ] Ground plane extends beyond signal layers
  - [ ] Filtering components placed at connectors
  - [ ] Shielding requirements identified
  - [ ] Common-mode choke placement planned

## Thermal Management
- [ ] **Thermal Analysis**
  - [ ] Power dissipation calculated for all components
  - [ ] Thermal vias placed under high-power components
  - [ ] Heat sink mounting planned
  - [ ] Airflow considerations addressed
  - [ ] Temperature rise analysis completed

- [ ] **Thermal Relief**
  - [ ] Thermal relief pads for through-hole components
  - [ ] Copper pour connections designed for heat spreading
  - [ ] Thermal vias in power planes
  - [ ] Component spacing for heat dissipation

## Manufacturing Considerations
- [ ] **Design for Manufacturing (DFM)**
  - [ ] Minimum trace width/space within fab capabilities
  - [ ] Via sizes within manufacturing limits
  - [ ] Solder mask openings adequate
  - [ ] Silkscreen text readable and non-overlapping
  - [ ] Test point access provided

- [ ] **Assembly Considerations**
  - [ ] Component orientation consistent
  - [ ] Pick-and-place machine compatibility
  - [ ] Reflow soldering temperature profile considered
  - [ ] Hand assembly access where required
  - [ ] Rework access planned

## Testing and Validation
- [ ] **Test Points**
  - [ ] Critical signals accessible for probing
  - [ ] Power supply test points provided
  - [ ] Ground test points available
  - [ ] High-speed signal test points planned
  - [ ] In-circuit test (ICT) access considered

- [ ] **Boundary Scan**
  - [ ] JTAG connector placed and routed
  - [ ] Boundary scan chain verified
  - [ ] Test coverage analysis completed

## Documentation
- [ ] **Design Documentation**
  - [ ] Schematic properly annotated and reviewed
  - [ ] Bill of materials (BOM) complete and accurate
  - [ ] Assembly drawings created
  - [ ] Test procedures documented
  - [ ] Design notes and assumptions recorded

- [ ] **Fabrication Documentation**
  - [ ] Gerber files generated and verified
  - [ ] Drill files accurate
  - [ ] Pick-and-place files generated
  - [ ] Assembly drawings complete
  - [ ] Fabrication notes provided

## Final Verification
- [ ] **Design Rule Check (DRC)**
  - [ ] All DRC errors resolved
  - [ ] Electrical rule check (ERC) passed
  - [ ] Netlist verification completed
  - [ ] 3D model review performed

- [ ] **Cross-Reference Verification**
  - [ ] Schematic and PCB layout match
  - [ ] BOM matches placed components
  - [ ] Net names consistent between schematic and PCB
  - [ ] Component values verified

- [ ] **Final Review**
  - [ ] Peer review completed
  - [ ] Customer requirements verified
  - [ ] Manufacturing partner consulted
  - [ ] Risk assessment completed
  - [ ] Sign-off obtained from all stakeholders

## Post-Design Phase
- [ ] **Prototype Planning**
  - [ ] Prototype quantity determined
  - [ ] Test plan developed
  - [ ] Debug strategy planned
  - [ ] Iteration plan established

- [ ] **Production Readiness**
  - [ ] Design validated with prototype
  - [ ] Manufacturing process verified
  - [ ] Quality control procedures established
  - [ ] Documentation updated based on learnings

---

## Notes
- This checklist should be completed for each design iteration
- Items marked as "N/A" should be documented with justification
- All critical items must be verified before design release
- Regular updates to this checklist based on lessons learned

## Sign-off
- [ ] Design Engineer: _________________ Date: _________
- [ ] Senior Engineer: _________________ Date: _________
- [ ] Project Manager: _________________ Date: _________
- [ ] Manufacturing Engineer: _________ Date: _________
