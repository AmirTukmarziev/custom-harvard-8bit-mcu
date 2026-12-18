# Custom 8-Bit Harvard Microcontroller

A custom-designed 8-bit Harvard-architecture microcontroller prototyped in **Digital**, complete with a custom **Python Assembler** and example programs.

## Design Motivation & Choices

* **Why 8-bit & Harvard Architecture:** Inspired by classic 8-bit systems like the NES, this architecture keeps the data path straightforward and approachable for learning low-level hardware design from scratch. Separating program and data memory (Harvard) simplifies instruction fetching and control logic.
* **Why Python for the Assembler:** Writing the assembler in Python allowed for rapid iteration and clean text-to-binary translation without getting bogged down in low-level parsing overhead.

---

## Key Specifications

* **Architecture:** 8-bit Harvard (separate instruction and data memories)
* **Memory:** 256 bytes ROM + 256 bytes RAM
* **Registers:** 4 general-purpose 8-bit registers
* **Instruction Set (ISA):** 16 core instructions (2-byte fixed width)
* **ALU Operations:** Addition, subtraction, bitwise logic, increment/decrement, and status flags

---

## Repository Structure

```text
├── MK/                  # Digital simulator schematics (.dig) and hardware notes
│   ├── MkDigital.dig    # Top-level microcontroller schematic
│   ├── AU.dig           # Arithmetic Unit
│   └── RegisterFile.dig # 4-register file module
├── assembler/           # Custom Python script (assembler.py) and sample output
├── programs/            # Assembly test programs (fibonacci.txt)
├── LICENSE              # MIT License
└── README.md
```

---

## Getting Started

1. **Assemble a program:** Run `assembler/assembler.py` to translate assembly instructions into machine code (`program.bin`).
2. **Simulate:** Open `MK/MkDigital.dig` in **Digital**, load the compiled binary into ROM, and run the clock simulation.

---

## Hardware Compatibility

| Target Board / Platform | FPGA Chip | Status | Notes |
| :--- | :--- | :--- | :--- |
| **Sipeed Tang Nano 9K** | Gowin GW1NR-9 | Unknown / Untested | Planned target for the upcoming SystemVerilog port |

---

## Roadmap

- [x] Gate-level prototype in Digital (`v1.0.0`)
- [x] Custom Python assembler & Fibonacci test
- [ ] Full port to SystemVerilog HDL
- [ ] Synthesis and hardware testing on Sipeed Tang Nano 9K
