# 5572 Claremont Avenue, Oakland

## Scope and working rules

Research the present building, previous structures on the parcel, the land, and historically documented people. No historical cutoff requested. Started December 3, 2026. Follow the property AGENTS.md. Do not identify present-day residents from people-search sites. Keep neighborhood history distinct from parcel-specific evidence.

## Verified sources, December 3, 2026

### County parcel identification

Alameda County Parcel Boundaries public FeatureServer, layer 0:
https://services5.arcgis.com/ROBnTHSNjoZ2Wm1P/arcgis/rest/services/Parcels/FeatureServer/0

Queried exact street number 5572 and SitusStreetName LIKE 'CLAREMONT%'. Returned one feature, APN `14-1258-57`, SitusAddress `5572 CLAREMONT AVE OAKLAND 94618`, BOOK 14, PAGE 1258, PARCEL 57. Geometry saved in `sources/county-parcel.json`. Approximate parcel center -122.256266, 37.844050. Public diagram `assets/parcel-2026.svg` uses this geometry, approximately corrected for longitude scale; no historical building footprint or surveyed boundary claim.

### House date and style: later source, not original permit

2026 real estate listing, MLS 41150936:
https://www.coldwellbankerhomes.com/ca/oakland/5572-claremont-ave/pid_74266284/

Lists 1916 construction year, Bungalow/Craftsman, two stories, stucco exterior, property ID 14125857. Redfin and Compass repeat the year; these are likely syndicated, not independent historical verification. Published with explicit attribution to the later listing. Do not treat 1916 as a permit-confirmed date, or infer builder, architect, original footprint, or first occupancy.

### October 1943: Dave L. Gill

Alameda County Library, Fremont Local History Collection; Pacific Telephone and Telegraph Company, Oakland, Alameda, Berkeley, and San Leandro Telephone Directory, October 1943, page 131.
https://cdm17390.contentdm.oclc.org/digital/collection/p17390coll2/id/1971
Compound item https://cdm17390.contentdm.oclc.org/digital/collection/p17390coll2/id/2039

Verified the catalog title, publisher, October 1943 date in object description, and page 131 using the browser. Page is item 33 of the compound PDF containing pp.99–198. Fourth column reads `Gill Dave L r 5572 Claremont Av`. Scan confirms PI edmt-7637-W (OCR differs). Avoid further claims about property ownership, family relationships, employment, or residence duration from this entry alone.

Observed IIIF image:
https://cdm17390.contentdm.oclc.org/iiif/2/p17390coll2:2039/full/730,/0/default.jpg?page=33
Downloaded a 2400px derivative to /private/tmp/claremont-directory-1943-large.jpg; cropped the fourth-column top to `assets/gill-directory-1943.jpg`. `assets/directory-1943-page131.jpg` retains the full 730px page. Both visually inspected. Original compound PDF and metadata direct downloads returned 403; browser worked. Browser pageAssets bundle stalled for over 30 minutes and lost its session; do not use that export path again for this archive. Direct IIIF curl worked.

### Indigenous land context

Sogorea Te' Land Trust, Lisjan (Ohlone) History & Territory:
https://sogoreate-landtrust.org/lisjan-history-and-territory/

Indigenous-led primary account of Lisjan relationships with the East Bay homeland, colonization, survival, and contemporary stewardship. Supports regional context, not a village, burial, archaeological feature, or specific past use at this parcel. No such parcel-specific claims published.

### Watershed

Alameda County Flood Control & Water Conservation District:
https://acfloodcontrol.org/resources/explore-watersheds/temescal-creek-watershed/
https://acfloodcontrol.org/wp-content/uploads/temescal_creek.pdf

PDF map credits Fugro Consultants, Inc., 2014 for Alameda County Clean Water Program. It shows Claremont Avenue, College Avenue, Lake Temescal, open creeks, culverts and storm drains. Preserved in `sources/temescal-creek-2014.pdf`; rendered and visually checked as `assets/temescal-watershed-2014.png`. This is a modern context map, not a reconstruction of pre-development drainage or proof that a creek crossed this parcel.

## Open research priorities

1. Original building permit, approximately 1915–1917; original owner, builder and architect. City guide: https://www.oaklandca.gov/Planning-Building/Historic-Preservation/Researching-Building-Histories . Permits roughly 1910s–1990 may require city microfiche kiosk. Do not contact people or offices without user authorization to send a message.
2. Oakland Sanborn maps, especially 1912 and later revisions, to check buildings before and after 1916, outbuildings, materials, stories, setbacks and street renumbering. LOC API search returned 403. Oakland History Center and library collections remain routes. Confirm exact sheet using cross streets and modern parcel coordinates; do not assume all Claremont subdivisions are the same tract.
3. Reported subdivision `CLAREMONT OAKS`, part of lot 12, map book 14 page 26: lead from CountyOffice property aggregator https://www.countyoffice.org/property-record-5572-claremont-ave-oakland-ca-94618-4e3/ . NOT yet verified from recorded map; do not publish as settled. Neighboring 5538 and 5554 listing records repeat subdivision. Distinguish subdivision map book 14 p26 from assessor book 14 page1258.
4. Historical city directories around 1916–1943 and after, starting with Gill and exact address; census matches need name/address corroboration. Address renumbering in 1911–12 may matter for older structures.
5. Deeds and assessment block books: establish earlier lot and rancho chain rather than assume a Peralta family owner for the parcel. Compare annual improvement values for predecessor buildings.
6. Historic aerials and USGS terrain/lidar for street grades, creek context and earlier roads. User prefers dated, attributed screenshots with corroborated interpretations. No lidar claims yet.
7. Nearby historic buildings only when geographically relevant and supported; distinguish their history from this house.

## History narrative review and validation — first edition

Reviewed root and property instructions plus `.agents/skills/history-narrative-review/SKILL.md`. Read all three entries and captions in display order: attributed 1916 house date; October 1943 Gill listing; 2014 watershed map. Revised the first opening to describe the house plainly; the second carries forward the house address; the third carries forward Claremont Avenue from Gill's entry. Dates distinguish document/image dates from the earlier construction-year claim. Every entry has an image and nearby citations. Anchors `house-1916`, `gill-1943`, `watershed-2014` are stable.

Built with shared builder and checked all seven rendered HTML pages (six main pages plus 404), unique IDs, all local links, anchors, asset presence, and image presence in all three entries. Source files and research excluded from static output. Read all six page sources before publication.

## Releases

- December 3, 2026, before 11:42 AM Pacific: First reviewed static edition uploaded via Cloudflare dashboard to dedicated Direct Upload project `5572-claremont-history`. Dashboard explicitly reported success. Live homepage and `/history#gill-1943` verified in browser; archive date navigation and bookmark worked, hero and parcel/Gill images loaded. All six live pages and the three representative images returned HTTP 200 using curl. Python urllib requests returned 403; curl and Chrome work. Watershed image was initially lazy-unloaded below viewport, then independently verified via HTTP. Production URL: https://5572-claremont-history.pages.dev/ . First release was delayed by stalled archival image export; the requested 30-minute cadence was not met during setup.

## Recurring publication

Codex thread heartbeat `research-and-publish-5572-claremont` is ACTIVE with 30-minute recurrence. A schedule is not proof of a completed upload. Log actual verified releases. Do not claim an exact 30-minute SLA: local scheduler, source and upload delays can affect timing.

Cloudflare browser session is authenticated. Wrangler is installed at `/private/tmp/woodcrest-wrangler-check.L3vcUm/node_modules/wrangler/bin/wrangler.js` but initially had no authentication. Narrow OAuth scope attempted: account:read, user:read, pages:write (offline_access added automatically). Persistent access requires user confirmation in browser policy. Asked via async input after first live release; awaiting response. No OAuth Authorize button clicked, no API token created. Direct Upload through existing dashboard session works as fallback.

- December 3, 2026, 11:43 AM Pacific: created GitHub environment `5572-claremont-production` with custom deployment branch policy `main` and account ID variable. Pages token remains pending authorization.

## Continuation notes — later in the initial research session

- First edition committed as `98fc4ae`, backed up to `origin/codex/5572-claremont-history`, draft PR https://github.com/jj-schultz/hill-street-history/pull/68 . Local checkout remains on main with this commit ahead of origin/main. Preserve unrelated DeSoto and Hill Street research edits. Do not push the workflow to main until the publishing credential is available and the full History review remains current.
- Live desktop and 390px viewport checked in Chrome: no horizontal overflow, image readable; restored browser viewport afterward.
- Library of Congress JSON works with curl (Python urllib returned 403). Sanborn collection catalog saved in `/private/tmp/claremont-sanborn-index.json`, volume 3 item metadata in `/private/tmp/claremont-sanborn-1911-v3.json`. Selected item https://www.loc.gov/item/sanborn00727_007/ is volume 3, 1911. Title and three index pages downloaded and inspected. Claremont Avenue street index uses old low street numbers; sheets 294 and 295 cover old 195–299 and 200–299 respectively, with sheet 276 covering part farther north. Modern exact address must be correlated using Forest/Hudson streets and county geometry; do not interpret old street numbers as current numbers. Key index confirms this is north Oakland and Emeryville, not volume 4/5 in eastern Oakland.
- Candidate sheets are being downloaded to `/private/tmp/claremont-1911-sheet0276.jpg`, `...0294.jpg`, `...0295.jpg` for comparison. Original URLs in volume metadata; no claims from them published yet. A first download script accidentally reused a temporary filename, corrected immediately; ignore `/private/tmp/25.jpg`.
- Wrangler OAuth expired without authorization. User's persistent-access question remains pending; do not click Authorize without their confirmation. Browser Direct Upload remains a working fallback.

### Second edition History review

Inspected sheet 295 in full and matched Claremont, Forest, Hudson and Miles with current county parcel context (nearby public address/geometry query saved in sources/county-neighborhood-parcels.json). Published only block-level observations: creek bend, Forest Street houses, large dwelling, outbuildings, windmill, Key Route station label. No predecessor structure, owner, or exact historic parcel position asserted. Sanborn volume metadata confirms 1911; image49 is sheet295. Original image source: https://tile.loc.gov/image-services/iiif/service:gmd:gmd436m:g4364m:g4364om:g4364om_g00727191103:00727_03_1911-0295/full/pct:25/0/default.jpg . First viewed from the LOC image resource, downloaded with curl and visually inspected. Public asset sanborn-1911-sheet295.jpg.

Read all four History entries and captions in order. The new 1911 scene introduces Claremont Avenue; 1916 opening now carries that street into the later house. Gill entry carries the address, and 2014 carries the street from Gill's entry into the watershed map. Verified chronology, source links, dates, north arrow caption and all stable bookmarks after rebuilding. All local links and assets pass; all four History entries have an image. Second publication completed: dashboard reported Success, live History has four entries, and the Sanborn image loaded at its stable bookmark.

- Second edition verified at December 3, 2026, 11:49 AM Pacific: production Direct Upload succeeded, `/history#sanborn-1911` shows all four entries and the 1911 scan loads. Published within approximately ten minutes of the first edition.
