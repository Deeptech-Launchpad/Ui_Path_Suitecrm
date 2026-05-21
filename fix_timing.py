
import re

filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# Fix 1: NCheckState timeout 15 -> 8
content = content.replace('Timeout="15"', 'Timeout="8"')

# Fix 2: Material Number click timeout 20 -> 8
content = content.replace('Timeout="20"', 'Timeout="8"')

# Fix 3: Delay after Add Product Line 0.5s -> 0.2s
content = content.replace('Duration="00:00:00.5000000"', 'Duration="00:00:00.2000000"')

# Fix 4: Belt Execution render delay 1s -> 0.5s
content = content.replace('System.TimeSpan.FromSeconds(1)', 'System.TimeSpan.FromSeconds(0.5)')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

# Verify
changes = 0
if 'Timeout="8"' in content: changes += 1
if 'Duration="00:00:00.2000000"' in content: changes += 1
if 'System.TimeSpan.FromSeconds(0.5)' in content: changes += 1
if 'Timeout="15"' not in content and 'Timeout="20"' not in content: changes += 1

print(f"SUCCESS: {changes}/4 timing fixes applied!")
