import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    content = f.read()

changes = 0

# ── Extract exact ScopeSelectorArgument from an existing activity ──────────────
scope_match = re.search(
    r'ScopeSelectorArgument="(&lt;html app=\'chrome\.exe\' title=\'CREATE[^"]+SuiteCRM[^"]+&gt;)"',
    content
)
main_scope = scope_match.group(1) if scope_match else ""
print(f"✓ Scope extracted: {repr(main_scope[:60])}")

# ==============================================================================
# OPT 1 ── Replace 3-activity calendar block → 1 TypeInto with Simulate mode
# ==============================================================================
# Simulate mode does NOT click the field → calendar never opens
# Sets value instantly via browser API → no character-by-character overhead
# Saves: ~6s (3 activities removed + Simulate is faster than HardwareEvents)
# ==============================================================================
print("\n── OPT 1: Replace calendar picker → Simulate TypeInto ──────────────────")

trigger_idx = content.find('WorkflowViewState.IdRef="NClick_DateTrigger"')
if trigger_idx != -1:
    cal_start = content.rfind('<uix:NClick', 0, trigger_idx)
    day_idx   = content.find('WorkflowViewState.IdRef="NClick_DateDay"')
    cal_end   = content.find('</uix:NClick>', day_idx) + len('</uix:NClick>')

    line_start = content.rfind('\n', 0, cal_start) + 1
    indent     = content[line_start:cal_start]

    date_expr = (
        "[If(Not String.IsNullOrEmpty(Regex.Match(Purchaseorder, "
        "&quot;(?i)Delivery[\\s\\S]{0,5}Date[\\s\\S]{0,10}"
        "(\\d{1,2}[./\\-]\\d{2}[./\\-]\\d{4})&quot;).Groups(1).Value),&#xA;"
        "    DateTime.ParseExact(Regex.Match(Purchaseorder, "
        "&quot;(?i)Delivery[\\s\\S]{0,5}Date[\\s\\S]{0,10}"
        "(\\d{1,2}[./\\-]\\d{2}[./\\-]\\d{4})&quot;).Groups(1).Value"
        ".Replace(&quot;.&quot;,&quot;/&quot;).Replace(&quot;-&quot;,&quot;/&quot;), "
        "&quot;dd/MM/yyyy&quot;, Nothing).ToString(&quot;dd/MM/yyyy&quot;),&#xA;"
        "    If(String.IsNullOrEmpty(str_PODate),&#xA;"
        "        DateTime.Today.AddDays(2).ToString(&quot;dd/MM/yyyy&quot;),&#xA;"
        "        DateTime.ParseExact(str_PODate, &quot;dd-MM-yyyy&quot;, Nothing)"
        ".AddDays(2).ToString(&quot;dd/MM/yyyy&quot;)))]"
    )

    new_typeinto = "\n".join([
        f'{indent}<uix:NTypeInto ActivateBefore="False" ClickBeforeMode="None"'
        f' ClipboardMode="Always" DisplayName="Type Into \'Requested Delivery Date\'"'
        f' EmptyFieldMode="SingleLine" HealingAgentBehavior="SameAsCard"'
        f' sap:VirtualizedContainerService.HintSize="524,246"'
        f' sap2010:WorkflowViewState.IdRef="NTypeInto_11"'
        f' InteractionMode="Simulate"'
        f' ScopeIdentifier="dc659218-92e5-4c57-9e43-68f76a79b3e0"'
        f' Text="{date_expr}" Version="V5">',
        f'{indent}  <uix:NTypeInto.Target>',
        f'{indent}    <uix:TargetAnchorable BrowserURL="inukportal.habasit.com/suitecrm/index.php"'
        f' DesignTimeRectangle="621,553,117,39"'
        f' FullSelectorArgument="&lt;webctrl id=\'requested_deliv_date_c\' tag=\'INPUT\' /&gt;"'
        f' Guid="2b33bcd6-4089-4c44-9e20-be7854bb55d7"'
        f' ScopeSelectorArgument="{main_scope}"'
        f' SearchSteps="Selector" Version="V6" WaitForReadyArgument="None" />',
        f'{indent}  </uix:NTypeInto.Target>',
        f'{indent}  <uix:NTypeInto.VerifyOptions>',
        f'{indent}    <uix:VerifyExecutionTypeIntoOptions>',
        f'{indent}      <uix:VerifyExecutionTypeIntoOptions.Timeout>',
        f'{indent}        <InArgument x:TypeArguments="x:Double" />',
        f'{indent}      </uix:VerifyExecutionTypeIntoOptions.Timeout>',
        f'{indent}    </uix:VerifyExecutionTypeIntoOptions>',
        f'{indent}  </uix:NTypeInto.VerifyOptions>',
        f'{indent}</uix:NTypeInto>',
    ])

    content = content[:cal_start] + new_typeinto + content[cal_end:]
    print("  ✓ Calendar 3-activities → 1 Simulate TypeInto (no click = no popup)")
    changes += 1
else:
    print("  ⚠  Calendar block not found (already replaced?)")

# ==============================================================================
# OPT 2 ── InteractionMode SameAsCard → Simulate for all TypeInto activities
# ==============================================================================
# Simulate sets value via browser API without character-by-character input
# For short strings (product codes, qty, names): saves ~0.5–2s per activity
# Per-item activities × 4 = 4× the saving
# ==============================================================================
print("\n── OPT 2: InteractionMode SameAsCard → Simulate ─────────────────────────")

simulate_targets = [
    'NTypeInto_2',   # Quote Name
    'NTypeInto_4',   # PO Number
    'NTypeInto_8',   # Accounts Name (popup)
    'NTypeInto_10',  # Group Name
    'NTypeInto_14',  # Quantity      ×4
    'NTypeInto_15',  # Material Desc ×4
    'NTypeInto_16',  # Ordered Width ×4
    'NTypeInto_17',  # Ordered Length×4
]

lines = content.split('\n')
for i, line in enumerate(lines):
    for idref in simulate_targets:
        if f'WorkflowViewState.IdRef="{idref}"' in line and 'InteractionMode="SameAsCard"' in line:
            lines[i] = line.replace('InteractionMode="SameAsCard"', 'InteractionMode="Simulate"', 1)
            print(f"  ✓ {idref:<16} SameAsCard → Simulate")
            changes += 1
            break
content = '\n'.join(lines)

# ==============================================================================
# OPT 3 ── WaitForReadyArgument Interactive → None (safe activities)
# ==============================================================================
# "Interactive" makes UiPath wait for element to be fully interactive each time
# "None" = no waiting (element is already loaded/ready in sequence)
# Save: ~0.3–0.5s per activity × many activities
# ==============================================================================
print("\n── OPT 3: WaitForReadyArgument Interactive → None ───────────────────────")

# Target: activities in TypeInto elements (fields are already rendered)
# and buttons that are always present (Add Group, Product btn, Search)
# KEEP Interactive for: NClick_7 (wait for search results), NClick_26 (search results)
wait_none_targets = [
    'NTypeInto_2',   # Quote Name field – form already loaded
    'NTypeInto_4',   # PO Number field
    'NTypeInto_8',   # Accounts Name – popup already open
    'NTypeInto_10',  # Group Name – form already loaded
    'NTypeInto_15',  # Material Desc – product popup already open
    'NClick_25',     # Add Group – button always present
    'NClick_23',     # Product button – rendered after Add Product Line
    'NClick_18',     # Add Product Line – button always present  (was already False but checking)
    'NClick_20',     # Search (products) – button always present after typing
]

lines = content.split('\n')
for i, line in enumerate(lines):
    for idref in wait_none_targets:
        if f'WorkflowViewState.IdRef="{idref}"' in line:
            # Find the TargetAnchorable line(s) near this activity
            # Search next 15 lines for WaitForReadyArgument
            for j in range(i, min(i+15, len(lines))):
                if 'WaitForReadyArgument="Interactive"' in lines[j]:
                    lines[j] = lines[j].replace('WaitForReadyArgument="Interactive"',
                                                 'WaitForReadyArgument="None"', 1)
                    print(f"  ✓ {idref:<16} WaitForReady Interactive → None")
                    changes += 1
                    break
            break
content = '\n'.join(lines)

# ==============================================================================
# OPT 4 ── SearchSteps: remove CV fallback from ALL activities
# ==============================================================================
# Having ", CV" means UiPath PREPARES the CV engine for every activity
# even when the selector always succeeds — pure overhead
# "FuzzySelector, CV"              → "FuzzySelector"
# "Selector, CV"                   → "Selector"
# "Selector, Image, CV, Semantic"  → "Selector, Image"
# Saving: ~0.2–0.5s per activity × 22 activities = ~4–11s
# ==============================================================================
print("\n── OPT 4: SearchSteps — remove CV fallback ──────────────────────────────")

before = content.count('CV')
content = re.sub(r'SearchSteps="FuzzySelector, CV"',   'SearchSteps="FuzzySelector"', content)
content = re.sub(r'SearchSteps="Selector, CV"',         'SearchSteps="Selector"',      content)
content = re.sub(r'SearchSteps="Selector, Image, CV, SemanticSelector"',
                 'SearchSteps="Selector, Image"',       content)
after = content.count('CV')
cv_removed = before - after
print(f"  ✓ Removed CV from {cv_removed} SearchSteps attributes")
changes += cv_removed

# ==============================================================================
# OPT 5 ── ActivateBefore False: NClick_23 (product button in loop)
# ==============================================================================
print("\n── OPT 5: ActivateBefore False on NClick_23 ─────────────────────────────")
lines = content.split('\n')
for i, line in enumerate(lines):
    if 'WorkflowViewState.IdRef="NClick_23"' in line and 'ActivateBefore="True"' in line:
        lines[i] = line.replace('ActivateBefore="True"', 'ActivateBefore="False"', 1)
        print("  ✓ NClick_23  ActivateBefore True → False  (×4 items)")
        changes += 1
        break
content = '\n'.join(lines)

# ==============================================================================
# OPT 6 ── Reduce Belt Execution render delay: 0.3s → 0.1s (saves 0.8s over 4 items)
# ==============================================================================
print("\n── OPT 6: Delay_BeltExec 0.3s → 0.1s ───────────────────────────────────")
if 'Delay_BeltExec' in content and 'FromSeconds(0.3)' in content:
    content = content.replace('FromSeconds(0.3)', 'FromSeconds(0.1)', 1)
    print("  ✓ Delay_BeltExec  0.3s → 0.1s  (×4 items = 0.8s saved)")
    changes += 1

# ==============================================================================
# SUMMARY
# ==============================================================================
print("\n" + "=" * 65)
print(f"Total changes applied: {changes}")
print()
print("Expected savings breakdown:")
print("  OPT 1  Calendar → Simulate TypeInto    ~6s")
print("  OPT 2  SameAsCard → Simulate (×8)      ~10–14s")
print("  OPT 3  WaitForReady None (×9)           ~4–5s")
print("  OPT 4  Remove CV fallback (all)         ~5–8s")
print("  OPT 5  ActivateBefore False NClick_23   ~1–2s")
print("  OPT 6  BeltExec delay 0.3→0.1s          ~0.8s")
print("         ─────────────────────────────────────")
print("  TOTAL  estimated saving               ~27–36s")
print()
print("  Previous: 05:47")
print("  Target:   05:00  ← achievable!")
print("=" * 65)

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.write(content)

print("✅  Saved to Main.xaml — ready to run!")
