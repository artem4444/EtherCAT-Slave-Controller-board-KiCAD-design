# ESCb Form - Ring-Shaped Design
*ring-shaped design to accommodate hollow shaft cable routing*
Ring-shaped PCB design enables central cable routing through hollow shafts

**85mm OD × 20mm ID ring-shaped ESC board with 4mm clearance from corpus ID**
  for it to fit in 100mm OD corpus with hollow shaft routing
    Use standard ring-shaped PCB manufacturing
    Maintain all component functionality around central opening  

## Mounting with flanges
M3 bolts will look towards the board from sides (from holes in Joint corpus) and levitate it via bolt-connectors on the board

ESC board is positioned parallel to the bolts, which means it needs connectors that are perpendicular to the bolt direction

connectors on the board for M3 bolts holding it:

L shaped standoff pcb clamp
  *i need L shaped standoffs and bolts in the PCB to mount the ESC board: M3 bolts from corpsu will go to perpendicular to board part of standoff, bolts from the board will go to parallel part of the standoff*
  see Joint Doc for multi board/shield connection and mounting description


## Corpus ID
corpus ID should be 100mm ID, not 84mm ID, to accommodate:
ESC board: 85mm OD
Required clearance: 4mm (as specified)
Total required: 85mm + 4mm = 89mm minimum
Recommended corpus ID: 100mm (provides 7.5mm clearance)



# 6-layers Architecture
Layer 1: High-speed signals (Ethernet differential pairs, SPI, clocks)
Layer 2: Ground plane (continuous)
Layer 3: General signal routing (I2C, UART, digital I/O)
Layer 4: General signal routing (configuration, status signals)
Layer 5: 3.3V power plane (dedicated)
Layer 6: Ground plane + 24V power routing

*stm32h7 should be located closer to SPI/EtherCAT connector, but ethercat traces should go underneath the stm32 subcircuit to ax58100*

# Flashing binaries

### Post-Manufacturing EEPROM Flashing:
1. Board manufactured with all components soldered
2. STM32H7 boots up first
3. STM32H7 sends SPI commands to AX58100
4. AX58100 executes I2C transactions to EEPROM
5. EEPROM gets programmed with EtherCAT configuration
6. AX58100 reads EEPROM and starts EtherCAT

STM32H7 (Master) → SPI → AX58100 (Slave) → I2C → EEPROM (Slave)
  STM32H7 can hold all possible configurations of the EEPROM binary in it's memory and load the version, chosen based on debugger interface commands, on boot up

### Configuration via Debugger Interface:
- **ST-Link Connection**: Connect ST-Link to Joint Cap debugger connector
- **Configuration Method**: Use STM32CubeIDE or STM32CubeProgrammer
- **EEPROM Programming**: STM32H7 programs EEPROM based on debugger commands
- **Benefits**: 
  - No physical DIP switches required
  - Remote configuration capability
  - Full debugging and monitoring access
  - Simplified board design


# Cables inside the Joint

Through-Cables (2 types):
EtherCAT Cable: 8 wires
Power Distribution Cable: 2 wires

Local Cables (7 types):
BLDC Motor Power: 4 wires
Motor Encoder: 4 wires
Output Encoder: 4 wires
24V EM Brake: 2 wires
RJ45 to JST XH-10: 12 wires
M12 to JST XH-2: 2 wires
Debugger Cable: 10 wires

Total: 9 different cable types with 48 total wires


all cables in Joint lie in hollow shaft tunnel at their own z-axis piece; none of them lies through all Joint, because all of them are connected to some components
exceptions: EtherCAT Cable and Power Distribution Cable, but EtherCAT Cable and Power Distribution Cable that enter and leave the joint are different physical cables, but they are connected and processed by the ESC board subcircuits


daisy-chain power distribution system where each joint consumes what it needs and passes the rest through to the next joint
Power Management Circuit:
├── Input: 24V from previous joint
├── Processing: 24V → 3.3V conversion (LMQ66430R5RXBR)
├── Local Distribution: 3.3V to ESC board components
└── Output: 24V continues to next joint

# List of ESC board Connectors 

## J3: JST XH-2 - Power Input
Pin 1: +24V Input - **Power Distribution**
Pin 2: GND - **Power Distribution**

## J4: JST XH-10 - Communication Interface
Pin 1:  TX+ (EtherCAT differential pair) - **EtherCAT Protocol**
Pin 2:  TX- (EtherCAT differential pair) - **EtherCAT Protocol**
Pin 3:  RX+ (EtherCAT differential pair) - **EtherCAT Protocol**
Pin 4:  RX- (EtherCAT differential pair) - **EtherCAT Protocol**
Pin 5:  GND (EtherCAT shield) - **EtherCAT Protocol**
Pin 6:  GND (Signal return) - **EtherCAT Protocol**
Pin 7:  SPI_CLK (Clock signal) - **SPI Protocol**
Pin 8:  SPI_MOSI (Master Out, Slave In) - **SPI Protocol**
Pin 9:  SPI_MISO (Master In, Slave Out) - **SPI Protocol**
Pin 10: SPI_CS (Chip Select) - **SPI Protocol**
Pin 11: +3.3V Out - **Power Distribution** (for external devices)
Pin 12: GND - **Power Distribution** (for external devices)

## J7: JST XH-4 - Power Output
Pin 1: +24V Out - **Power Distribution** (for entire ESC board system)
Pin 2: GND - **Power Distribution**
Pin 3: +3.3V Out - **Power Distribution** (for digital logic)
Pin 4: GND - **Power Distribution**

## J8: JST XH-4 - Digital I/O
Pin 1: DIO_1 - **Standalone Protocol** (Step/Direction, PWM, UART, I2C, Encoder)
Pin 2: DIO_2 - **Standalone Protocol** (Step/Direction, PWM, UART, I2C, Encoder)
Pin 3: +3.3V Out - **Power Distribution** (for external devices)
Pin 4: GND - **Power Distribution**

**Design Philosophy**: Separate connectors for different functions to minimize noise coupling and improve signal integrity


# Connector Positioning for Hollow Shaft
all current connectors are positioned around the outer edge of the ring


Ring Board (85mm OD × 20mm ID):
├── J3: Power Input (Ring sector 0-60°) - JST XH-2
│   ├── Orientation: L-shaped, facing UPWARD (toward joint cap)
│   ├── Mounting: L-shaped JST XH-2, 2.54mm pitch
│   └── Height: 8.5mm above PCB surface
├── J4: Communication Interface (Ring sector 60-150°) - JST XH-10  
│   ├── Orientation: L-shaped, facing UPWARD (toward joint cap)
│   ├── Mounting: L-shaped JST XH-10, 2.54mm pitch
│   └── Height: 8.5mm above PCB surface
├── J5: SWD/JTAG Programming (Ring sector 150-210°) - Tag-Connect
│   ├── Orientation: L-shaped, facing UPWARD (toward joint cap)
│   ├── Mounting: L-shaped Tag-Connect header, 2.54mm pitch
│   └── Height: 3.5mm above PCB surface
├── J7: Power Output (Ring sector 210-270°) - JST XH-4
│   ├── Orientation: L-shaped, facing DOWNWARD (toward local components)
│   ├── Mounting: L-shaped JST XH-4, 2.54mm pitch
│   └── Height: 8.5mm above PCB surface
└── J8: Digital I/O (Ring sector 270-360°) - JST XH-4
    ├── Orientation: L-shaped, facing DOWNWARD (toward local components)
    ├── Mounting: L-shaped JST XH-4, 2.54mm pitch
    └── Height: 8.5mm above PCB surface

L-shaped connectors looking upward for cables going from top and downwards for cable going down

## Debugger Interface in Joint Cap

**J9: Debugger Connector (Joint Cap)**
- **Type**: SWD/JTAG Programming Interface
- **Connection**: Cable from Joint Cap to ESC board J5
- **Purpose**: Configuration, programming, and debugging via ST-Link
- **Benefits**: 
  - Eliminates need for DIP switches and LEDs on ESC board
  - Reduces component count and complexity
  - Provides full debugging capabilities
  - Enables remote configuration and monitoring



# Traces Configurations

## Layer 1: High-Speed Signals (Ethernet differential pairs, SPI, clocks)

### EtherCAT Differential Pairs (TX+/TX-, RX+/RX-)
- **Width**: 0.15mm (6 mil)
- **Spacing**: 0.15mm (6 mil) between pairs
- **Impedance**: 100Ω differential
- **Length matching**: ±0.1mm tolerance

### SPI Signals (CLK, MOSI, MISO, CS)
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended
- **Length matching**: ±0.5mm tolerance

### Clock Signals (25MHz)
- **Width**: 0.15mm (6 mil)
- **Spacing**: 0.3mm (12 mil) from other signals
- **Impedance**: 50Ω single-ended
- **Length**: Keep as short as possible

## Layer 2: Ground Plane (Continuous)
- **No traces** - continuous ground plane only
- **Via stitching**: Every 5mm for layer connections

## Layer 3: General Signal Routing (I2C, UART, digital I/O)

### I2C Signals (SDA, SCL)
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended
- **Pull-up resistors**: 10kΩ

### UART Signals (TX, RX)
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended

### Digital I/O (DIO_1, DIO_2)
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended

## Layer 4: General Signal Routing (Configuration, status signals)

### Debugger Signals (SWD/JTAG)
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended

### Test Points
- **Width**: 0.2mm (8 mil)
- **Spacing**: 0.2mm (8 mil)
- **Impedance**: 50Ω single-ended

## Layer 5: 3.3V Power Plane (Dedicated)
- **Power traces**: 0.5mm (20 mil) minimum
- **High-current traces**: 1.0mm (40 mil) for >1A
- **Via connections**: Multiple vias for current distribution

## Layer 6: Ground Plane + 24V Power Routing

### 24V Power Traces
- **Width**: 1.0mm (40 mil) minimum
- **High-current sections**: 2.0mm (80 mil) for >3A
- **Via connections**: Multiple vias for current distribution

### Ground Traces
- **Width**: 0.5mm (20 mil) minimum
- **High-current sections**: 1.0mm (40 mil)

## Trace Width Specifications by Signal Type

### High-Frequency Signals
- **EtherCAT (100 MHz)**: 0.15mm width, 100Ω differential
- **SPI (25 MHz)**: 0.2mm width, 50Ω single-ended
- **Clock (25 MHz)**: 0.15mm width, 50Ω single-ended

### General Signals
- **I2C**: 0.2mm width, 50Ω single-ended
- **UART**: 0.2mm width, 50Ω single-ended
- **Digital I/O**: 0.2mm width, 50Ω single-ended
- **Debugger**: 0.2mm width, 50Ω single-ended
- **Test Points**: 0.2mm width, 50Ω single-ended

### Power Distribution
- **3.3V traces**: 0.5-1.0mm width, low impedance
- **24V traces**: 1.0-2.0mm width, low impedance
- **Ground traces**: 0.5-1.0mm width, low impedance

## Current-Carrying Capacity
- **0.2mm (8 mil)**: 0.5A
- **0.5mm (20 mil)**: 1.0A
- **1.0mm (40 mil)**: 2.0A
- **2.0mm (80 mil)**: 4.0A

## Via Specifications
- **Signal vias**: 0.2mm drill, 0.4mm pad
- **Power vias**: 0.3mm drill, 0.6mm pad
- **Ground vias**: 0.2mm drill, 0.4mm pad

## Crossing Rules
When traces need to cross:
Trace on Layer 1 → Via → Trace on Layer 3 → Via → Trace on Layer 1




# Sub-Circuits
ESC_Board.kicad_sch (85mm OD × 20mm ID ring-shaped board)
├── Power Management.sch   (Position: Ring sector 0-90°)
├── ESC AX58100.sch   (Position: Ring sector 90-180°) 
├── MCU STM32H7.sch              (Position: Ring sector 180-270°)
├── Communication Connectors.sch       (Position: Ring sector 270-360°)


small addings:
─ Debugger_Interface.sch (Position: 5 to 25mm X, 10 to 20mm Y)
  SWD/JTAG Programming Interface



# Subcircuit Interconnections

## EXTERNAL POWER CONNECTIONS
### Power Input → Power Management (2 connections)
- J3 Pin 1 (+24V) → Power Management VIN
- J3 Pin 2 (GND) → Layer 2 (GND plane)

### Power Output → External Systems (4 connections)
- Power Management VIN → J7 Pin 1 (+24V Out)
- Layer 2 (GND plane) → J7 Pin 2 (GND)
- Power Management VCC_3V3 → J7 Pin 3 (+3.3V Out)
- Layer 2 (GND plane) → J7 Pin 4 (GND)

## POWER DISTRIBUTION CONNECTIONS
### Power Management → All Subcircuits
- VCC_3V3: Power Management → STM32H7, AX58100, EEPROM, Crystal, LEDs, Connectors
- GND: Power Management → All subcircuits via Layer 2 (GND plane)
- VIN_24V_PASSTHRU: Power Management → J7 (24V output to external systems)


## COMMUNICATION INTERFACES

### STM32H7 ↔ AX58100 (SPI Interface - 8 connections)
- SPI1_SCK (PA5) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 43 (MSCLK)
- SPI1_MISO (PA6) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 6 (SPI_MISO)  
- SPI1_MOSI (PA7) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 47 (MMOSI)
- SPI1_NSS (PA4) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 64 (NSS/CS)
- GPIO_INT (PA3) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 51 (MINT)
- GPIO_RST (PA2) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 57 (RSTN)
- VCC_3V3 ←→ LC Filter (1μH + 10μF) ←→ VCC_3V3
- GND ←→ Layer 2 (GND plane) ←→ GND

### STM32H7 ↔ EEEEPROM (U2: 24LC64-I/SN of AX58100): this is I2C
- I2C1_SCL (PB8) ←→ EEPROM Pin 6 (SCL)
- I2C1_SDA (PB9) ←→ EEPROM Pin 5 (SDA)
- VCC_3V3 ←→ EEPROM Pin 8 (VCC)
- GND ←→ EEPROM Pin 4 (GND)

### STM32H7 ↔ Debugger Interface (10 connections)
- VCC_3V3 → J5 Pin 1 (VCC)
- SWDIO (PA13) → J5 Pin 2 (SWDIO)
- GND → J5 Pin 3 (GND)
- SWCLK (PA14) → J5 Pin 4 (SWCLK)
- GND → J5 Pin 5 (GND)
- SWO (PB3) → J5 Pin 6 (SWO)
- GND → J5 Pin 7 (GND)
- NRST (NRST) → J5 Pin 8 (NRST)
- GND → J5 Pin 9 (GND)
- GND → J5 Pin 10 (GND)

### STM32H7 ↔ STM32G4 Motor Control (SPI - 4 connections):
- SPI1_SCK (PA5) → J8 Pin 1 (SPI_CLK)
- SPI1_MOSI (PA7) → J8 Pin 2 (SPI_MOSI)
- SPI1_MISO (PA6) ← J8 Pin 3 (SPI_MISO)
- SPI1_NSS (PA4) → J8 Pin 4 (SPI_CS)
- VCC_3V3 → J8 Pin 5 (3.3V Out)
- GND → J8 Pin 6 (GND)



### AX58100 ↔ External Connectors (EtherCAT + SPI - 12 connections)
- AX58100 P1_TXOP (Pin 23) → J4 Pin 1 (TX+)
- AX58100 P1_TXON (Pin 24) → J4 Pin 2 (TX-)
- AX58100 P1_RXIP (Pin 25) ← J4 Pin 3 (RX+)
- AX58100 P1_RXIN (Pin 26) ← J4 Pin 4 (RX-)
- AX58100 GND ← J4 Pin 5 (GND Shield)
- AX58100 GND ← J4 Pin 6 (GND Signal)
- AX58100 MSCLK (Pin 43) → J4 Pin 7 (SPI_CLK)
- AX58100 MMOSI (Pin 47) → J4 Pin 8 (SPI_MOSI)
- AX58100 SPI_MISO (Pin 6) ← J4 Pin 9 (SPI_MISO)
- AX58100 NSS/CS (Pin 64) → J4 Pin 10 (SPI_CS)
- VCC_3V3 → J4 Pin 11 (3.3V Out)
- GND → J4 Pin 12 (GND)






# 1. Power Management subcircuit
  Power_Supply_24V_to_3V3.sch

**Functions:**
- 24V to 3.3V DC-DC conversion with high efficiency (>90%)
- Power distribution to all board sections
- Input power protection and filtering
- Thermal management and current limiting
- Ultra-low EMI operation for EtherCAT compliance

**Components:**
- **U3**: LMQ66430R5RXBR Power Regulator (QFN-20, 24V→3.3V, 3A, Ultra-low EMI)
- **L1**: 1µH Power Inductor (optimized for 3A operation)
- **Cout**: 3x 10µF Output Capacitors (low ESR, 25V rating)
- **Cin**: 4.7µF Input Capacitor (low ESR, 50V rating)
- **Cvcc**: 1µF VCC Capacitor (bypass capacitor)
- **Rt**: 7.15kΩ Timing Resistor
- **Rfbb**: 10kΩ Feedback Bottom Resistor
- **Rfbt**: 23.2kΩ Feedback Top Resistor
- **F1**: Resettable Fuse (1812L075/24DR, 0.75A hold, 1.5A trip, 24V)
- **D1**: TVS Diode (SMAJ28CA, 28V, 400W) for input overvoltage protection
- **D2**: Schottky Diode (B340A-13-F, 40V, 3A) for reverse polarity protection

**Design Notes:**
- **No Reset Button**: Power cycle reset provides complete hardware reset
- **Reset Circuit**: R23 (10kΩ pull-up) and C30 (100nF timing) for proper reset operation
- **EMI Filtering**: Built-in EMI filter components for ultra-low EMI operation
- **Protection**: Complete input protection with fuse, TVS diode, and reverse polarity protection

**Optimal Design Choice:**
- **LMQ66430R5RXBR**: Selected for 3A output, ultra-low EMI, and minimal complexity (9 base components)
- **Alternative**: LMQ66420R5RXBR if 2A output is sufficient
- **Benefits**: Ultra-low EMI operation, high efficiency (>90%), integrated protection features
- **EMI Compliance**: Optimized for EtherCAT network compliance and reduced interference


### manually reecreating schematic from TI webench: no ready files provided: only BOM and scheme in svg

*i can choose layers for all connecions from schematic later, according to decided purposes of each layer: all i neeed is to add in pcb layout app holes connecting traces from 2 layers*

### PM subcircuit improvements to do:
Add these 3-4 components:
Input Fuse (F1): In series with Vin, before the EMI filter
TVS Diode (D1): Across Vin rails, after fuse
Reverse Polarity (D2): In series after fuse
Verify/Upgrade Cout: Ensure 25V+ voltage rating


### result workflow
Vin → [F1: Fuse] → [D2: Reverse Polarity] → [EMI Filter] → 
      [D1: TVS] → VIN (LMQ66430RXB) → SW → [L1] → 
      [Cout: 10µF/25V] → Vout (3.3V, 3A)


LMQ66430RXB is a complete buck converter IC that handles the entire 24V to 3.3V conversion by itself. No second IC is required

*negative traces from all other subcircuits wont get to the Power Management subcircuit: instead they will got to common GND layer 2*

Power Management Subcircuit Ground:
LMQ66430RXB GND pins → Local ground connections → Via to Layer 2 (GND plane)

Other Subcircuits Ground:
AX58100 GND pins → Via to Layer 2 (GND plane)
EEPROM GND pins → Via to Layer 2 (GND plane)  
Crystal GND pins → Via to Layer 2 (GND plane)
LEDs GND pins → Via to Layer 2 (GND plane)
Connectors GND pins → Via to Layer 2 (GND plane)


*buck converter with its supporting components efficiently converts the entire 14-28V input range to a stable 3.3V output*

I'll explain all the components in the LMQ66430RXB DC-DC buck converter schematic you've shown:

## Input Section (Left Side)

### Power Input
- **Vin (Battery symbol):** DC input voltage source
- **Rz:** Source impedance resistor (damping/current limiting)
- **Lz:** Source inductance (parasitic or intentional)

### Input Filtering
- **Lf_inpflt (100 nH, 20 mΩ ESR):** Input filter inductor
  - Filters high-frequency switching noise from input
  - Prevents noise from propagating back to source
- **Rd_inpflt (220 mΩ, 100 mW):** Damping resistor
  - Prevents LC filter resonance and oscillations
  - Improves stability
- **Cf_inpflt (4.7 µF, 3 mΩ ESR):** Input filter capacitor
  - Works with Lf_inpflt for LC filtering
  - Suppresses high-frequency noise
- **Cb_inpflt (2× 10 µF, 1 mΩ ESR):** Bulk input capacitors
  - Provide stable voltage source
  - Absorb input current ripple
  - Low ESR for high-frequency response
- **Cin (4.7 µF, 3 mΩ ESR):** Input decoupling capacitor
  - Placed close to VIN pin
  - Provides low-impedance path for switching currents
    Vin → Rz → Lz → Lf_inpflt → Rd_inpflt → Cf_inpflt → Cb_inpflt → Cin → LMQ66430RXB
    LMQ66430RXB → L1 → Cout → Iout (load)
      Cout becomes the "Cin" (input decoupling capacitor) for the next circuits in your ESC board

## Converter IC (LMQ66430RXB)

### IC Pins and Functions
- **VIN:** Input voltage pin
- **VCC:** Internal low-voltage supply for control logic
- **EN:** Enable pin (connected to VIN = always enabled)
- **RT:** Timing resistor pin (sets switching frequency)
- **NC:** No Connect pins
- **VOUT_FB:** Output voltage feedback pin
- **BOOT:** Bootstrap capacitor connection for high-side gate driver
- **SW:** Switch node (output of internal switching FETs)
- **PG:** Power Good output (not connected)
- **GND_DAP/PGND:** Ground connections (thermal pad + power ground)

### Control Components
- **Cvcc (1 µF, 1 mΩ ESR):** VCC decoupling capacitor
  - Provides stable supply for internal control circuitry
- **Rt (7.15 kΩ, 63 mW):** Timing resistor
  - Sets the switching frequency of the buck converter
  - Higher resistance = lower frequency

## Output Section (Right Side)

### Power Conversion
- **L1 (1 µH, 11 mΩ ESR):** Output inductor
  - Stores and releases energy to smooth pulsed voltage
  - Converts switching voltage to DC current
  - Critical for buck converter operation

### Feedback Network
- **Rfbt (23.2 kΩ, 63 mW):** Top feedback resistor
- **Rfbb (10 kΩ, 63 mW):** Bottom feedback resistor
  - Together form voltage divider for output regulation
  - Scales output voltage for VOUT_FB pin
  - Sets output voltage: Vout = Vref × (Rfbt + Rfbb) / Rfbb

### Output Filtering
- **Cout (3× 10 µF, 3 mΩ ESR):** Output filter capacitors
  - Smooth output voltage and reduce ripple
  - Provide transient current to load
  - Multiple capacitors for lower ESR and better filtering

### Load
- **Iout (Current source):** Represents the load connected to converter output

## Key Design Features

**Input Filtering:** Comprehensive LC filtering to prevent switching noise from affecting input source
**Feedback Control:** Precise voltage regulation through resistor divider
**Output Filtering:** Multiple capacitors for low ripple and good transient response
**Frequency Control:** Adjustable switching frequency via timing resistor

This is a well-designed buck converter with proper input/output filtering for clean power conversion!


# GND layer acts as Capacitor
GND layer acts as Capacitor because it stores part of energy flowing from Loads backwards to system via the Negative wire: it also returns part of enrgy to Loads

GND layer stores energy flowing backward from loads and returns it when needed - acting as a distributed energy buffer for the entire ESC board


Physical Structure Creates Capacitor:
Two conductive plates:
  Power plane (3.3V) = One plate
  GND plane = Other plate
  Dielectric material (FR4) = Insulator between plates
  This is exactly a parallel-plate capacitor

C = ε × A / d
  ε = Permittivity of dielectric (FR4)
    Permittivity (ε) is a fundamental electrical property that describes how well a material can store electrical energy in an electric field
    Permittivity is a material constant: FR4 will always have εᵣ = 4.2-4.5
  A = Area of overlapping planes
  d = Distance between planes (PCB thickness)


# 2. ESC AX58100 subcircuit
**Functions:**
- EtherCAT protocol processing and network communication
- Real-time data exchange with master controller
- Network topology management and daisy-chain support
- 2kHz cycle time compliance for real-time control
- 3.3V differential signaling (no amplification needed)

**Components:**
- **U1**: AX58100 EtherCAT ESC Controller (LQFP-144, 20mm × 20mm)
- **U2**: 24LC64-I/SN EEPROM (SOIC-8, I2C, 64Kbit) - EtherCAT configuration storage
- **Y1**: 25MHz Crystal (HC-49S package, 18pF load, ±50ppm) with load capacitors C11, C12
- **J4 Pins 1-6**: EtherCAT differential pairs (TX+/TX-, RX+/RX-) and GND
- **J4 Pins 7-10**: SPI interface (CLK, MOSI, MISO, CS) for high-speed data acquisition
- **J4 Pins 11-12**: 3.3V Out and GND for external devices
- **J8 Pins 1-2**: Configurable digital I/O (DIO_1, DIO_2) for Step/Direction, PWM, UART, I2C, Encoder
- **J8 Pins 3-4**: 3.3V Out and GND for external devices
- **D1**: TVS Diode (SMAJ28CA, 28V, 400W) for EtherCAT signal overvoltage protection
- **D2**: Schottky Diode (B340A-13-F, 40V, 3A) for reverse polarity protection
- **D8-D11**: ESD Protection diodes (PESD3V3S1UL, 3.3V, SOD-323) on all I/O lines

*Ethernet magnetics are located in the joint cap (in RJ45 connectors), not on the ESC board*
  Board connectors use direct 3.3V differential signaling without magnetics for board-to-board connections.




## 3. MCU STM32H743 subcircuit

Functions:
- **EtherCAT Communication**: SPI Master to AX58100
- **Configuration Management**: EEPROM programming via debugger interface
- **Motor Control**: Real-time control algorithms
- **System Management**: Boot sequence and error handling



#### **1. Primary Controller:**
- **U4**: STM32H743VIT6 (LQFP-100, 14mm × 14mm)
  - **Function**: Main processing unit for EtherCAT communication and motor control
  - **Features**: 2MB Flash, 1MB RAM, 480MHz ARM Cortex-M7

*STM32H743 has all of its memory built-in*

#### **2. Clock System:**
- **Y2**: 25MHz Crystal (HC-49S package, 18pF load, ±50ppm)
- **C21, C22**: 18pF Load Capacitors (for crystal)
- **R21, R22**: 10kΩ Pull-up Resistors (for crystal)

*pull-up resistors (R24-R35) form basic filters for communication traces by ensuring proper signal integrity* 
*capacitors are primarily for power management and clock generation*

#### **3. Power Management:**
- **C23**: 100nF Decoupling Capacitor (VDD)
- **C24**: 100nF Decoupling Capacitor (VDD)
- **C25**: 100nF Decoupling Capacitor (VDD)
- **C26**: 100nF Decoupling Capacitor (VDD)
- **C27**: 10µF Bulk Capacitor (VDD)
- **C28**: 100nF Decoupling Capacitor (VDDA)
- **C29**: 10µF Bulk Capacitor (VDDA)

VDD is the power supply line
"Decoupling" refers to the process of isolating or separating electrical circuits to prevent unwanted interaction
  Decoupling capacitors (C23-C26) "decouple" or isolate the STM32H743 from power supply noise, ensuring clean, stable power for reliable operation

#### **4. Reset Circuit:**
- **R23**: 10kΩ Pull-up Resistor (NRST)
- **C30**: 100nF Capacitor (NRST)

Switching the power supply on/off can provide the same reset functionality as a reset button
  ulike designs with special reset button: it will reset all memory to



#### **5. Programming Interface:**
- **J9**: SWD/JTAG Programming Header (10-pin, 2.54mm pitch)
  - **Pins**: VCC, SWDIO, GND, SWCLK, GND, SWO, GND, NRST, GND, GND
  - **Connection**: Via cable from Joint Cap debugger connector

*SWD/JTAG Programming Header is the debugger port for the STM32H743*
*Configuration and flashing performed via ST-Link connected to debugger port*

#### **6. Communication Interfaces:**
- **R24-R27**: 10kΩ Pull-up Resistors (I2C lines)
- **R28-R31**: 10kΩ Pull-up Resistors (SPI lines)
- **R32-R35**: 10kΩ Pull-up Resistors (GPIO lines)




## 4. Communication Connectors subcircuit
**Functions:**
- High-speed SPI interface for encoder and sensor data
- Up to 25MHz communication with external devices
- Master-slave SPI protocol implementation
- Data acquisition and sensor interfacing

**Components:**
- **J4 Pins 7-10**: SPI interface (CLK, MOSI, MISO, CS)
- **J4 Pins 11-12**: 3.3V Out and GND for external devices
- **D8-D11**: ESD Protection diodes (PESD3V3S1UL, 3.3V, SOD-323)

*signal voltage in cables is either 0 or 3.3 depending on action (low/high) of transceiving one of 2 ICs doing communication*
  Connectors are passive components - they don't have any power supply themselves


*RJ45 with magnetics will be in cap of the Joint: connectors at the board dont need to have them*



# Components Connections

## STM32H7 - AX58100
Total: 8 connections
4 SPI data lines (SCK, MISO, MOSI, NSS)
2 control lines (INT, RST)
2 power lines (3.3V, GND)

SPI Interface (Process Data Interface - PDI):
STM32H7 PA5 (SPI1_SCK) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 43 (MSCLK) - SPI Clock (10 MHz)
STM32H7 PA6 (SPI1_MISO) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 6 (SPI_MISO) - Master In, Slave Out
STM32H7 PA7 (SPI1_MOSI) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 47 (MMOSI) - Master Out, Slave In
STM32H7 PA4 (SPI1_NSS) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 64 (NSS/CS) - Chip Select

Control Signals:
STM32H7 PA3 (GPIO) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 51 (MINT) - Interrupt signal (Data ready)
STM32H7 PA2 (GPIO) ←→ Ferrite Bead (100Ω @ 100MHz) ←→ AX58100 Pin 57 (RSTN) - Reset control (Optional)

Power Connections:
Power Supply → LC Filter (1μH + 10μF) → 3.3V Trace → STM32H7 VDD + Decoupling (100nF + 10μF)
Power Supply → LC Filter (1μH + 10μF) → 3.3V Trace → AX58100 VCC + Decoupling (100nF + 10μF)
STM32H7 GND ←→ AX58100 GND pins - Ground reference (Continuous ground plane with vias)
  *Power Supply is needed because we need common voltage in these ICs and it is not exactly 3.3V*
  *Filtering is required to reduce switching noise, improve signal integrity, and ensure reliable EtherCAT communication*

### Filters

##### Ferrite Bead (100Ω @ 100MHz): Murata BLM18PG100SN1D
low-pass filters with a specific frequency response
  DC (0 Hz): 0.1Ω (very low impedance - passes)
  10 MHz: 10Ω (low impedance - passes)
  100 MHz: 100Ω (high impedance - blocks)
  1 GHz: 1000Ω (very high impedance - blocks)

Filters work in frequency-domain: that is why it only possible to visualize them in post-transform graph  


##### LC Filter
*LC Filter acts as a voltage stabilizer that resists changes and pushes the voltage toward a stable middle level*

Power Supply → 1μH Inductor → 10μF Capacitor → 3.3V Output → junction:
  → Filtered 3.3V → STM32H7 VDD (from the junction)
  → Filtered 3.3V → AX58100 VCC (from the junction)


# STM32H7 IC
*Pins are our abstraction level of what happens inside Microchips*

## Power Management Pins (start with V)
### VDD (Digital Power Supply)
Purpose: Main digital power supply for the microcontroller core, I/O ports, and digital peripherals
Voltage: Typically 3.3V (as seen in your ESC board design)
Function: Powers all digital logic, CPU core, memory, and digital I/O circuits
Current: Higher current consumption due to digital switching activity
  VCC is a general term for supply voltage in electronics, but STM32H7 specifically uses VDD for the main digital supply. In your EtherCAT design, you're correctly using VDD terminology.

### VSS (Digital Ground)
Purpose: Ground reference for all digital circuitry
Function: Return path for digital currents
Connection: Connected to system ground plane

### VDDA (Analog Power Supply)
Purpose: Dedicated analog power supply for analog components
Voltage: Usually same as VDD (3.3V) but with additional filtering
Function: Powers ADC, DAC, analog comparators, and other analog peripherals
Critical: Must be clean and stable to avoid noise in analog measurements

### VSSA (Analog Ground)
Purpose: Ground reference specifically for analog circuitry
Function: Return path for analog currents
Isolation: Should be kept separate from digital ground to prevent noise coupling

### VREF (Voltage Reference)
Purpose: Provides stable reference voltage for ADC and DAC operations
Voltage: Typically 3.3V (same as VDDA) or external precision reference
Function: Ensures accurate analog-to-digital conversions
Design Requirements:
Connect to VDDA if using internal reference
Add 100nF decoupling capacitor close to pin
Keep traces short and away from digital noise sources
In Your ESC Board: Critical for sensor readings and motor control precision

### VCAP (Internal Voltage Regulator Capacitor)
Purpose: Stabilizes the internal LDO regulator for core voltage (VCORE)
Voltage: ~1.2V (internal core voltage)
Function: Powers the CPU core and internal logic
Design Requirements:
2.2µF low-ESR ceramic capacitor on each VCAP pin
Place capacitors as close as possible to VCAP pins
Use multiple VCAP pins in parallel for high-performance parts
Critical: Without proper VCAP, the STM32H7 will not function correctly

### VBAT (Battery Backup)
Purpose: Powers RTC and backup registers during main power loss
Function: Maintains real-time clock and critical data during power-off
Design Requirements:
Connect to battery (3V lithium) or supercapacitor
If no battery needed: connect directly to VDD
Add 100nF decoupling capacitor
In Your ESC Board: Likely connected to VDD since EtherCAT slaves typically don't need battery backup


## Ports (start with P)
*A-E are used as Base16 numbers just for Pins number not to be larger than 15*

Port A: PA0, PA1, PA2, PA3, PA4, PA5, PA6, PA7, PA8, PA9, PAA, PAB, PAC, PAD, PAE, PAF
Port B: PB0, PB1, PB2, PB3, PB4, PB5, PB6, PB7, PB8, PB9, PBA, PBB, PBC, PBD, PBE, PBF
Port C: PC0, PC1, PC2, PC3, PC4, PC5, PC6, PC7, PC8, PC9, PCA, PCB, PCC, PCD, PCE, PCF
Port D: PD0, PD1, PD2, PD3, PD4, PD5, PD6, PD7, PD8, PD9, PDA, PDB, PDC, PDD, PDE, PDF

### PC2_C, PC3_C
PC2_C and PC3_C are special GPIO pins in the STM32H7 microcontroller series that have unique characteristics compared to regular GPIO pins.

Analog Switch Connection: These pins are connected internally to their counterparts (PC2 and PC3) through analog switches. The configuration of these switches is controlled via the SYSCFG_PMCR register.

##### Analog switches
Analog switches are electronic components that act as electronically controlled gates for analog signals. Think of them as digital-controlled "traffic directors" for electrical signals.


### PH0 and PH1: Crystal Oscillator Pins
PH0: RCC_OSC_IN (Crystal Oscillator Input)
PH1: RCC_OSC_OUT (Crystal Oscillator Output)



## Boot-up/Reset

### BOOTD (Boot Mode Selection)
Purpose: Determines microcontroller boot source
Boot Modes:
BOOTD = 0: Boot from user Flash memory (normal operation)
BOOTD = 1: Boot from system memory (for programming)
Design Requirements:
Pull-down resistor (10kΩ) to GND for normal operation
Optional jumper for development/programming mode
In Your ESC Board: Set to 0 for normal EtherCAT operation

### NRST (Reset)
Purpose: External reset control for the microcontroller
Function: Resets all registers and restarts the system
Design Requirements:
10kΩ pull-up resistor to VDD (as seen in your design: R23)
100nF capacitor to GND for noise filtering (C30 in your design)
Optional reset button for manual reset
From Your ESC Board:
  Reset Circuit:
  - R23: 10kΩ Pull-up Resistor (NRST)
  - C30: 100nF Capacitor (NRST)


# AX58100 IC

## Reconfiguration of AX58100 pins methods
1. EEPROM Configuration (Primary Method)
2. Hardware Mode Selection: External resistors and jumpers set operating modes
3. Register Configuration: Some functions can be changed via SPI commands from STM32H7

### What CAN Be Reconfigured:
GPIO Functions:
Input/Output: Can change GPIO direction
Pull-up/Pull-down: Can enable/disable pull resistors
Interrupt: Can enable/disable interrupt generation
PWM: Can change PWM frequency and duty cycle
Communication Parameters:
SPI Speed: Can adjust SPI clock frequency
I2C Address: Can change I2C slave address
UART Baud: Can change UART baud rate
EtherCAT Timing: Can adjust cycle times
Process Data Objects:
PDO Mapping: Can change what data is exchanged
Data Types: Can change data formats
Update Rates: Can change data update frequencies

### What CANNOT Be Reconfigured:
Critical Functions:
EtherCAT Ports: P0/P1 differential pairs are fixed
Power Pins: VCCK, 3V3, GND pins are fixed
Clock Pins: XSCI/XSCO are fixed
Reset Pins: RSTn/RSTO are fixed
Hardware-Defined Functions:
PHY Interface: Ethernet PHY connections are fixed
PLL Configuration: Clock generation is fixed
Core Functions: EtherCAT protocol engine is fixed



## Power Management Pins



## Ports

### GPIO (IO)
You can configure specific pins on the AX58100 for SPI communication with the STM32H7

### SPI Pin Configuration:
AX58100 SPI Pins (Slave Mode):
  GPIO00 (Pin 42): MSCLK - Master Serial Clock (from STM32H7)
  GPIO01 (Pin 46): MMOSI - Master Master Out, Slave In (data from STM32H7)
  GPIO02 (Pin 4): MMISO - Master Master In, Slave Out (data to STM32H7)
  GPIO03 (Pin 50): MINT - Master Interrupt (data ready signal)

STM32H7 SPI Pins (Master Mode):
  PA5: SPI1_SCK - SPI Clock (to AX58100)
  PA6: SPI1_MISO - Master In, Slave Out (from AX58100)
  PA7: SPI1_MOSI - Master Out, Slave In (to AX58100)
  PA4: SPI1_NSS - Chip Select (to AX58100)

