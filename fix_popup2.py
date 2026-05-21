filepath = r'C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

original = content

# Simple global replace - change all window1 to window*
# (The window* one at ApplicationCard level won't be affected - it's already *)
old = "Accounts_popup_window1'"
new = "Accounts_popup_window*'"

count = content.count(old)
content = content.replace(old, new)

if content != original:
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"\n SUCCESS! Changed {count} occurrence(s) of 'window1' -> 'window*'")
    
    # Verify
    remaining1 = content.count("Accounts_popup_window1'")
    remaining_star = content.count("Accounts_popup_window*'")
    print(f"   Accounts_popup_window1 remaining : {remaining1}  (should be 0)")
    print(f"   Accounts_popup_window* total     : {remaining_star}  (should be 4)")
    print("\n Sold-to Party will now fill correctly!")
else:
    print(f"\n No matches found for '{old}'")
    print("Checking what IS in the file...")
    import re
    matches = re.findall(r'Accounts_popup_window\S+', content)
    print(f"Found: {set(matches)}")
