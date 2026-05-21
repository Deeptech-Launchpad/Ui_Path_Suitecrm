import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    lines = f.readlines()

total_changed = 0

# ─────────────────────────────────────────────────────────────────────────────
# OPTIMIZATION 1: ActivateBefore="True" → "False"
# Only for sequential activities within the SAME window that don't need re-focus
# ─────────────────────────────────────────────────────────────────────────────
activate_targets = {
    'NTypeInto_4':  'PO Number          — sequential after Quote Name (same window)',
    'NTypeInto_11': 'Delivery Date      — sequential in main window',
    'NClick_6':     'Search (Accounts)  — sequential after TypeInto Name in popup',
    'NClick_7':     'WHITE & CO         — sequential after Search in popup',
    'NTypeInto_10': 'Group Name         — sequential after Add Group (same window)',
    'NClick_18':    'Add Product Line   — in loop, same main window',
    'NClick_20':    'Search (Products)  — sequential after TypeInto Material Desc',
    'NTypeInto_16': 'Ordered Width      — sequential in main window',
    'NTypeInto_17': 'Ordered Length     — sequential in main window',
}

print("=" * 65)
print("OPTIMIZATION 1: ActivateBefore True → False")
print("=" * 65)

for i, line in enumerate(lines):
    for idref, reason in activate_targets.items():
        if f'WorkflowViewState.IdRef="{idref}"' in line and 'ActivateBefore="True"' in line:
            lines[i] = line.replace('ActivateBefore="True"', 'ActivateBefore="False"', 1)
            print(f"  ✓ {idref:<18}  {reason}")
            total_changed += 1
            break

# ─────────────────────────────────────────────────────────────────────────────
# OPTIMIZATION 2: NClick_21 fallback timeout 8s → 3s
# This fires only when product lookup fails — 8s per item = up to 32s wasted for 4 items
# ─────────────────────────────────────────────────────────────────────────────
print()
print("=" * 65)
print("OPTIMIZATION 2: NClick_21 Fallback Timeout 8s → 3s")
print("=" * 65)

for i, line in enumerate(lines):
    if 'WorkflowViewState.IdRef="NClick_21"' in line and 'Timeout="8"' in line:
        lines[i] = line.replace('Timeout="8"', 'Timeout="3"', 1)
        print("  ✓ NClick_21  Fallback timeout 8s → 3s  (saves up to 5s × 4 items)")
        total_changed += 1
        break

# ─────────────────────────────────────────────────────────────────────────────
# SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
print()
print("=" * 65)
print(f"Total optimizations applied: {total_changed}/10")
print(f"Expected time saving: ~5–10 seconds")
print(f"Expected new time:    ~5:45–5:50 (down from 5:57)")
print("=" * 65)

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.writelines(lines)

print("✅  Saved to Main.xaml — ready to run!")
