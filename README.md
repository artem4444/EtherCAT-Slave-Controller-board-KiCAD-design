# SPICE Simulation in KiCad - Windows Setup

## Quick Setup

### 1. Install NgSpice
- **Option A:** Download from [ngspice.sourceforge.net](http://ngspice.sourceforge.net/download.html)
- **Option B:** Usually included with KiCad installation
- Verify: Open Command Prompt → type `ngspice` → should show version

### 2. Prepare Schematic
- Add net labels: `VIN`, `VOUT`, `GND`
- Connect all components (no NC nodes)

### 3. Add SPICE Directives
- Press `Ctrl+Shift+D` (Place → Spice Directive)
- Add voltage source:
  ```
  V1 VIN 0 DC 24
  ```
- Add simulation command:
  ```
  .tran 1u 1m
  ```

### 4. Run Simulation
- Press `F8` OR
- Tools → Simulator → Run/Stop Simulation
- Results open in simulator window

## Common Commands

**Transient Analysis:**
```
.tran 1u 1m
```

**AC Analysis:**
```
.ac dec 10 1 1MEG
```

**DC Sweep:**
```
.dc V1 0 24 0.1
```

## Troubleshooting

- **"NgSpice not found"** → Install NgSpice separately
- **"Node not found"** → Check net label names match
- **"No DC path"** → Add GND connection
