# Early telephone directories

Research date: December 4, 2026. First household remains unresolved.

## Primary holdings

Library of Congress U.S. Telephone Directory Collection:
- August 1968, Contra Costa County, usteledirec01729, 177 scans: https://www.loc.gov/item/usteledirec01729/
- August 1976, Central Contra Costa County, usteledirec01735, 207 scans: https://www.loc.gov/item/usteledirec01735/
- August 1977, Central Contra Costa County, usteledirec01737, 207 scans: https://www.loc.gov/item/usteledirec01737/
- August 1978, Central Contra Costa County, usteledirec01739, 223 scans: https://www.loc.gov/item/usteledirec01739/

Saved exact JSON item metadata and full-text transcriptions in this research folder. The 1968 fulltext_file URL is https://tile.loc.gov/storage-services/public/gdcmassbookdig/usteledirec01729/usteledirec01729.text.txt ; later volumes follow the exact URLs in their metadata. Curl succeeds; Python urllib returned HTTP 403. LOC metadata reports access_restricted false and item rights/access text says no known restrictions on use or reproduction. Discovery via The Ancestor Hunt directory finding aid; all public links cite LOC directly.

## Examination and limits

Searched four LOC transcriptions with address variants and nearby Via Baja strings. No target entry verified against an original scan. Transcriptions merge columns and misread street numbers, so no vacancy, nonexistence, unlisted-number or household claim follows. Neighbor entries are search aids only, not evidence for Lot 61. No people-search aggregator used.

Visually examined 1968 scan 8 (zero-based), the August 1968 Pacific Telephone cover. Printed cover identifies Contra Costa County except Richmond, Crockett, El Sobrante, El Cerrito, Pinole, Rodeo and San Pablo; cover photograph labeled Creative Arts Center, Pittsburg High School. Public resized full scan retains archival ruler and markings; this is a directory-source illustration, not a photograph of the property. Scan 59 is a two-page spread, printed pages 98/99, Cozzo–Cumming, examined as a text-recognition quality sample.

## Independent OCR in progress

Ignored scratch .local/via-baja-aerial-work contains original 95.9 MB 177-page PDF and native half-resolution JPEG scans, not published output. The PDF images are only 1600px wide; enlarging them cannot recover original detail. Original scan 59 is 9344×6360; metadata supplies a 50% JPEG at 4672×3180. Download exact URLs from metadata rather than guessing IDs. Some bounded curl requests timed out; retry only failed/incomplete scans.

Local macOS Vision accurate English OCR runs on overlapping native JPEG tiles (1600×1400, stride 1000) via ocr-directory-tiles.swift, compiled executable and module cache in ignored scratch. Requires sandbox escalation for local model loading; no remote OCR service. Duplicated tile overlap means every candidate must be checked in its original page. The first PDF-rendering experiment produced a tiny image on a blank canvas and no usable OCR; whole-image Vision downsampled small type. Neither failed experiment is evidence of absence. Native tiled sample scan 59 yielded about 65,000 characters and legible directory text.

At the first publication of this source-coverage update, the full second OCR pass was still running. Public wording intentionally does not claim every original page has been visually searched.

## Follow-up original-page checks
1976 full transcription mixed Clark columns and a residence line. Downloaded metadata-listed scan68 (printed104–105), then used observed pagination to retrieve scan62 (printed92–93). Visually read original scan62 upper right page: Robert A Clark MD, residence1068ViaBaja, not1066. This is a neighbor, not a target-house resident. Scratch originals/crop retained under .local; no neighbor biography/contact data added to public pages. 1968scan41 printed62–63 visually confirms Banks1062; repeated isolatedViaBaja fragments belong to that same line across overlapping OCRtiles, not another candidate.

## Second OCR pass completed
December4,2026 approximately8:25AMPacific. All177nativeJPEGs validated (endmarkers and PIL.verify); both localVisionbatches completedsuccessfully. 177textsidecars,9,372,972characters, retainedignoredscratch. Searched normalizedliteral1066viabaja as tilesprocessed and postprocessed ViaBaja/nearbyconfusables; 12overlappingcontexts in6scans, savedsummary directory-1968-vision-search.json. No verified1066entry. Neighboraddresscontexts were1062,1070,1068,1057,1060,1055; duplicatesfromtiles. Thisdoesnotproveaddressabsentfromalloriginalpagesorhouseunoccupied. FailedCGPDF/fullimageexperimentsdonotcountasthiscompletedpass. PublicPeople/Sourcespasttenseupdatedwhenpasscompleted. SavedworkingSwiftOCRsourceinresearch/ocr_directory_tiles.swift; compilewithSwiftmodulecacheinside.local andrunlocalVisionwithsandboxmodelaccess.
