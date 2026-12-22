"""Check that the definitions and target text match the vendored upstream file."""
from pathlib import Path
import re
root = Path(__file__).resolve().parent
s = (root/'99.lean.txt').read_text(encoding='utf8')
t = (root/'Erdos99.lean').read_text(encoding='utf-8-sig')
defs = s[s.index('namespace Erdos99'):s.index('/-- For sufficiently')]
goal = s.split('theorem erdos_99 :')[1].split(' := by')[0]
assert defs + 'def Statement : Prop :=' + goal + '\n' in t
assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b', t)
print('Definitions and target match upstream text. No forbidden placeholders.')
for name in ('Motion.lean', 'Bridge.lean', 'Threshold.lean', 'Capacity99.lean'):
    source = (root/name).read_text(encoding='utf-8-sig')
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b', source)
    print(name, 'passed placeholder scan')
