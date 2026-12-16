from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
with TemporaryDirectory() as temp:
    root = Path(temp)
    exe = root / 'check'
    run(['c++', '-std=c++11', '-Wall', '-Wextra', '-Werror', str(here / 'test.cpp'), '-o', str(exe)], check=True)
    battery, thermal = root / 'power', root / 'thermal'
    def node(at, **fields):
        at.mkdir(parents=True, exist_ok=True)
        for key, val in fields.items():
            (at / key).write_text(f'{val}\n')
    def expect(cap, temp):
        out = check_output([exe, battery, thermal], text=True).splitlines()
        assert out == [cap, temp], out
    expect('--%', '--')
    node(battery / 'usb', type='USB', capacity=100, status='Charging')
    node(thermal / 'thermal_zone0', type='gpu_thermal_zone', temp=89000)
    expect('--%', '--')
    node(battery / 'axp2202', type='Battery', capacity=47, status='Charging')
    node(thermal / 'thermal_zone2', type='cpu_thermal_zone', temp=42500)
    expect('47%+', '42')
    node(battery / 'axp2202', capacity=100, status='Full')
    expect('100%', '42')
    node(battery / 'backup', type='Battery', capacity=1)
    node(thermal / 'thermal_zone5', type='cpu_thermal_zone', temp=49300)
    expect('--%', '--')
    node(battery / 'backup', capacity='65garbage')
    node(thermal / 'thermal_zone5', temp=420000)
    expect('100%', '42')
    node(battery / 'axp2202', capacity=-1)
    node(thermal / 'thermal_zone2', temp=-5000)
    expect('--%', '-5')
print('7 telemetry fixture cases passed')
