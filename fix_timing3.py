filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content
changes = []

# Fix 1: Sold-to-Party click delay: 1s -> 0.5s
old = 'ClickType="Single" DelayAfter="1" DisplayName="Click \'Sold-to Party\'"'
new = 'ClickType="Single" DelayAfter="0.5" DisplayName="Click \'Sold-to Party\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("Sold-to-Party DelayAfter: 1s -> 0.5s")
else:
    changes.append("SKIPPED (not found): Sold-to-Party DelayAfter")

# Fix 2: Add Product Line delay: 0.2s -> 0.1s
old = 'Duration="00:00:00.2000000"'
new = 'Duration="00:00:00.1000000"'
if old in content:
    content = content.replace(old, new)
    changes.append("Add Product Line Delay: 0.2s -> 0.1s (x4 items)")
else:
    changes.append("SKIPPED (not found): Product Line Delay")

# Fix 3: Belt Execution render delay: 0.5s -> 0.3s
old = 'FromSeconds(0.5)'
new = 'FromSeconds(0.3)'
if old in content:
    content = content.replace(old, new)
    changes.append("Belt Execution Delay: 0.5s -> 0.3s (x4 items)")
else:
    changes.append("SKIPPED (not found): Belt Execution Delay")

# Fix 4: ClipboardMode Never -> Always on Material Description (NTypeInto_15) - in popup
old = 'ClipboardMode="Never" DisplayName="Type Into \'Material Description\'"'
new = 'ClipboardMode="Always" DisplayName="Type Into \'Material Description\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("ClipboardMode -> Always: Material Description (x4 items)")
else:
    changes.append("SKIPPED (not found): Material Description ClipboardMode")

# Fix 5: ClipboardMode Never -> Always on Quantity (NTypeInto_14)
old = 'ClipboardMode="Never" DisplayName="Type Into \'Quantity\'"'
new = 'ClipboardMode="Always" DisplayName="Type Into \'Quantity\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("ClipboardMode -> Always: Quantity (x4 items)")
else:
    changes.append("SKIPPED (not found): Quantity ClipboardMode")

# Fix 6: ClipboardMode Never -> Always on Ordered Width (NTypeInto_16)
old = 'ClipboardMode="Never" ContinueOnError="True" DisplayName="Type Into \'Ordered Width\'"'
new = 'ClipboardMode="Always" ContinueOnError="True" DisplayName="Type Into \'Ordered Width\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("ClipboardMode -> Always: Ordered Width (x4 items)")
else:
    changes.append("SKIPPED (not found): Ordered Width ClipboardMode")

# Fix 7: ClipboardMode Never -> Always on Ordered Length (NTypeInto_17)
old = 'ClipboardMode="Never" ContinueOnError="True" DisplayName="Type Into \'Ordered Length\'"'
new = 'ClipboardMode="Always" ContinueOnError="True" DisplayName="Type Into \'Ordered Length\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("ClipboardMode -> Always: Ordered Length (x4 items)")
else:
    changes.append("SKIPPED (not found): Ordered Length ClipboardMode")

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\n SUCCESS - {len([c for c in changes if 'SKIPPED' not in c])} changes applied:")
else:
    print("\n WARNING: No changes were made!")

for i, c in enumerate(changes, 1):
    status = "OK" if "SKIPPED" not in c else "!!"
    print(f"   [{status}] {i}. {c}")

print("\nExpected savings: ~20-30 seconds per run")
