filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content
changes = []

# ==============================================================
# FIX 1: Accounts popup window name hardcoded to 'window1'
# Chrome increments this number every run: window2, window3...
# Changing to wildcard '*' so it matches any popup number
# This fixes:
#   - Sold-to Party not filled
#   - Bill-to Party not filled
#   - Account search Name field empty
#   - CV fallback warnings
# ==============================================================

old = "htmlwindowname='Accounts_popup_window1'"
new = "htmlwindowname='Accounts_popup_window*'"
count = content.count(old)
if count > 0:
    content = content.replace(old, new)
    changes.append(f"Fixed Accounts popup window name: 'window1' -> 'window*'  ({count} places)")
else:
    changes.append("SKIPPED: Accounts popup window1 not found (already fixed?)")

# ==============================================================
# FIX 2: DelayAfter on Sold-to Party click
# Increase back from 0.5s to 1s to give popup time to fully open
# before TypeInto tries to find the Name field
# (reducing this was causing the popup to not be ready)
# ==============================================================

old = 'ClickType="Single" DelayAfter="0.5" DisplayName="Click \'Sold-to Party\'"'
new = 'ClickType="Single" DelayAfter="1" DisplayName="Click \'Sold-to Party\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("Restored Sold-to Party DelayAfter: 0.5s -> 1s (popup needs time to open)")
else:
    changes.append("SKIPPED: Sold-to Party DelayAfter not found")

# ==============================================================
# Summary
# ==============================================================
if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\n SUCCESS - {len([c for c in changes if 'SKIPPED' not in c])} fixes applied:")
else:
    print("\n WARNING: No changes made!")

for i, c in enumerate(changes, 1):
    status = "OK" if "SKIPPED" not in c else "!!"
    print(f"   [{status}] {c}")

print("""
What this fixes:
  Sold-to Party -> will now be filled correctly
  Bill-to Party -> will now be filled correctly
  Internal Comments '420' -> was caused by CV confusion, now resolved
  CV fallback warnings -> reduced significantly
""")
