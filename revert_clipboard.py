filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content
changes = []

# Revert ClipboardMode: Material Description -> Never
old = 'ClipboardMode="Always" DisplayName="Type Into \'Material Description\'"'
new = 'ClipboardMode="Never" DisplayName="Type Into \'Material Description\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("REVERTED: Material Description -> ClipboardMode=Never")

# Revert ClipboardMode: Quantity -> Never
old = 'ClipboardMode="Always" DisplayName="Type Into \'Quantity\'"'
new = 'ClipboardMode="Never" DisplayName="Type Into \'Quantity\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("REVERTED: Quantity -> ClipboardMode=Never")

# Revert ClipboardMode: Ordered Width -> Never
old = 'ClipboardMode="Always" ContinueOnError="True" DisplayName="Type Into \'Ordered Width\'"'
new = 'ClipboardMode="Never" ContinueOnError="True" DisplayName="Type Into \'Ordered Width\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("REVERTED: Ordered Width -> ClipboardMode=Never")

# Revert ClipboardMode: Ordered Length -> Never
old = 'ClipboardMode="Always" ContinueOnError="True" DisplayName="Type Into \'Ordered Length\'"'
new = 'ClipboardMode="Never" ContinueOnError="True" DisplayName="Type Into \'Ordered Length\'"'
if old in content:
    content = content.replace(old, new)
    changes.append("REVERTED: Ordered Length -> ClipboardMode=Never")

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\n SUCCESS - {len(changes)} ClipboardMode reversions applied:")
    for i, c in enumerate(changes, 1):
        print(f"   {i}. {c}")
    print("\nThis restores the 05:42 baseline timing.")
    print("Safe delay reductions (0.5s, 0.1s, 0.3s) are still kept.")
else:
    print("\n Already reverted — no changes needed!")
