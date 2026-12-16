#!/usr/bin/env python3
"""Apply board-specific status readers to the Ceres TWRP 12.1 build only."""
import shutil
import sys
from pathlib import Path

base = Path(sys.argv[1])
here = Path(__file__).resolve().parent

def one(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"Ceres telemetry: unexpected upstream source at {old[:80]!r}")
    return text.replace(old, new, 1)

twrp = base / 'twrp.cpp'
data = base / 'data.cpp'
main = twrp.read_text()
vals = data.read_text()
include = '#include "data.hpp"'
main = one(main, include, include + '\n#include "ceres_telemetry.hpp"')
vals = one(vals, include, include + '\n#include "ceres_telemetry.hpp"')
start = '\tstd::string value;\n\tstatic char charging'
end = '\n\t// Create a thread for battery monitoring'
if main.count(start) != 1 or main.count(end) != 1:
    raise SystemExit("Ceres telemetry: unexpected battery loop")
a, b = main.index(start), main.index(end)
if a >= b:
    raise SystemExit("Ceres telemetry: invalid battery loop boundaries")
main = main[:a] + '''\t// Ceres has a sysfs fuel gauge. Do not show Android health's synthetic 100%.
\tauto monitorBatteryInBackground = []() {
\t\twhile (true) {
\t\t\tDataManager::SetValue("tw_battery", ceres_telemetry::battery());
\t\t\tstd::this_thread::sleep_for(std::chrono::seconds(1));
\t\t}
\t};
''' + main[b:]

a0 = '\tstring cpu_temp_file;\n#ifdef TW_CUSTOM_CPU_TEMP_PATH'
b0 = '\n#endif\n#ifdef TW_CUSTOM_POWER_BUTTON'
if vals.count(a0) != 1 or vals.count(b0) != 1:
    raise SystemExit("Ceres telemetry: unexpected CPU status visibility block")
a, b = vals.index(a0), vals.index(b0)
if a >= b:
    raise SystemExit("Ceres telemetry: invalid visibility block boundaries")
vals = vals[:a] + '''\t// Probe the named zone at runtime; its index is not guaranteed.
\tmConst.SetValue("tw_no_cpu_temp", "0");''' + vals[b:]

a0 = '\t\tstring cpu_temp_file;\n\t\tstatic unsigned long convert_temp'
b0 = '\n\t\treturn 0;\n\t}\n\treturn -1;\n}\n\nvoid DataManager::Output_Version'
if vals.count(a0) != 1 or vals.count(b0) != 1:
    raise SystemExit("Ceres telemetry: unexpected CPU temperature reader")
a, b = vals.index(a0), vals.index(b0)
if a >= b:
    raise SystemExit("Ceres telemetry: invalid temperature block boundaries")
vals = vals[:a] + '''\t\tstatic std::string temperature = "--";
\t\tstatic time_t next_poll = 0;
\t\tconst time_t now = time(nullptr);
\t\tif (now >= next_poll || now < next_poll - 5) {
\t\t\ttemperature = ceres_telemetry::cpu();
\t\t\tnext_poll = now + 5;
\t\t}
\t\tvalue = temperature;''' + vals[b:]

# All source anchors must match before writing anything.
header = base / 'ceres_telemetry.hpp'
if header.exists():
    raise SystemExit("Ceres telemetry: refusing to overwrite an existing header")
shutil.copyfile(here / header.name, header)
twrp.write_text(main)
data.write_text(vals)
