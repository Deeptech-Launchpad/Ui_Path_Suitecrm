import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    content = f.read()

# Count occurrences before
before_count = len(re.findall(r"htmlwindowname='Accounts_popup_window\d+'", content))
print(f"Found {before_count} occurrences of Accounts_popup_window<number>")

# Replace ALL Accounts_popup_window<digits> with Accounts_popup_window* (wildcard)
# This fixes BOTH:
#   - Line 566: ApplicationCard Selector (the main gate - root cause!)
#   - Lines 516, 537, 546: ScopeSelectorArgument (inner activities)
fixed_content = re.sub(
    r"htmlwindowname='Accounts_popup_window\d+'",
    "htmlwindowname='Accounts_popup_window*'",
    content
)

after_count = len(re.findall(r"htmlwindowname='Accounts_popup_window\*'", fixed_content))
print(f"Replaced with wildcard: {after_count} occurrences")

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.write(fixed_content)

print("Done! All Accounts_popup_window selectors now use wildcard (*)")
print("The ApplicationCard selector (line ~566) is now permanently fixed.")
