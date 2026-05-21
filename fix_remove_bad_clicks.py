import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, "r", encoding="utf-8") as f:
    content = f.read()

original = content

# -----------------------------------------------------------------------
# Remove NClick_27  (calendar trigger re-click — opens calendar again)
# -----------------------------------------------------------------------
pattern_27 = r'\s*<uix:NClick[^>]*WorkflowViewState\.IdRef="NClick_27".*?</uix:NClick>'
content, n27 = re.subn(pattern_27, "", content, flags=re.DOTALL)
print(f"NClick_27 removed: {n27} occurrence(s)")

# -----------------------------------------------------------------------
# Remove NClick_28  (wrong month click — hardcoded April 2026)
# -----------------------------------------------------------------------
pattern_28 = r'\s*<uix:NClick[^>]*WorkflowViewState\.IdRef="NClick_28".*?</uix:NClick>'
content, n28 = re.subn(pattern_28, "", content, flags=re.DOTALL)
print(f"NClick_28 removed: {n28} occurrence(s)")

if n27 + n28 > 0:
    with open(xaml_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("\n✅ FIXED! Both bad activities removed.")
    print("Date flow is now: TypeInto_11 (type date + Tab) → Sold-to Party")
else:
    print("⚠️  Activities not found — no changes made.")
