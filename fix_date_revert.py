import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    lines = f.readlines()

fixes = 0

for i, line in enumerate(lines):
    if 'WorkflowViewState.IdRef="NTypeInto_11"' in line:

        # Fix 1: Simulate → HardwareEvents  (needs real keyboard events for date field)
        if 'InteractionMode="Simulate"' in line:
            lines[i] = lines[i].replace('InteractionMode="Simulate"',
                                         'InteractionMode="HardwareEvents"', 1)
            print("  ✓ NTypeInto_11  InteractionMode  Simulate → HardwareEvents")
            fixes += 1

        # Fix 2: ClickBeforeMode="None" → "Single"  (must click field to focus it)
        if 'ClickBeforeMode="None"' in line:
            lines[i] = lines[i].replace('ClickBeforeMode="None"',
                                         'ClickBeforeMode="Single"', 1)
            print("  ✓ NTypeInto_11  ClickBeforeMode  None → Single")
            fixes += 1

        # Fix 3: Add [k(tab)] to close calendar popup after date is typed
        if '[k(tab)]' not in line and 'dd/MM/yyyy&quot;)))]"' in line:
            lines[i] = lines[i].replace(
                'dd/MM/yyyy&quot;)))]"',
                'dd/MM/yyyy&quot;)))] [k(tab)]"', 1)
            print("  ✓ NTypeInto_11  Added [k(tab)] → calendar dismissed after typing")
            fixes += 1

        break   # only one NTypeInto_11

print(f"\n{'=' * 50}")
print(f"Date field fixes applied: {fixes}/3")
print(f"  • HardwareEvents = real keyboard events (SuiteCRM needs these)")
print(f"  • ClickBeforeMode=Single = click field first (triggers focus)")
print(f"  • [k(tab)] = dismisses calendar popup after date entered")
print(f"\n  All other turbo optimisations kept intact.")
print(f"{'=' * 50}")

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.writelines(lines)

print("✅  Saved — ready to run!")
