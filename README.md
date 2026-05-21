# Ui_Path_Suitecrm — Precot Automation

> UiPath RPA automation that reads a PDF Purchase Order and auto-fills a SuiteCRM quote with all line items.

## 🚀 What It Does

1. **Reads PDF** — Extracts data from `Purchase order.pdf` using OmniPage OCR
2. **Fills SuiteCRM Quote** — Automatically enters:
   - Quote Name & PO Number
   - Requested Delivery Date
   - Sold-to Party (WHITE & CO)
   - Up to 4 product line items with:
     - Product Code (Material Description search)
     - Quantity
     - Ordered Width & Length
     - Belt Execution (Endless belt)

## ⏱️ Performance

| Metric | Value |
|--------|-------|
| Best execution time | ~05:41 |
| Latest run | ~05:45 |
| Target | 05:00 |

## 📁 Project Structure

```
Main.xaml          ← Main workflow
project.json       ← UiPath project config
Config/
  license.key      ← License file
fix_*.py           ← Optimization/fix scripts (history)
.gitignore         ← Excludes compiled/cache files
```

## 🛠️ Requirements

- UiPath Studio (Windows, .NET 6)
- Chrome browser
- SuiteCRM access at `inukportal.habasit.com`
- PDF file at `C:\Users\sasikumar\Downloads\Purchase order.pdf`

## 📦 Key Activities

- `UiPath.PDF.Activities` — Read PDF with OCR
- `UiPath.UIAutomationNext.Activities` — Modern UI automation
- `UiPath.OmniPage.Activities` — OCR engine

## 🔧 Dependencies

See `project.json` for full package list.
