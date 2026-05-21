import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    lines = f.readlines()

total_changed = 0

# =============================================================================
# FIX 1: Delivery Date — close calendar popup by appending [k(tab)] after date
# =============================================================================
# Problem: SuiteCRM date field opens a calendar picker on click.
#          After typing the date via clipboard, the calendar stays open
#          and blocks subsequent activities (Sold-to Party click, etc.)
# Fix:     Append [k(tab)] OUTSIDE the VB expression so UiPath presses Tab
#          after typing, closing the calendar and confirming the date.
# =============================================================================
print("=" * 65)
print("FIX 1: Delivery Date — dismiss calendar popup with [k(tab)]")
print("=" * 65)

for i, line in enumerate(lines):
    if 'WorkflowViewState.IdRef="NTypeInto_11"' in line:
        if '[k(tab)]' in line:
            print("  ⚠  NTypeInto_11: [k(tab)] already present — skipped")
        elif 'dd/MM/yyyy&quot;)))]"' in line:
            # Append [k(tab)] after the closing ] of the VB expression
            # BEFORE:  ...ToString("dd/MM/yyyy")))]"  Version=
            # AFTER:   ...ToString("dd/MM/yyyy")))] [k(tab)]"  Version=
            lines[i] = line.replace(
                'dd/MM/yyyy&quot;)))]"',
                'dd/MM/yyyy&quot;)))] [k(tab)]"',
                1
            )
            print("  ✓  NTypeInto_11: Added [k(tab)] after date expression")
            print("     Calendar popup will now close automatically after date is typed")
            total_changed += 1
        else:
            print("  ✗  NTypeInto_11: Pattern not matched — check XAML manually")
        break

# =============================================================================
# FIX 2: WaitForReadyArgument Interactive → None on per-item sequential fields
# =============================================================================
# Problem: Each loop iteration (×4 items) waits for "Interactive" state on
#          Qty, Width, Length fields — these are always ready after popup closes.
#          "Interactive" = wait for element to be fully interactive (~0.5-1s each)
#          "None"        = no wait, immediately interact (saves ~0.5s per field)
# Saving:  3 fields × ~0.5s × 4 items = ~6 seconds total
# =============================================================================
print()
print("=" * 65)
print("FIX 2: WaitForReady Interactive → None for per-item loop fields")
print("=" * 65)

wait_targets = {
    'NTypeInto_14': 'Quantity       — field is ready after Products popup closes',
    'NTypeInto_16': 'Ordered Width  — sequential after Quantity',
    'NTypeInto_17': 'Ordered Length — sequential after Width',
}

for i, line in enumerate(lines):
    for idref, reason in wait_targets.items():
        if f'WorkflowViewState.IdRef="{idref}"' in line:
            if 'WaitForReadyArgument="Interactive"' in line:
                lines[i] = line.replace(
                    'WaitForReadyArgument="Interactive"',
                    'WaitForReadyArgument="None"',
                    1
                )
                print(f"  ✓  {idref:<16}  WaitForReady Interactive → None  ({reason})")
                total_changed += 1
            else:
                print(f"  ⚠  {idref}: WaitForReadyArgument not found or already changed")
            break

# =============================================================================
# SUMMARY
# =============================================================================
print()
print("=" * 65)
print(f"Total changes: {total_changed}/4")
print()
print("Expected improvements:")
print("  FIX 1 — Calendar popup dismissed instantly after date typed")
print("          Sold-to Party + subsequent fields no longer blocked")
print("  FIX 2 — ~6s saved from per-item WaitForReady × 4 iterations")
print()
print("  Previous time: 05:54")
print("  Expected time: ~05:42–05:47")
print("=" * 65)

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.writelines(lines)

print("✅  Saved to Main.xaml — ready to run!")
