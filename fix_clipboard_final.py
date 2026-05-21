import re

filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# Step 1: Change ALL ClipboardMode="Always" -> "Never"
count_always = content.count('ClipboardMode="Always"')
content = content.replace('ClipboardMode="Always"', 'ClipboardMode="Never"')

# Step 2: Restore NTypeInto_11 (Requested Delivery Date) back to Always
# This one was Always BEFORE our changes and should stay Always
content = content.replace(
    'sap2010:WorkflowViewState.IdRef="NTypeInto_11" InteractionMode="HardwareEvents"',
    'sap2010:WorkflowViewState.IdRef="NTypeInto_11_PLACEHOLDER" InteractionMode="HardwareEvents"'
)
content = content.replace(
    'ClipboardMode="Never" DisplayName="Type Into \'Requested Delivery Date\'"',
    'ClipboardMode="Always" DisplayName="Type Into \'Requested Delivery Date\'"'
)
content = content.replace(
    'sap2010:WorkflowViewState.IdRef="NTypeInto_11_PLACEHOLDER" InteractionMode="HardwareEvents"',
    'sap2010:WorkflowViewState.IdRef="NTypeInto_11" InteractionMode="HardwareEvents"'
)

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Verify
    remaining_always = content.count('ClipboardMode="Always"')
    remaining_never  = content.count('ClipboardMode="Never"')
    print(f"\n SUCCESS!")
    print(f"   Changed {count_always} ClipboardMode instances from Always -> Never")
    print(f"   Restored NTypeInto_11 (Delivery Date) back to Always")
    print(f"\n Final state in file:")
    print(f"   ClipboardMode='Always' : {remaining_always}  (only Delivery Date)")
    print(f"   ClipboardMode='Never'  : {remaining_never}  (all other TypeInto fields)")
else:
    print("\n No changes made — already in correct state!")
