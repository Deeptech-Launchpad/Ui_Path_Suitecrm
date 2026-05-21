import re

xaml_path = r"C:\Users\sasikumar\OneDrive\Documents\UiPath\Precot\Main.xaml"

with open(xaml_path, 'r', encoding='utf-16') as f:
    content = f.read()

# ── Extract the exact ScopeSelectorArgument for the main CREATE window ─────────
# Copy it byte-for-byte from an existing activity to avoid encoding issues
scope_match = re.search(
    r'id=\'btn_billing_account\'[^/]*/&gt;"[^S]*ScopeSelectorArgument="([^"]+)"',
    content
)
if not scope_match:
    scope_match = re.search(
        r'ScopeSelectorArgument="(&lt;html app=\'chrome\.exe\' title=\'CREATE[^"]*SuiteCRM[^"]*&gt;)"',
        content
    )
if not scope_match:
    print("ERROR: Cannot find main window ScopeSelectorArgument")
    exit(1)

main_scope = scope_match.group(1)
print(f"✓ Extracted main scope selector from existing activity")

# ── Find the complete NTypeInto_11 element ─────────────────────────────────────
marker      = 'WorkflowViewState.IdRef="NTypeInto_11"'
marker_idx  = content.find(marker)
if marker_idx == -1:
    print("ERROR: NTypeInto_11 not found – already replaced?")
    exit(1)

elem_start  = content.rfind('<uix:NTypeInto', 0, marker_idx)
line_start  = content.rfind('\n', 0, elem_start) + 1
indent      = content[line_start:elem_start]          # preserve indentation

close_tag   = '</uix:NTypeInto>'
elem_end    = content.find(close_tag, marker_idx) + len(close_tag)

print(f"✓ Found NTypeInto_11 ({elem_end - elem_start} chars)")

# ── Day-number VB expression (XML-encoded) ─────────────────────────────────────
# Produces "22" / "5" etc. – the integer day that will be clicked in the picker
day_vb = (
    "If(Not String.IsNullOrEmpty("
        "Regex.Match(Purchaseorder,"
        " &quot;(?i)Delivery[\\s\\S]{0,5}Date[\\s\\S]{0,10}"
        "(\\d{1,2}[./\\-]\\d{2}[./\\-]\\d{4})&quot;).Groups(1).Value),"
    " DateTime.ParseExact("
        "Regex.Match(Purchaseorder,"
        " &quot;(?i)Delivery[\\s\\S]{0,5}Date[\\s\\S]{0,10}"
        "(\\d{1,2}[./\\-]\\d{2}[./\\-]\\d{4})&quot;).Groups(1).Value"
        ".Replace(&quot;.&quot;,&quot;/&quot;).Replace(&quot;-&quot;,&quot;/&quot;),"
        " &quot;dd/MM/yyyy&quot;, Nothing).Day.ToString(),"
    " If(String.IsNullOrEmpty(str_PODate),"
        " DateTime.Today.AddDays(2).Day.ToString(),"
        " DateTime.ParseExact(str_PODate, &quot;dd-MM-yyyy&quot;, Nothing)"
        ".AddDays(2).Day.ToString()))"
)

# ── Build the two replacement NClick activities + Delay ───────────────────────
i = indent   # shorthand

new_block = "\n".join([
    # ── 1. Click the 📅 calendar trigger button ──
    f'{i}<uix:NClick ActivateBefore="False" ClickType="Single"'
    f' DisplayName="Click Date Picker Icon" HealingAgentBehavior="SameAsCard"'
    f' sap:VirtualizedContainerService.HintSize="524,194"'
    f' sap2010:WorkflowViewState.IdRef="NClick_DateTrigger"'
    f' InteractionMode="SameAsCard" KeyModifiers="None" MouseButton="Left"'
    f' ScopeIdentifier="dc659218-92e5-4c57-9e43-68f76a79b3e0" Version="V5">',
    f'{i}  <uix:NClick.Target>',
    f'{i}    <uix:TargetAnchorable'
    f' BrowserURL="inukportal.habasit.com/suitecrm/index.php"'
    f' DesignTimeRectangle="0,0,0,0"'
    f' FullSelectorArgument="&lt;webctrl id=\'requested_deliv_date_c_trigger\' tag=\'INPUT\' /&gt;"'
    f' Guid="c1d2e3f4-a5b6-7890-cdef-012345678901"'
    f' ScopeSelectorArgument="{main_scope}"'
    f' SearchSteps="Selector" Version="V6" WaitForReadyArgument="Interactive" />',
    f'{i}  </uix:NClick.Target>',
    f'{i}</uix:NClick>',

    # ── 2. Wait for calendar popup to render ──
    f'{i}<Delay Duration="00:00:00.4000000"'
    f' sap:VirtualizedContainerService.HintSize="488,123"'
    f' sap2010:WorkflowViewState.IdRef="Delay_CalendarOpen" />',

    # ── 3. Click the correct day cell in the calendar grid ──
    f'{i}<uix:NClick ActivateBefore="False" ClickType="Single"'
    f' DisplayName="Click Day in Date Picker" HealingAgentBehavior="SameAsCard"'
    f' sap:VirtualizedContainerService.HintSize="524,194"'
    f' sap2010:WorkflowViewState.IdRef="NClick_DateDay"'
    f' InteractionMode="SameAsCard" KeyModifiers="None" MouseButton="Left"'
    f' ScopeIdentifier="dc659218-92e5-4c57-9e43-68f76a79b3e0" Version="V5">',
    f'{i}  <uix:NClick.Target>',
    f'{i}    <uix:TargetAnchorable'
    f' BrowserURL="inukportal.habasit.com/suitecrm/index.php"'
    f' DesignTimeRectangle="0,0,0,0"'
    f' FullSelectorArgument="[&quot;&lt;webctrl class=\'ui-state-default\' tag=\'A\''
    f' aaname=\'&quot; + {day_vb} + &quot;\' /&gt;&quot;]"'
    f' Guid="d2e3f4a5-b6c7-8901-defa-123456789012"'
    f' ScopeSelectorArgument="{main_scope}"'
    f' SearchSteps="Selector, CV" Version="V6" WaitForReadyArgument="Interactive" />',
    f'{i}  </uix:NClick.Target>',
    f'{i}</uix:NClick>',
])

# ── Apply replacement ──────────────────────────────────────────────────────────
new_content = content[:elem_start] + new_block + content[elem_end:]

with open(xaml_path, 'w', encoding='utf-16') as f:
    f.write(new_content)

print()
print("=" * 60)
print("✅  Done! Date entry now uses the calendar picker:")
print("   Step 1 – Click 📅 trigger button  (opens calendar)")
print("   Step 2 – Wait 0.4 s              (calendar renders)")
print("   Step 3 – Click the correct day   (dynamic selector)")
print()
print("   Selector used for day click:")
print('   <webctrl class="ui-state-default" tag="A" aaname="[day]" />')
print("=" * 60)
