# ESC Board (ESCb) Sequence Diagram
## Sub-Circuit Interconnection and Layering

This diagram shows the ESC board sub-circuits in order, their interconnections, and respective layering for understanding the complete system architecture.

```mermaid
sequenceDiagram
    participant External as External Systems
    participant J3 as J3: Power Input<br/>(JST XH-2)
    participant F1 as F1: Resettable Fuse<br/>(1812L075/24DR)
    participant D1 as D1: TVS Diode<br/>(SMAJ28CA)
    participant D2 as D2: Schottky Diode<br/>(B340A-13-F)
    participant U3 as U3: Power Regulator<br/>(TPS54331DDA)
    participant L1 as L1: Power Inductor<br/>(22μH)
    participant C1 as C1/C2: Tantalum Caps<br/>(220μF)
    participant U1 as U1: AX58100<br/>(EtherCAT ESC)
    participant Y1 as Y1: Crystal<br/>(25MHz)
    participant U2 as U2: EEPROM<br/>(24LC64-I/SN)
    participant SW1 as SW1: DIP Switch<br/>(Node Address)
    participant J4 as J4: Communication<br/>(JST XH-10)
    participant J7 as J7: Power Output<br/>(JST XH-4)
    participant J8 as J8: Digital I/O<br/>(JST XH-4)
    participant J5 as J5: SWD/JTAG<br/>(Tag-Connect)
    participant J6 as J6: EEPROM Prog<br/>(8-pin I2C)
    participant LEDs as Status LEDs<br/>(5x LEDs)
    participant ESD as ESD Protection<br/>(D8-D11)

    Note over External, ESD: ESC Board Power-Up and Signal Flow Sequence

    %% Layer 1: Power Input and Protection
    External->>J3: +24V DC Input
    J3->>F1: 24V through fuse protection
    F1->>D1: Protected 24V to TVS diode
    F1->>D2: 24V to reverse polarity protection
    D1->>External: Overvoltage protection to GND
    D2->>External: Reverse polarity protection to GND

    %% Layer 2: Power Conversion
    F1->>U3: Protected 24V to regulator VIN
    U3->>L1: Switching output to inductor
    L1->>C1: 3.3V output to filtering caps
    L1->>C2: 3.3V output to filtering caps
    C1->>External: Filtered 3.3V to GND
    C2->>External: Filtered 3.3V to GND

    %% Layer 3: Power Distribution
    L1->>U1: 3.3V to EtherCAT controller
    L1->>U2: 3.3V to EEPROM
    L1->>Y1: 3.3V to crystal oscillator
    L1->>J4: 3.3V to communication interface
    L1->>J7: 3.3V to power output connector
    L1->>J8: 3.3V to digital I/O connector
    L1->>J5: 3.3V to programming interface
    L1->>J6: 3.3V to EEPROM programming
    L1->>LEDs: 3.3V to status LEDs

    %% Layer 4: Clock System
    Y1->>U1: 25MHz clock signal
    Note over Y1, U1: Crystal provides system clock for EtherCAT timing

    %% Layer 5: EtherCAT Communication
    External->>J4: EtherCAT differential pairs (TX+/TX-, RX+/RX-)
    J4->>U1: EtherCAT signals to controller
    U1->>J4: Processed EtherCAT data
    J4->>External: EtherCAT network communication

    %% Layer 6: SPI Communication
    U1->>J4: SPI signals (CLK, MOSI, MISO, CS)
    J4->>ESD: SPI signals through ESD protection
    ESD->>External: Protected SPI to external devices

    %% Layer 7: Digital I/O
    U1->>J8: Digital I/O signals (DIO_1, DIO_2)
    J8->>ESD: Digital I/O through ESD protection
    ESD->>External: Protected digital I/O to external devices

    %% Layer 8: Configuration and Memory
    SW1->>U1: Node address configuration
    U1->>U2: I2C communication to EEPROM
    U2->>U1: Configuration data storage/retrieval
    J5->>U1: SWD/JTAG programming interface
    J6->>U2: Direct EEPROM programming

    %% Layer 9: Status and Monitoring
    U1->>LEDs: EtherCAT state machine status
    LEDs->>External: Visual status indication
    Note over LEDs: INIT, PREOP, SAFEOP, OP, Power LEDs

    %% Layer 10: Power Output Distribution
    F1->>J7: 24V pass-through to power output
    L1->>J7: 3.3V to power output connector
    J7->>External: Power distribution to external systems

    Note over External, ESD: Complete ESC Board System Ready for Operation
```

## Sub-Circuit Layering and Interconnection Summary

### Layer 1: Power Input and Protection (Physical Layer)
- **J3**: Power input connector (24V DC)
- **F1**: Resettable fuse protection (0.75A hold, 1.5A trip)
- **D1**: TVS diode overvoltage protection (28V, 400W)
- **D2**: Schottky diode reverse polarity protection (40V, 3A)

### Layer 2: Power Conversion (Power Management Layer)
- **U3**: TPS54331DDA buck converter (24V → 3.3V, 3A)
- **L1**: 22μH power inductor (switching node)
- **C1/C2**: 220μF tantalum filtering capacitors

### Layer 3: Power Distribution (Power Plane Layer)
- **3.3V Power Plane**: Distributed to all digital components
- **24V Power Routing**: Pass-through for external systems
- **Ground Planes**: Layers 2 and 6 with via stitching

### Layer 4: Clock System (Timing Layer)
- **Y1**: 25MHz crystal oscillator with load capacitors
- **Clock Distribution**: System timing for EtherCAT protocol

### Layer 5: EtherCAT Communication (Network Layer)
- **U1**: AX58100 EtherCAT ESC controller
- **J4**: EtherCAT differential pairs (TX+/TX-, RX+/RX-)
- **Network Termination**: 100Ω differential impedance

### Layer 6: SPI Communication (Data Acquisition Layer)
- **SPI Interface**: Up to 25MHz for encoder/sensor data
- **J4**: SPI signals (CLK, MOSI, MISO, CS)
- **ESD Protection**: PESD3V3S1UL diodes on all SPI lines

### Layer 7: Digital I/O (Control Interface Layer)
- **J8**: Configurable digital I/O (Step/Direction, PWM, UART, I2C)
- **DIO_1/DIO_2**: Configurable for various protocols
- **ESD Protection**: Signal conditioning and protection

### Layer 8: Configuration and Memory (System Management Layer)
- **U2**: 24LC64-I/SN EEPROM (64Kbit, I2C)
- **SW1**: DIP switch for node address configuration
- **J5**: SWD/JTAG programming interface
- **J6**: Direct EEPROM programming header

### Layer 9: Status and Monitoring (Diagnostic Layer)
- **LED Array**: 5x status LEDs (INIT, PREOP, SAFEOP, OP, Power)
- **Test Points**: Critical signals for manufacturing test
- **State Machine**: EtherCAT protocol state visualization

### Layer 10: Power Output Distribution (External Interface Layer)
- **J7**: Power output connector (24V and 3.3V)
- **Power Distribution**: For external systems and modules
- **Current Limiting**: Protection for downstream systems

## Signal Flow and Interconnection Matrix

### Power Flow
```
24V Input → Fuse → TVS/Reverse Protection → Regulator → Inductor → Filtering → Distribution
```

### Communication Flow
```
EtherCAT Network → Termination → AX58100 → Processing → SPI/I2C/DIO → External Devices
```

### Configuration Flow
```
DIP Switch → AX58100 → I2C → EEPROM → Non-volatile Storage
```

### Status Flow
```
AX58100 State Machine → LED Drivers → Visual Status → User Interface
```

## PCB Layer Stack (6-Layer Design)
- **Layer 1**: High-speed signals (Ethernet differential pairs, SPI, clocks)
- **Layer 2**: Ground plane (continuous)
- **Layer 3**: General signal routing (I2C, UART, digital I/O)
- **Layer 4**: General signal routing (configuration, status signals)
- **Layer 5**: 3.3V power plane (dedicated)
- **Layer 6**: Ground plane + 24V power routing

This sequence diagram provides a complete understanding of how each sub-circuit interconnects and the order of operations during system initialization and operation.
