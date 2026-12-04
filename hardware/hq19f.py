"""Pinout measured on the M3 replacement relay and its 5 V driver."""
from pathlib import Path
import re

PINS = {1: "A4", 4: "A3", 6: "A2", 8: "A1",
        9: "B1", 11: "B2", 13: "B3", 16: "B4"}
MOSFET = "Transistor_FET:2N7000"
MOSFET_FP = "Package_TO_SOT_THT:TO-92_Inline"


def symbol(design):
    """Reuse the standard DPDT drawing with the measured terminal names."""
    lib_id = "M3_Relay:HQ19F"
    library = design.lib
    original = library.get("Relay:G5V-2").raw
    raw = original.replace("Relay:G5V-2", "HQ19F").replace("G5V-2", "HQ19F")
    raw = re.sub(r'(\(number\s+")(\d+)(")', lambda m: m[1] + PINS[int(m[2])] + m[3], raw)
    raw = re.sub(r'(\(property "Footprint" )"[^"]*"', r'\1""', raw)
    root = Path(design.project_dir)
    path = root / "libraries" / "M3_Relay.kicad_sym"
    path.parent.mkdir(exist_ok=True)
    path.write_text(f"(kicad_symbol_lib (version 20231120) (generator kicad_symbol_editor)\n{raw}\n)\n")
    table = root / "sym-lib-table"
    entry = '  (lib (name "M3_Relay")(type "KiCad")(uri "${KIPRJMOD}/libraries/M3_Relay.kicad_sym")(options "")(descr "HQ19F medido"))\n'
    content = table.read_text() if table.exists() else "(sym_lib_table\n  (version 7)\n)\n"
    if '(name "M3_Relay")' not in content:
        table.write_text(content.rstrip()[:-1] + entry + ")\n")
    library.add("M3_Relay", str(path))
    return lib_id
