# Delegate Sorter

Delegate Sorter lets the team sort delegate lists without ever seeing names. It swaps the identifying columns for a Unique Delegate Number (UDN), then puts the names back once sorting is done.

## Using it

Open `Delegate-Sorter.html` in Chrome or Edge by double-clicking it. You don't need to install anything or be online.

### Step 1: Anonymise (data owner)

1. Load the original Excel or CSV list.
2. Check which columns to strip. Columns A, B and C (First Name, Last Name, Company) are ticked by default. The app warns you if any column you keep seems to contain email addresses or phone numbers.
3. Set a password for the key file. It needs at least 8 characters.
4. Download the **encrypted key** (`..._KEY_<batch>.udnkey`) first, then the **anonymised file** (`..._ANONYMISED_<batch>.xlsx`).
5. Send only the anonymised file to the team. Keep the key and password somewhere secure.

### What the team can do

- Sort, filter and reorder rows freely.
- Split delegates across several sheets, such as one per session.
- Add columns, heading rows and subtotals.
- Move the UDN column.

They **must not** change or delete the values in the "Unique Delegate Number" column.

### Step 2: Re-identify (data owner)

1. Go to the **2. Re-identify** tab, load the `.udnkey` file and enter the password.
2. Load the team's sorted file.
3. Click **Match and build final file**, then check the match report:
   - **Delegates not in sorted file**: rows the team removed.
   - **Unknown UDNs**: UDNs this key doesn't recognise. Usually a typo or the wrong key. These rows are marked `UNKNOWN UDN` in the final file.
   - **Duplicates**: the same delegate appears twice on one sheet.
   - Rows with no UDN, like headings or subtotals, are kept unchanged.
4. Download the final file. The team's sort order, sheets and extra columns are kept, and the stripped columns go back where the UDN column was.

Optional settings: keep the UDN column in the final file, or add a "Match report" sheet.

## How the data is protected

- **No network access.** A Content Security Policy blocks every request the page could make, so delegate data never leaves the computer. Everything happens in the browser tab.
- **Encrypted key.** The UDN-to-name link is stored only in the key file, encrypted with AES-256-GCM. The key is derived from your password with PBKDF2-SHA256 at 310,000 iterations. A wrong password or a tampered file is rejected.
- **Random UDNs** (for example `DEL-7KQ3XM`). They don't reveal the original order of the list, which was alphabetical.
- **Batch check.** The anonymised file carries a batch ID in its document properties, and the app warns if you try to match it against the wrong key.
- **Nothing is stored.** The app doesn't save anything in the browser. Use **Clear everything** or close the tab to forget loaded files.

Note: if you lose the key file or forget its password, the names can't be recovered from the anonymised file. Keep the original spreadsheet as your backup.

## Limitations

- Cell formatting (colours, fonts, merged cells) isn't carried into the exported files, but values, dates and sheet structure are.
- Formulas in the team's file are exported as their calculated values.

## For maintainers

- `src/app.html`: the application source.
- `vendor/xlsx.full.min.js`: SheetJS 0.20.3, from the official cdn.sheetjs.com. This version includes the fixes for the prototype-pollution and ReDoS issues found in 0.18.x.
- `build.py`: embeds SheetJS into the single-file `Delegate-Sorter.html` and writes an identical `index.html` for GitHub Pages. Run `python build.py` after editing `src/app.html`, then commit and push.
