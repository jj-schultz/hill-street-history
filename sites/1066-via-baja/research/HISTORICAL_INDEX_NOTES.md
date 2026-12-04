# RecorderWorks historical index access

Verified December 4, 2026. These observations concern source access, not a verified ownership chain for Lot 61.

The modern name search begins January 1, 1986. The separate **Old Book** workflow exposes historical index books, including all records for 1968. Do not treat the modern-search start date as the start of all available county records.

Observed 1968 selection:
- Book description: All Records From 01/01/1968 To 12/31/1968; rendered option value `1968X`.
- Book tab H; rendered option value `1968X|H`.
- Display Index opens a name-finder scan. The first selected sheet (document image id 15339191) covers Golds through Hatton.
- **Next Index Page** moves to the next alphabetical sheet (document image id 15339316), covering Hauer through Hope Land Co. This sheet includes Highland Grocery, not a verified Highland Estates entry. No negative claim about the entire 1968 index is warranted from these two sheets.
- Names at the head of each numbered fiche cell are navigation aids. A name in that finder is not itself evidence of this parcel or residence.

The displayed scan source is a public `ImageResourceOB.axd` URL. Exact observed URLs can be downloaded with `curl --max-time 15`. The first scan is 4544 x 3488 pixels; the source watermark is preserved.

Changing only `imgIndex=1` to `imgIndex=2` returned the same 4194304-byte JPEG and SHA256 bf0e5fa2a259e0b242c2d111b4138ebd7c2f895c748f0a5715bbd5e4529dec34. The apparent second-page download was a duplicate and was moved to ignored scratch. Use the actual viewer navigation and read the newly rendered asset URL. Do not infer a new page from a changed counter alone.

The browser asset-bundle call stalled overnight and returned an expired-continuation error. It did not supply a verified output path. Do not repeat that export method for these images. On recovery the old browser session had expired to the recorder's portal; the existing tab was observed there before restarting the lookup. Lightweight documented browser tab handles and DOM snapshots worked; the automatic accessibility snapshot on `cua.getTab` timed out once. No recorded document was ordered or purchased.

Source: https://crsecurepayment.com/RW/?ln=en

## 1954–56 grantor book navigation
Selected 1954R / H-K. First-sheet finding key points Hi through Hik to printed page 13; company names may use a separate corporations/firms/special sequence. Footer reads “Assign the first ‘set’ or name of unit to page 89,” not 99. Index Page control 13 opened observed image docid 13300334, saved index-1954R-HK-viewer13.jpg (8928 x 5880). Visually inspected: Ham/Hampshire/Hamilton/Hampton entries, 1955; right printed page header 5 with superscript -3. Thus viewer control 13 does not directly equal the printed finding-key page 13. No Highland Estates deed or Lot 61 transaction identified. Do not infer ownership from these unrelated names.

Viewer progression from control13: Forward25 selected observed doc13300345 (saved forward25.jpg), printed11/-4, Haw/Hay personal entries1955. Forward5 selected13353683 (viewer43.jpg), printed11/-9, Haw/Hay1956. Forward5 selected13353687 (viewer48.jpg), printed13/-5, He/Hi personal entriesMay–August1955. All downloaded bounded20sec and visually read; no Highland Estates entry on these sheets. Printed13 is a chronological sequence of personal-name entries, while the initial key has a corporations/firms/special tab. Next useful step: inspect that special sequence rather than treat personal-name page13 as an exhaustive company lookup. Current browser tab9 preserved at doc13353687.
