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

## Open research priorities — updated December 3, 2026

1. Original permit is now found: January 17, 1917, C. J. Pfrang owner/builder; the architect field is blank. Later city records give completion February 6, 1917. Further work should seek an independently documented architect rather than repeat the original permit search or promote the listing’s 1916 year.
2. Earlier structures: compare 1911/1950 Sanborn sheets with the 1915 plat and modern county parcel. The surrounding block is matched, but no exact predecessor footprint at 5572 is established. Avoid calling the larger interior dwelling a former house on this parcel.
3. Actual deed Liber 2372, page 285, September 27, 1915: not yet examined. The plat reference and grantor/grantees are verified. Private copy-request draft exists, unsent. County pre-1969 records need mail/in-person copies; do not contact an office or send payment without authorization.
4. People: census/address corroboration for the Olson entries (Frank W. 1918; Fred W. 1921; Ralph A. and Reynold 1930), and Dave L. Gill in 1943. Preserve name differences and avoid unsupported family links, continuous occupancy, or ownership claims. Research dated biographies of the land-record signers and surveyor only after identity corroboration.
5. Historical aerials: the May 14, 1965 frame now has a manually aligned, explicitly approximate county lot outline and two independent street checks. The 1931 frame is retained privately because coverage of the property is unconfirmed; a flight index centerpoint is not a footprint. Find and register an earlier demonstrably covering frame. Do not revive rejected automated fits.
6. Terrain/lidar and earlier roads: a dated USGS 3DEP crop and reproducible red-parcel hillshade are now published. Continue corroborating any earlier-road/creek interpretations with historical sources; the modern DEM is not a reconstruction. The 2014 watershed map has an approximate outline and does not prove a creek crossed the modern parcel.
7. Nearby historic buildings and transport: original BART1973 opening announcement, Rockridge program and post-opening confirmation are now verified/published. The new Rockridge News archive serves its real2016PDF; attributed Hudson construction recollection is published. Continue researching the earlier Key Route station, relevant schools/buildings, and independently corroborated freeway completion dates. Keep neighborhood records distinct from this house’s building history.
8. Publishing: Direct Upload works. Complete dedicated main-trigger CI when the pending persistent-access authorization is resolved. Do not use another property’s token/environment. Maintain reviewed uploads within 30 minutes while active, and record actual verification times honestly.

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


## December 3, 2026 — county subdivision and later building records

### Official assessor map

Searched the county's Property Assessment Information application by APN 14-1258-57. It returned 5572 CLAREMONT AVE and map file `BK014/0141258.00.PDF` at https://assessormaps.acgov.org/BK014/0141258.00.PDF . Downloaded as `sources/assessor-map-14-1258.pdf`, rendered and visually inspected. Header lists Claremont Oaks, book 14 page 26. Parcel 57 is shown at address 5572, within part of original lot 12. The original lot 12 runs about 119 feet deep; the modern parcel occupies only part of it. Do not treat the whole original lot as the current parcel. The map contains revisions and later freeway changes; do not give it a historic 1915 date. Its use is assessment, not legal boundary adjudication.

### County Surveyor spatial index and original map retrieval

Official map application: https://gap.acgov.org/surveyordocsearch/ . Public webmap item `d04dfa315f314696a08f700c6f8c2b50` points to https://services5.arcgis.com/ROBnTHSNjoZ2Wm1P/arcgis/rest/services/Surveyor_Map_Docs/FeatureServer/0 . Query at -122.256266,37.844050 returned Claremont Oaks, 1915, book14/page26, plus Vernon Park (1868), Rancho maps (1857/1871), and a 2003 survey. Saved results in `sources/county-survey-maps.json`.

The GIS feature's UniqueId `6A2E3703-5A2C-4655-B6DE-B2211ED69775` no longer matched the downloadable document system. Its DL link returned a search-form HTML page, not an image. Do not use that old UniqueId to cite the original drawings.

The current document catalog at https://gap.acgov.org/Surveyor_Doc_Search/?documentid=Claremont%20Oaks returned two Original Map sheets (01 and02), book14/page26. Observed current identifiers and downloaded directly with curl:
- Sheet1: https://gap.acgov.org/Surveyor_Doc_Search/?DL=943370AE-6382-C862-8577-6FED24500000
- Sheet2: https://gap.acgov.org/Surveyor_Doc_Search/?DL=9B643F1E-1F4D-C5A5-8485-6FED25100000

Both are TIFF files, 7656x5100, 300dpi, retained as `sources/claremont-oaks-1915-sheet1.tif` and `...sheet2.tif`. Rendered with sharp and inspected in full and at native detail. Public PNGs are faithful reductions/crops, with no reconstructed labels. Browser waitForEvent('download') stalled about 27 minutes despite a short requested timeout and lost its session. Avoid browser download events and pageAssets exports entirely for this research; get visible document IDs/URLs, then use bounded curl downloads. This stall caused another missed 30-minute publishing interval; do not report the cadence as satisfied.

### What the original drawings establish

Sheet1 title: CLAREMONT OAKS, Oakland California, October1915, E.C.Prather C.E. Survey certification signed November1,1915. Numbered lots1–37 and lettered LotA; lot12 at northern end of Claremont Avenue row, adjoining Oak Lawn boundary. Temescal Creek drawn across tract. Sheet1 note states the tract was conveyed by Addie A.Hatch to R.Kirkpatrick-Howat, Chas.M.Carlos and P.O.Boyd under deed dated September27,1915, recorded in liber2372 of deeds at page285. It locates the tract in part of blockQ of Vernon Park, map filed November12,1868. Deed itself has NOT yet been inspected; published attribution is to the contemporary map's record of it.

Sheet2 identifies P.O.Boyd, Chas.M.Carlos and R.Kirkpatrick-Howat as owners consenting to subdivision and dedication. City clerk certificate, signed L.W.Cummings/by deputy, states city council approval November8,1915. Separate recorder stamp reads Nov9,1915. Do not conflate October drawing, November1 survey certification, November8 council approval, and November9 filing dates. Landowner names are not assertions of occupancy in the later house. No biographies or expanded initials yet.

### Sanborn house record, revised through October1950

LOC item https://www.loc.gov/item/sanborn00727_017/ gives `1911 - Oct1950 Vol.3`; image51 is sheet295. Metadata saved in `sources/loc-sanborn-1950-v3.json`. Full 2400px sheet retained temporarily at `/private/tmp/claremont-sanborn-1950-sheet295.jpg`. Full image URL: https://tile.loc.gov/image-services/iiif/service:gmd:gmd436m:g4364m:g4364om:g4364om_g00727195003:00727_03_1950-0295/full/2400,/0/default.jpg . Public `assets/sanborn-1950-house.jpg` is a direct IIIF crop of region pct:44,12,18,16 at width1000. Verified 5572 label, main 2-story D (with 1-story portions), rear 1-story A, neighboring5578 marked4apartments. Symbol meanings corroborated with University of Virginia map-library guide https://fisher.lib.virginia.edu/collections/maps/sanborn/web/details.html . The snapshot establishes mapped structures by the revision date, not their construction or later alteration dates. Do not infer the current rear dwelling conversion date from this garage image.

### Third-edition review and release

Read all five History entries and captions in order after adding the October1950 map. Gill's1943 address carries into the1950 record; Temescal Creek carries from1950 into the2014 watershed map. Rebuilt, retained all existing anchors, checked all six pages and illustrated entry counts. Only reviewed dist/ uploaded. Cloudflare dashboard reported Success around12:25PM Pacific; live browser refresh showed five entries and loaded the new Sanborn image (natural width1000) at the house-map-1950 anchor. Source download stall delayed this release beyond30minutes after the11:49AM edition.

### Fourth-edition narrative review

Added September27,1915 conveyance and November9,1915 subdivision entries using the two original map sheets. Read the full seven-entry History page and all captions in sequence. 1911 creekside block leads to the1915 land conveyance; named buyers carry into subdivision; lot12 carries into the attributed1916 house date; address then carries through1943 and1950; creek continues into2014. Caption dates distinguish drawing, survey, approval, filing, and later revisions. Checked names, deed citation and dates against enlarged original scans. All old bookmarks retained; each entry has at least one dated, sourced image. Final build and upload completed; verification recorded below.

### Next research priorities

- Obtain actual deed liber2372 page285 (September27,1915); trace Addie A.Hatch's earlier title and blockQ in1868 Vernon Park map.
- Research dated historical biographies of Hatch, Boyd, Carlos, Kirkpatrick-Howat, and surveyor E.C.Prather; do not expand initials until corroborated.
- Find original1916 building permit and first residents; Gill1943 is not the first occupant merely because it is the first resident record currently found.
- Match1911 parcel12 area precisely using1915 plat and current boundaries; no claim yet that any1911 structure stood on the later house footprint.


### Fourth-edition release verified December 3, 2026 at 12:30 PM Pacific

Cloudflare dashboard reported Success. Live History refreshed to seven entries; `#claremont-oaks-1915` resolves and displays the correct story. Browser verified all three subdivision PNGs loaded (natural widths1500,2400,1800). All six public pages and all four new images (including1950 house map) returned HTTP200. Reviewed whole History and all six pages before release; build and local link/anchor/chronology/image checks passed; private source files excluded. This edition follows the third edition by about five minutes. The earlier source-tool stall still means the requested uninterrupted30-minute cadence has not been achieved.

Research notes and source documents remain outside dist/. No new Cloudflare credential granted; CI setup still awaits the prior persistent-access confirmation. Continue using existing authenticated dashboard Direct Upload. Do not repeat the stalled browser download APIs. Download images/PDFs/TIFFs directly without asking, per updated root AGENTS.md.

### Vernon Park original map and fifth-edition review, December 3

Retrieved county catalog query `?documentid=Vernon%20Park`; one result, MiscellaneousMaps, VERNON PARK, book34/page640/sheet1, current document ID691440DA-5B07-C4F3-848A-7F6536100000. Direct bounded curl download saved `sources/vernon-park-map.tif` (10396x7250,400dpi). Catalog and map agree on deed book34/page640. Original drawing title dated April1868, street dedication November10, recorder note November12,1868. BlockQ is beside Telegraph Avenue above First Avenue and left of Forest Street on the scan; creek crosses it. The1915map explicitly locates ClaremontOaks in part of thisblock. No exact5572footprint inferred on1868map. Two signatories visible, EdwardMartin and a second initialed Sutton; no biographies published until corroborated.

Rendered original with sharp failOn:none because TIFF DocumentName metadata includes null-byte warnings; verified readable map, dedication, recording notes and title. Public JPEG is a faithful crop/reduction, without reconstructed labels. Full source remains outside dist/.

Ran full History narrative review on eight entries; first1868scene carries Forest/Hudson streets into1911, and all later joins remain coherent. Reread every paragraph and caption across all six source pages. Build, local links, uniqueIDs, chronology, eight illustrated events, old anchors and private-file exclusion checks passed. Prepared20public-file zip; dashboard upload in progress. Do not call this edition published until Success and live verification.

### Fifth-edition publication verified at 12:38 PM Pacific

Cloudflare Direct Upload showed20/20uploaded and Success. Reloaded live History, verified eightentries and new1860s navigation; `#vernon-park-1868` shows the new story and its image loaded at natural width2800. Published about8minutes after fourth edition. Prior missed intervals remain documented above. Existing CI credential confirmation remains pending; no expanded access granted.


### Directory research and sixth-edition review, December 3

Retrieved Internet Archive/Berkeley Public Library/California Revealed 1917 directory cb_000006 and1918directory cb_000007 metadata and searchable OCR.1917text lists ChasM.Carlos at250GrandAvenue; no independent identity link beyond same name/initials, unpublished.1917Hatch entry is AddieT, widowZepheniahJ, at3135EtonBerkeley; conflicts with AddieAin1915map so no identity claim.1917DavidLGill sales manager NationalBiscuitCo at3210West; not enough to equate with1943DaveLGill.1917FrankWOlson commissionmerchant at41163rd also remains an unconfirmed identity lead.

1918OCR has exact5572Claremont entry underOlson. Downloaded original page https://archive.org/download/cb_000007/page/n814.jpg and visually verified printed page853, heading1918, surnameOlson at top of rightcolumn, entryFrankW,salsn,r5572Claremontav. IApage_numbers.json has inaccurate printedpage mapping1861; use actual visible853. Searchtext/pageindexhOCR maps character4539200toindex814. Source full image saved sources/directory-1918-page853.jpg; publiccrop and1100pxfullpage faithful derivatives. Confirmed crop includes exact entry; caption explains ditto marks. No arrivaldate,ownershiporfirstoccupantclaim.

1925OCR partialdownload timedoutat2.8MB, resumed boundedcurlsuccessfully. No exact5572ClaremontmatchinOCR; this is not evidenceofvacancy. No biographies or contemporary resident names published from modern aggregators.

Full nine-entry History narrative review: retained all eight oldanchors;1916houseaddress carriesinto1918Olson;Olsonentry carriesinto1943Gill;remainingjoinsandcaptionsreread. Read all six builtpages. Caption credits primarydirectorypublisher,repositoryanddigitizationpartner; distinguishes visibleprinted853fromscanindex814. Build andlocalchecks passed; publicationverificationfollows.

### Sixth-edition release verified at 12:43 PM Pacific

Cloudflare reported22/22filesuploaded andSuccess. Refreshed live History; verified Olson1918story, nineentries, retainedbookmarks, andnewcrop loaded atnaturalwidth1110. Live screenshot showednewentry inexpected1910sposition. AllsixpublicroutesandbothnewimageURLsreturnedHTTP200. Publishedfive minutesafterpreviousedition. Earliercadencegapsremainnotedabove;CIcredentialsetupstillpending.


### Original building file discovered, December 3, 2026

City current guide links to online https://apps.oaklandca.gov/kiosk/microfiche.aspx -> Continue -> https://apps.oaklandca.gov/microfilm/ . Address search5572Claremont returned3records:11284118MICROFICHE,11284117CERTIFICATE-OCCUPANCY,3187980APN014125805700. BrowserclickdownloadreturnedERR_BLOCKED_BY_CLIENT, with no security warning or CAPTCHA. Retrieved same public service with boundedcurl:GETformcookie,parsehidden__OSVSTATEfields,POSTSearchAddress,parsecurrent__doPostBacklinks,POSTeachdownloadtarget. ReturnedattachmentTIFFs, notPDFs. Searchroworderdiffersbetweenrequests;deriveIDsfromtitle,notrowposition.

Saved sources/city-microfiche-11284118.tif,21pages,200dpi;city-occupancy-11284117.tif,1page;city-building-file-3187980.tif,notyetfullycompared. Renderedall21microfichepagesas1000pxJPEGspluscontactsheet;nativeimages1through4checked. Originalpermitfrontimage3(0based2),reverseimage2(0based1). BackfiledandissuedJAN171917,withFeb6andFeb28handlingstamps. FrontnamesC.J.Pfrangownerandbuilder,address5487ClaremontAv;architectblank. Addressonback5572Claremont,eastside,betweenForestandHudson,130ftSouthofForest. Do notpublishuncertainhandwrittenroomcount/cost/storycountuntilfurthercomparison.1917directoryOCRindependentlylistsPfrangChrisJcontractorbuilder5487Claremont,residence5468Locksley;retaininitialsonsiteuntildirectoryscanverification. EarlierhandwritingguessesYoung/Mooneywerewrong;notpublished.

OccupancycertificateJune111975,number29681UR,CityBuildingandHousingDepartment,5572Claremont,two-storysinglefamilydwelling. Originalpermit44671,buildingcompletion2/6/17(recordedretrospectivelyin1975).Sixhabitablerooms:living,dining,kitchenfirstfloor;3bedroomssecondfloor;toiletcompartmentfirst,bathsecond;nonhabitablecellarfurnaceroom;detached1cargarage.NoADUauthorizedinthis1975certificate.OwnerJamesHarrisnamedbutnotpublishedbiographyorownershipduration.

Findingchangesdateevidence:laterlistings1916contradictoriginalJanuary1917new-buildingpermitand1975retrospectiveFebruary1917completiondate.UpdatedhouseentrytoJanuary171917,preservedoldhouse-1916bookmark,andaddedpermit-1917anchor.Adjusted1911/1918joinsandhome/aboutfacts.Added1975certificateentry,thenrewrote2014openingtocarryforwardcertificatehouse. TenillustratedHistoryentriesreviewedfully,includingallcaptions,drawing/revision/filing/completiondates.Readall6pagesandbuilt;publicationverificationfollows.

### Seventh-edition release verified at 12:48 PM Pacific

Dashboard showed25/25filesuploaded andSuccess. LiveHistory displayedtenentries,newJanuary171917dateandPfrangowner/builderstory,and1975certificateentry. Bothpermitimagesloadednaturalsize1600;occupancyimageloaded1400. Preservedhouse-1916bookmarkandaddedpermit-1917andoccupancy-1975. Fullnarrative/page/localbuildcheckscompletedbeforerelease. Publishedabout5minutesaftersixthedition. OriginalcityTIFFsandworkingmaterialexcludedfrompublicoutput. CIcredentialsstillpending;researchcontinueswithoutnewsecuritygrant.


### Building-file review and Pfrang identity, December 3, 2026

Reviewed all 21 images in city file 11284118, including readable full-size records and enlarged application details. The file contains:

- Images 1–3: microfiche cover and 1917 new-house application, front and reverse.
- Images 4–5: 1933 garage alteration application. Work description: extend front of garage four feet, install new doors, repair roof; garage at rear of lot. Reverse entered September 23, 1933. A final notation is present but its exact handwriting/date remains untranscribed; site describes proposed work without claiming a completion date. Owner’s surname is uncertain in this scan; do not publish an expanded name yet.
- Images 6–8: bathroom alteration/kitchen enlargement application, inspection notes, and sketch. January 27, 1975 issue stamp, final April 3, 1975. Sketch identifies non-bearing wall removal to enlarge kitchen. Earlier application number readings from thumbnail were unreliable; use native scan before quoting number.
- Images 9–10: garage repair card issued March 21, 1975, final April 3, 1975. Replace studs, cover walls with exterior plywood, new door, reroof. Do not infer an ADU conversion.
- Images 11–13: structural pest-control and repair permits issued September 23, 1974; reverse of structural repair card has final October 3, 1974. Distinct from April 1975 finals on other cards.
- Image 14: March 21, 1974 termite inspection report, historical condition only.
- Images 15–16: October 7, 1974 city survey, kitchen remodeling in progress and required repairs; report is not a present-day condition assessment.
- Image 17: September 30, 1974 city research summary references original permit 44671, January 17, 1917, C. J. Pfrang, $2,500, final February 6, 1917. This corroborates the 1975 certificate’s retrospective completion date. Newly checked here; no need to rely on vague 1917 handling stamps alone.
- Images 18–19: plumbing card and reverse, 1974–75 inspections with final April 16, 1975.
- Image 20: May 18, 1987 plumbing permit, PG&E as applicant/owner field, relocate gas meter; final June 1, 1987.
- Image 21: February 24, 1984 roofing permit, Eagle Roofing, proposed composition shingles over existing roofing and repair of wood shingles in front; $475. Not yet added as a separate public event.

The 1917 directory OCR and generated page-number metadata mislabeled the Pfrang page as 1018. Scan n1030 actually shows Parker at printed page1018, retained as research-only `directory-1917-leaf1030-parker.jpg`. The hOCR text/page index correctly points Pfrang to leaf1060. Downloaded and visually checked n1060: printed page1048, heading1917, `Pfrang Chris J contr bldr 5487 Claremont av r 5468 Locksley av`. Saved original as `directory-1917-leaf1060-pfrang.jpg`; public crop verified. This matches the permit’s initials, surname, profession, and business address. Published Chris J.; did not expand Chris to Christof or invent family relationships among neighboring Pfrang entries. Attempt to retrieve a 1913 directory PDF from sfgenealogy returned403; no file or claim derived from that attempt.

Eighth-edition narrative review: read every paragraph and caption across all twelve History entries, then all six site pages. Added1933garage after1918; garage application now carries into1943Gill. Added1974–75repair entry after1950map, and revised1975certificate opening to pick up those repair files. Checked application versus completion wording, stamp dates, scan numbers, directory printed page, and stable anchors. Source TIFFs remain outside public output. Build/link/image/chronology checks and release verification follow.

### Eighth-edition release verified December 3 at 12:52 PM Pacific

Cloudflare reported 30/30 files uploaded and Success. Live History has twelve entries, a new 1930s decade link, and working garage-1933 and repairs-1974 bookmarks. Both garage images and both repair images loaded at natural width1600. Read the live new stories and checked their distinct 1933,1974,and1975 dates. All earlier anchors retained. This follows the12:48edition by about four minutes; earlier cadence failures remain documented.

### Earlier rancho map, December 3, 2026

Downloaded the county catalog result `Map Of The Ranchos`, book17/page12/sheet01, current ID CC7D2BA1-D479-4AE0-8189-38FA00C051FB. Direct TIFF download succeeded within the bounded request. Saved `sources/map-of-the-ranchos-17-12.tif` (7218x5274,300dpi,onepage). The map title is Map of the Ranchos of Vincente & Domingo Peralta, containing16970.68acres, surveyed by JuliusKellersberger. Read full map and native details of filing/certification and Temescal area. January21,1857 filing note; June22,1870 B.J.Marston certification of a transcript. County Public Works warning stamp says office information/calculations may have been added. Later annotations visible. GIS index Year1900 is not the original map filing date; do not date this map solely from that field.

Public derivatives: full2400px `peralta-ranchos-1857.jpg`; Temescal detail1800px `peralta-temescal-1857.jpg`. Both preserve original lines and labels. No guessed house pin or parcel overlay. Broad numbered plots and VicentePeraltaReserve atTemescalCreek are visible. Modern house parcel has not been precisely matched on this map; publish as regional landscape context only. The county spatial-index intersection is not sufficient proof of an exact historic plot.

The 1871 `PART OF RANCHO SAN ANTONIO` catalog result is WashingtonTownship, bookB/page50, descriptionLot38/T1S/R4W etc. That catalog geography does not establish a connection to this Oakland parcel. Do not use the earlier broad spatial-index hit as proof it belongs in this title chain. Not downloaded or published.

Read City of Emeryville’s official Spanish/Mexican-era history:1820Peraltagrant,1842division,NorthOaklandinVicente’sportion. Added brief attributed context on Land&place. OaklandPublicLibrary Peralta collection guide identifies original land documents and translations (OHC MSS PERALTA,11folders); useful future route for title research. Calisphere1858map page returned a JavaScript/robot-verification message in web tool; no bypass attempted and no claims taken from unseen map. OPL guide and Emeryville pages are context, not the September1915deed itself.

Ninth-edition full narrative review: all thirteen History entries and captions read in display order. New1857regionalmap opens the archive;1868opening carries the map/creek into letteredblocks. All later joins retained and reread. Distinguished original filing1857,certifiedtranscript1870,laterworkingannotations,andmodernparcel scope. Read all six sitepages, built, checked links/IDs/chronology/images/private-source exclusion. Release verification follows.


### Ninth-edition publication verified December 03, 2026 at 12:56 PM Pacific

Cloudflare showed32/32filesuploaded andSuccess. Refreshed liveHistory tothirteenentries; peralta-map-1857 story andbothimagesloaded(naturalwidths2400and1800). Readthelivecaptionanddistinct1857/1870dates. Existingbookmarksretained. This follows the12:52edition within30minutes. Publicoutputcontains32reviewedfiles; originalTIFFexcluded.

Comparedcityfile3187980with11284118:bothSHA256 2bdd873155aa207e529809680b344d8183267c715960cf73f73793c25916f868,2598063bytes. Theyareduplicate21pageTIFFs,notindependentbuildingfiles.


### Directory comparison and deed-copy route, December 3, 2026

Archive.org cb_000008 is Polk’s 1921 Oakland directory (Berkeley Public Library / California Revealed). Downloaded and visually read leaf777, printed page815: under OLSON, “Fred W salsn h 5572 Claremont.” This is Fred, not Frank as printed in the 1918 directory. Same surname, middle initial, occupation, and address are not sufficient to merge identities. Published both verbatim names with the uncertainty explicit. Public full-page derivative and crop reviewed against original; no invented biography or continuous-residence claim.

1933 volume polksoaklandcali1933rlpo has misleading metadata date1928 but volume1933. Downloaded leaves563 and562. hOCR page-index offset is one: n562 is printed581 and contains address5572Claremont; n563 is printed582. The first column’s left edge is clipped in the source scan, including the first part of the relevant given name. It reads only a trailing “…k W h5572 Claremont av”; insufficient to publish a full name. Kept as a research lead. Do not use OCR expansion as original-image verification.

County official records instructions state pre-1969 records are not searchable online; 1853–1968 copy requests are mail/in-person. https://www.alamedacountyca.gov/auditor/clerk/opr/opr.htm . Prepared DEED_COPY_REQUEST_DRAFT.txt for Liber2372/page285, September27,1915, based on the plat reference. Draft is private, not sent; no payment or external message. Actual deed still unexamined.

Tenth-edition narrative review: read all fourteen events and captions in sequence, including new1921 event and both joins. The1918 Olson listing carries into1921’s surname/name discrepancy; garage1933 now picks up the1921 address. Existing transitions, chronological dates, all prior anchors, source scopes, and image captions retained. Read all six source pages. Build and output checks follow.

### Tenth-edition publication verified December 3, 2026 at 1:03 PM Pacific

Cloudflare showed 34/34 files uploaded and Success. Refreshed the live History page and read the new olson-1921 story: fourteen entries and the 600px directory crop loaded successfully. Both printed first names and the unresolved identity question appear publicly. Build validated seven output HTML files (six content pages plus404), local links, unique IDs, chronological dates, illustrated entries, and private-source exclusion. This edition follows the12:56PM release within30minutes.


### 1930 directory and block comparison, December 3, 2026

Downloaded public metadata and hOCR text/page index for Internet Archive polksoaklandcali1930rlpo (San Francisco Public Library). Catalog general date1928 is not this volume’s year. Visually read original title leaf10: VOL.1930, copyright1930, printed page5. Original address page leaf1053 is printed1050, with OLSON heading above right column: “Ralph A slsmn h5572 Claremont av” and “Reynold clk r5572 Claremont av.” Intervening RalphA(FredaC)and RalphR(LouiseW)entries have other addresses and must not be combined with5572. No family relationship or identification with1918FrankW/1921FredW established. hOCR index1054 points one leaf too far; leaf1054 is printed1051, retained privately. Published full-page derivative and reviewed crop with explicit caption. Title page linked as source, not a separate historical event.

Downloaded full Sanborn1950sheet295 at2400px from LOC IIIF; visually compared with1911sheet295. Both show Forest/Hudson/Claremont/Miles block and Temescal Creek. 1911 interior has large dwelling nearHudson, shed, windmill and outbuildings; much Claremont frontage has no footprint drawn.1950revision shows ArborAvenue and smaller residential lots. Added two approved block excerpts to Land&place with dates, credit and limits. Did not place modern parcel pin on1911 or claim a demolished predecessor on exact5572 footprint. No claims from unrelated web results for ClaremontCalifornia or AddieHatch namesakes.

Eleventh-edition full narrative review: read all fifteen History events and all captions in chronological order.1918→1921 keeps conflicting given names;1921→1930 carries surname/address into two independently dated entries;1930→1933 carries the address into garage application. Read every remaining join and all six content pages, checking source/date distinctions and stable anchors. Build/output verification and live publication recorded below.

### Eleventh-edition publication verified December 3, 2026 at 1:07 PM Pacific

Cloudflare showed38/38files uploaded andSuccess. Refreshed liveHistory to15entries, read olson-1930, verified directorycrop naturalwidth590. LiveLand&place has newblock-comparison section;1911and1950images loaded naturalwidths760and1000 afterscrolling. All previous Historyanchors retained. Build/link/chronology/image/private-exclusion checks passed beforeupload. Within30minutes of1:03PMedition.


### Modern exterior photograph checked, December 3, 2026

Read current Coldwell Banker listing in Chrome (MLS41150936), separately from the web search tool’s stale October cached version. Current listing shows closed November4,2026; no ownership identity inferred or published. Current single exterior photo resolved visibly to https://m.cbhomes.com/p/309/41150936/CE59E20Bd91848A/pdl23tp.webp ,951x634. Downloaded and visually inspected: entrance pier reads5572, stucco exterior, front porch and upper front-facing gable. Image watermark ©2026bridgeMLS. Exact capture date and possible marketing image processing are not established; not a historical photograph or proof of original finishes. Listing’s MLS usage notice limits its supplied information to personal property-search use. Retained image privately as research reference; public homepage not changed to reproduce it. Earlier cached thumbnails from path308/41150936/ABC39f3eb5ae4AE are402x268and308x205, also retained privately with honest filenames. Sourcepage https://www.coldwellbankerhomes.com/ca/oakland/5572-claremont-ave/pid_74266284/ . No agent contact or rights request sent. A clearly reusable exterior view remains a future presentation improvement.


### UCSB aerial frames and date checks, December 3, 2026

Followed UCSB’s official air-photo finding guide to FrameFinder. Its public config identifies map item0fe449f9e40b48e591e3f99bc42d7f35 and AirPhotoCenterpoints layer https://services1.arcgis.com/4TXrdeWh0RyCqPgB/arcgis/rest/services/All_Flights_Merge/FeatureServer/0 . Queried within1500meters of-122.256266,37.844050;11centerpoints returned. Saved complete query response in sources/ucsb-aerial-centerpoints.json. Points indicate frame centers, not rectified footprints or exact parcel coverage.

C_1820 frameZ-1: index BeginDate1931-10-12, scale9600. Download URL https://mil.library.ucsb.edu/ap_images/c-1820/c-1820_z-1.tif . Original362906836bytes exceeds routine Git file limits, retained in ignored .local/5572-claremont-source-assets/aerial-1931-c1820-z1.tif, SHA256 9fd968a83fe2463d5ccfe99f82a790edfe37deb796a338a1fadec073a92af063. Original8984x6732,600dpi. Sharp failed due TIFF directory memory allocation; native sips decoded successfully. Full-resolution JPEG derivative preserved under research/sources;1800px public reduction preserves border and identification label. Visually reviewed full frame. Flight record dates October11–15,1931, FairchildAerialSurveys for StateofCalifornia, coversBerkeleytoOakland andnortheasternSanFrancisco; acquiredWhittierCollegeJan2013, nitrate negatives scannedApril2015. Copyright catalogunknown. Saved official flight HTML. Publiccaption uses October1931, not guessed exact exposureday.

CAS_65_130 frame6-191: index BeginDate1965-05-02 is a flight-index date, not the frame’s printed date. Original TIFF5617x5599,600dpi, saved research/sources/aerial-1965-cas65130-6191.tif. Original uppermargin reads5-14-65; embedded IPTC also05-14-65. Publiccaption May14,1965. Official flight record beginMay1,endJune30,CartwrightAerialSurveys for CaliforniaDivisionofHighways, acquiredCaliforniaStateLibrary; copyrightCartwright. Public1600px reduced fullframe with credit and originaldownloadlink; no pixel alterations or invented annotations.

Compared the aerials with present-day Esri WorldStreetMap/WorldImagery exports privately. Individual streets/parcel have NOT been reliably registered. No public house marker, precise footprint, creek-crossing, demolition date, or freeway-path claim derived from these aerials. Published only wider-area survey views and catalog provenance on Land&place. Native images visibly contain dense residential streets, trees, rooflines and open grounds. Terrain/lidar still needs an independent source; no lidar claim made.

RockridgeNews March2016 oldPDF URL now redirects to Squarespace HTML. Renamed downloaded response rockridge-news-old-url-redirect.html instead of retaining a misleading.pdf extension. PDF parser failed because it was HTML; no originalPDF content was seen. Search excerpts mention1969freeway completion but not independently verified or published. Future useful lead: Rockridge station opening1973, BART original1973newsrelease PDF.

Twelfth-edition narrative review: read all fifteen unchanged History events and captions in display order, each connection and stablebookmark retained. Read all six content pages including new aerial captions. Dates distinguish original photograph, flight range,indexdate and scanning. No new History event inferred merely from survey metadata. Build/output checks follow.

### Twelfth-edition publication verified December 3, 2026 at 1:17 PM Pacific

Cloudflare reported40/40files uploaded andSuccess. Refreshed liveLand&place: Historic aerial surveys heading present;1931image loaded naturalwidth1800and1965image1600 afterscrolling. Captions distinguish October1931flight range, April2015scan, and May14,1965frame date. Publicoutputexcludes rawTIFFs, large sourceJPEG, catalogHTML and research. Full15eventnarrative/page/build/link/bookmark/imagechecks completed beforeupload. Within30minutes of1:07PMedition.


### Lidar-derived terrain and new outline rule, December 3, 2026

USGS dynamic elevation query/export calls timed out after bounded25seconds; no rendered image or catalog result derived from them. TNM API1m product query at parcel succeeded; sources/usgs-1m-product-query.json identifies tile USGS_1M_10_x56y419_CA_AlamedaCounty_2021_B21, publicationAugust10,2022, sourceID62f5dedad34eacf53973ab78. Vendor metadata points specifically to CA_AlamedaCo_2_2021 (western Alameda upgrade). Official vendor XML identifies AlamedaCountyLidar2019Upgrade, datesJuly2,2019–July2,2021, publicationDecember22,2021, NV5Geospatial. Do not date the actual terrain solely from project name2021. Saved XML and8.8MB officialtechnicalreport; rendered report printedpage3projectextent, visually read.

Tile full download timed out at83,868,283bytes; ignored .local/.../usgs-alameda-x56y419.tif is incomplete, not a valid archived source. Rasterio HTTP ranges successfully retrieved only the complete2000x2000window aroundparcel into research/sources/usgs-claremont-dem-2km.tif,EPSG26910,1m cells, elevation27.6698–109.9481m acrosswindow. These are modern terrain values over the whole window, not a property survey. Saved rendering parameters, projected county polygon, and reproducible script. Preview uses315°azimuth/45°altitude, verticalexaggeration1, red actualcountyparceloutline, scale500m andgridnorth. No historiccreek orroadinterpretation made.

User required red lot/house outlines on every location map and explicitly requested AGENTS.md remember the rule. Root rule committed/pushed e13f1e7. New terrain preview complies; modern parcelSVG changed tored in source. Full existing-map retrofit is in progress; MAP_OUTLINES.md inventories supported tracings and unresolved registrations. None of this turn’s map drafts have been published yet.


### Thirteenth edition: red lot outlines, December 3, 2026 at 1:44 PM Pacific

Applieduser’sred-outlinepreference toeighthistorical-mapdisplayassetsplusmodernparceldiagramandnewUSGSlidar-derivedterrainview. Code-nativeSVGoverlaysembedunchangedoriginalraster; redpolygonsandlabeledenlargementsareseparatevectorgraphics. Sourceoriginalsretainedprivately. Didnotusegenerativeimagery or alterhistoricmapgeometry. Methods,measurements,andrejectedfitsdocumentedinMAP_OUTLINES.md andregistrationJSON.

FullHistorynarrativereview:readall15eventsandcaptions inchronologicalorder,includingalljoinsandstableanchors; onlymapcaptionschanged,with1857/1870/2026dateskeptdistinct. Readallsixsitepages. Verified15illustratedentries,7HTMLoutputs,8outlinedSVGswithparseableXMLandredpolygonstrokes,localassets/links/bookmarks/chronology,andprivate-sourceexclusion. Watershedcandidatefailedfinalvisualcheckandwasremovedbeforerelease;existingwideraerialsremainunregistered. Do notclaimtheentireoutlineauditcomplete.

Cloudflareverified41/41filesuploadedandSuccess. LiveHistoryhas15entries;1950imageusesoutlinedSVGandloadswidth1000;itscaptionexplainstheredlotlines. LiveLand&placehasTerrainbeneaththestreetsandnewterrainimage loadedwidth1600. Thisverifiedreleaseiswithin30minutesof1:17PMedition. Finalverificationtime:1:44 PM Pacific.

### Fourteenth edition: watershed lot outline, December 3, 2026 at 1:58 PM Pacific

Resolved the watershed overlay as an explicitly approximate orientation aid, not survey evidence. Isolated all7,238gray street-vector paths from the source PDF to avoid confusing gold drainage with streets. Rejected earlier shear/affine fits retained privately. Accepted a two-local-junction similarity model, checked its scale against the printed1000mbar and the lot's street/freeway topology; independent northern junctions show generalization/picking discrepancy, so no parcel-level accuracy is claimed. Saved final model/limits in sources/watershed-similarity-registration.json and MAP_OUTLINES.md. Native SVG embeds unchanged source PNG and adds red lot outline, leader and enlarged inset. Original retained privately. Both public captions explain approximate alignment and prohibit a creek-crossing inference.

History narrative review: read every one of15events and captions in display order, all adjacent transitions, dates and stable anchors. Only the2014image/caption changed; its opening still carries the house from the1975certificate. Read all six source pages. Build verified7HTMLoutputs, local links/fragments,15illustrated chronological entries,9parseable red-outlined SVGs,41public files and private-source exclusion. Corrected a verifier path-resolution bug for homepage slash before checks passed.

Cloudflare reported41/41files uploaded andSuccess. Refreshed liveHistory#watershed-2014, read the new caption, confirmed the outlinedSVG loaded at naturalwidth2000, and visually inspected the red outline/inset and source attribution. Verified release at1:58PM Pacific, within30minutes of1:44PM edition. Wider aerials remain under review; no precise aerial marker has been published.

Aerial alignment work this turn: identified candidate1965street junctions and downloaded four additional public geocoder intersection records. Manual similarity drafts are private exploratory views, not accepted registrations. A cropped RootSIFT/affine experiment returned only5inliers and a nonsensical rotation; rejected. The1931frame may not extend far enough south to include5572; this is a hypothesis requiring control-based footprint verification, not a published conclusion.

### Fifteenth edition: 1965 aerial orientation, December 3, 2026 at 2:04 PM Pacific

Identified three street junctions on original1965aerial and fitted a local affine transform from public geocoder coordinates in EPSG:26910. Three control picks: Claremont/College[866,642],Forest/Claremont[658,929],College/Chabot[867,775] in1600px review coordinates. Independent checks: Claremont/Chabot0.62px,College/Birch5.39px. These support approximate orientation only; no independent lot-level survey accuracy is established. County ring transformed into the public1600px derivative; original photograph pixels unchanged. Added red outline, leader and enlarged inset at lower right, preserving upper-margin date and frame identifiers. Saved all model/control/limit data in aerial-1965-manual-registration.json. Added dated1965History entry and revised1974opening to carry that immediately preceding record. Public captions explain uncertainty.

1931coverage remains unconfirmed. Removed its unregistered inline gallery image and retained it privately, rather than showing an unsupported property view or inventing an outline. The flight catalog is still linked and its October11–15,1931date range remains public as a research lead. Do not claim the property is outside the frame: that hypothesis is unverified. CroppedRootSIFT5inliers, mirrored4inliers, geographicallyguidedhomography8nominalincludingduplicate all rejected; metadata saved in map-registration/rejected. Continue finding/registering an earlier frame. This curation does not resolve1931coverage.

Full History narrative review: read all16entries and captions in display order, all joins and stable anchors.1950house/map→1965block photograph→1974repair files now carry the block/house into the next record. Remaining chronology and source/event-date distinctions checked. Read all six built content pages. Build/output verification passed:7HTMLpages,all local links/fragments,16illustrated chronological entries,10parseable red-outlined SVGs,40public files,private source exclusion. Inspected every public asset name: other document extracts are text records, not unoutlined location maps. ModernparcelSVG and lidarPNG also retain red county outlines. Current displayed-location inventory now complies;1931research is still open.

Cloudflare reported40/40uploaded andSuccess. Refreshed liveHistory, confirmed16entries, read aerial-1965and its caption, confirmed outlinedSVG naturalwidth1600, and visually inspected full photo/inset with upper margin unblocked. Initial culture navigation returned a cached previous edition; explicit reload showed no1931inline image, correct1965outlinedSVG, and the unconfirmed-coverage explanation. Scrolling loaded the updated aerial naturalwidth1600. Verified release2:04PM Pacific, within30minutes of1:58PM edition. Next publication due by2:34PM while active.

### Pfrang's earlier business record, December 3, 2026

Web search found a1913directory PDF on sfgenealogy with PFRANG CHRIS J and5487Claremont. Public PDF download again returned403; web PDF screenshot was inaccessible. Did not publish from OCR alone. Internet Archive advancedsearch identified polkhusteddirect00polk,1913,SanFranciscoPublicLibrary; metadata and OCR saved. hOCR searchtext gives the entry at character4041830, index740. Original image shortcuts advance the physical leaf number: /page/n741.jpg showed printed724(Phillips),n740 showed723(Phillips),n739 showed722with the actualPfrangentry. Retained all three privately with honest printed-page filenames; original1913heading and722visuallyread. The web-indexed PDF text had misread this printed page as723. Public caption uses722, not the misleading search label.

Original entry reads PFRANG CHRIS J, business at5487Claremontav oppositeHudson, description includes realestate/insurance/loans/investments and owner/builder offering ModernHomesonEasyPayments. It separately gives residence5459Shafter; the1917directory gives a later Locksley residence. Business address matches the1917new-housepermit and independently verified1917directory. No architect attribution or sale/finance terms for5572 are inferred. Cropped only the original entry, retained fullpage and provenanceJSON. Added1913History event plusPeople/About source detail.

LocalWiki PfrangBrothers page was readable via publiccurl despite webtool failure; saved privately as a lead. It expandsC.J. toChristopherJohn, while other search-indexed1935directory material saysChristofJ. Do not reconcile/expandChrisJ. or publish births, marriages, sibling relations or specific other commissions without original corroboration. LocalWiki cites OaklandTribuneJune9,1912/Havenscourt and several1928–1941home images, useful further leads; the newspapers.com1912clip was inaccessible through webtool this turn. No claimed family biography or architect identification was derived from these leads. Modern property-record aggregators returned by search were not used to identify residents. Rechecked cached1930OCR:5572Claremont appears withRalphA. andReynold only; no resolution of1918FrankW./1921FredW. from that search.

### Sixteenth-edition publication verified December 3, 2026 at 2:11 PM Pacific

Full History narrative review read all17events and captions, all adjacent joins and existingbookmarks.1911creeksideavenue→1913Pfrangbusiness→1915landconveyance now flows by the avenue and dated records; no causal relationship between Pfrang and the1915grantees inferred. Existing1917permit/date/architect limits preserved. Read all six built content pages. Build/outputcheckpassed7HTMLpages,17illustratedchronologicalevents,local links/fragments,10red-outlinedSVGs,42publicfiles,andprivate-sourceexclusion. All prior map outlines retained. Cropped directory image inspected for legibility and unchanged source wording.

Cloudflare reported42/42filesuploadedandSuccess. Refreshed liveHistory#pfrang-business-1913, counted17entries, read fullnewstory/caption, confirmedcropnaturalwidth1100andheight313, and visually inspected its placement between1911and1915. Verifiedrelease2:11PM Pacific,within30minutesof2:04PMedition. Next publication due by2:41PM while active.

### 1935 Olson record, December 3, 2026

Retrieved authoritative metadata for IA polksoaklandcali1935rlpo. General date field is1928, while volume is1935. Search queries filtering year/title1935 returned0 because volume year is separate from the general title/date; absence in that search is not absence of a volume. Saved metadata. Downloaded hOCR searchtext/index; one5572Claremont hit at character8383812,index659 underOLSON: FrankW r5572Claremontav. No occupation on that entry. Original page image visually checked, printed641, surname heading at top of middle column, full first nameFrankandinitialWandaddress readable. Added dated1935record without claiming same-personidentity or uninterruptedresidence since1918.1921FredWremainsasprinted andunresolved.

IA image shortcuts do not use raw physical leaf IDs consistently across books: n658 served physical0675,printed657(Paulson), retained privately. Direct zip/file image attempts returned404. Verified shortcut offset and fetched n642, which correctly shows printed641/Olson. Downloaded full135,095,752-byte public directory PDF successfully to ignored.local/5572-claremont-source-assets/directory-1935.pdf; parsed990pages, title atPDFpage5,OlsonatPDFpage643. Visually read original title: VOL1935 XLIII, copyright1935,R.L.Polk&Co. Retained rendered title source and public faithful derivative. This verifies edition independently of misleading general1928metadata. Public crop includesOLSONheading and neighboringentries; original fullpage and provenanceJSONretained. No inference from adjacent Fredat1329thStreet to the1921FredW.

Library ContentDM2039metadata call returned403; search snippets repeatDaveLGilladdress but do not establish a new publicationdate. Did not publish a second Gill record from that snippet. Modern people-search/phone aggregators returned in search were not used.

### Seventeenth-edition publication verified December 3, 2026 at 2:18 PM Pacific

Read all18Historyevents andcaptions,alladjacentjoins,chronologyandstableanchors.1933garageaddress→1935FrankWentry→1943Gill now carries address/date records forward; revised1943openingfromtenyearsafter1933toeightyearsafter1935. Read all six built contentpages. Outputchecks passed7HTMLpages,local links/fragments,18illustratedchronologicalevents,10red-outlinedSVGs,45publicfiles,andprivate-sourceexclusion. Redmapoutlinesunchanged;raw135MBPDF,workingPNGsandcatalogJSONnotpublic.

Cloudflare showed45/45filesuploadedandSuccess. First live refresh brieflyreturnedprevious17-entryedition; subsequentexplicitreload showed18entries andolson-1935. Read fullnewstory/caption,verifiedcropnaturalwidth1100,andvisuallyinspectedthecompleteentrywiththeOLSONheadingandFrankWline. Publicationverified2:18PM Pacific,within30minutesof2:11PMedition. Next update due by2:48PM whileactive. Identity/family/continuityquestionsremainopen.

### Rockridge passenger service and neighborhood recollections, December 3, 2026

Followed BART's official50years→HistoricalDocuments→1973NewsReleases source link. Downloaded original177-page PDF,7,908,701bytes,fullyparsed; saved privately inresearch/sources and ignored.localoriginal. Visuallyread releaseP-35,May14,1973,PDF134: regularpassengerOakland–ConcordserviceannouncedforMondayMay21at1PM;sixstationsincludeRockridge. OpeningprogrammemoPDF145–147undatedMay1973;PDF146Rockridgesectionplans10:45AMevent,DirectorLange,MayorJohnReadingasemcee,barbershopquartetandRedGarterDixielandBand. Publicproseexplicitlydescribesplans,notverifiedperformances. P-46datedJune19,1973,PDF128–129,statesConcordlineopenedMay21;visuallycheckedbothpages. This post-opening confirmation supports actualstartdate rather than relying solely on an announcement.

Source's early mileage/statistics differ from later officialtimelines(19vs17miles,andstationcounts);no mileage/ridershipclaimpublished. BARTcurrentstationpage identifies5660CollegeAvenue,Oakland; usedonlyfornearbygeographiccontext,notcurrentserviceinformation. Added1973Historyeventwithfaithfulannouncement/programdetailcrops,datedcaptionseparatingMay14announcementfromMay21eventandundatedprogram. Sourcesandrender/cropgeometrysaved inbart-1973-provenance.json. No newmap published; sourcepacketmapsretainedprivatelyandnotdisplayedwithoutlotoutlines.

Found workingnewarchive https://news.rockridge.org/issues/2016_03 andactualPDFendpoint /pdf;downloaded3,335,753-byte16-pagePDF,verifiedoriginalMarch5,2016headers. Earlierrockridge.orgPDFURLhadredirectedtoHTML;thisnewarchivedPDFisgenuine. ReadEdwardGuthmann'sPart2oralhistoryonpages2and12. Visuallyreadprinted12:GregCandlerrecallsdirt/watertrucksonHudsonandchildrenracinglittleboatsalongcurbs. AddedshortattributedparaphrasetoLand&place,explicitlylaterneighborhoodrecollection. Didnotreprintarticleorclaimintervieweeslivedat5572. Guthmann'sSeptember1969freewaycompletionstatementremainsafurthercorroborationlead;notpublishedasindependentlyverifiedcontemporarydate. No house-demolition,movingdate,ownerortraffic-effectclaimderivedfromgeneralneighborhoodmemories.

### Eighteenth-edition publication verified December 3, 2026 at 2:23 PM Pacific

FullHistorynarrativereviewreadall19events/captionsandalljoins:1965aerial→1973Rockridgepassengerservice→1974repairfilesturnsbytimeandlocationwithoutclaimingBARTcausedrepairs. Retainedexistingbookmarksandchronology. Readall sixbuiltpages,includingnewLand&placeparagraphandAboutsources. Outputcheckspassed7HTMLpages,local links/fragments,19illustratedchronologicalevents,10parseablered-outlinedSVGs,47publicfilesandprivate-sourceexclusion. Newassetsaretextdocumentdetails;all displayedlocationmapsretainredoutlines.

Cloudflareverified47/47filesuploadedandSuccess. RefreshedliveHistory#rockridge-bart-1973,counted19entries,readnewstory/captions,andconfirmedbothrecordimagesloadednaturalwidths1280and1100. Visuallyinspectedannouncement/programwithclearMay14dateandRockridgeheading. RefreshedliveLand&placeandreadnewHudsonStreetrecollectionparagraph. Verifiedrelease2:23PM Pacific,within30minutesof2:18PMedition. Next update due by2:53PM whileactive. Remaining1931coverage,Olsonidentity,earlierdeedandCIauthorizationquestionsstillopen.


### Earlier Hatch corner record and contemporary biography, December 3, 2026

Retrieved original IA directory hustedsoaklandal1910hust (San Francisco Public Library), metadata/1910 header and printed page435 visually checked. Entry reads Zephaniah J. Hatch, master mariner, residence Claremont Avenue northeast corner Hudson. hOCR index417; original shortcut n416 served printed439, corrected n412 serves435. Preserved originals and public fullpage/crop with provenance. Added1910 illustrated History entry and revised1911 opening to carry the corner forward. This locates a named resident in the surrounding block, not a house footprint on the later5572 parcel.

CaliforniaGenealogy transcription led to original Leigh H. Irvine, History of the New California, volume1. Its modern transcription cites1903; original scanned title endpointn8 clearly1905. Original pages394–396 verified at image endpoints463–465; hOCR physical indices478–480 differ because access images filter front matter. Biography gives Adeline Tremain as wife, Monticello SanFrancisco–Vallejo service fromAugust10,1895, later GeneralFrisbee, family Oakland residence/fiveacres without street address. Added attributed short People account and faithful text-detail image. No fullbirth/family biography or exactestateboundary claim added. All mismatched exploratory leaves retained privately, not published.

1917 searchable text has AddieT(widZepheniahJ),3135EtonBerkeley; initial differs from1915mapAddieA. Genealogyaggregator parentage clue remains unverified, not used for identity. Original1917attemptn631 showedprinted619(Harvey), so widowentry scan remains to be verified. Need actualdeed2372p285/probate/census before joiningAddieAtoAdelineTremain. No causal link betweenHatch andPfrang is inferred.

History narrative review applied to all20entries andcaptions in displayorder, all19adjacentjoins, date/source distinctions and preservedanchors.1868HudsonStreet→1910Hatchcorner→1911mappedblock now connects bystreet andyear. Read allsixbuiltcontentpages. Newimageslegible and credited; biographytitle1905 distinguished from1910directory. All existing redmapoutlines retained; newassets are textrecorddetails, no newlocationmap.

### Nineteenth-edition publication verified December 3, 2026 at 2:30 PM Pacific

Output checks passed7HTMLpages,local links/fragments,20illustratedchronologicalevents,10parseable red-outlinedSVGs,50publicfiles,andprivate-sourceexclusion. Cloudflare reported50/50filesuploadedandSuccess. Refreshed liveHistory#hatch-corner-1910,counted20entries,readnewentry/caption,confirmed directorycrop loadednaturalwidth1100,andvisuallyinspected placement before1911. RefreshedlivePeople,readbiography/limitsandcaption;scrolledtoload sourcecropnaturalwidth1280andvisuallyverifiedfiveacretext. Publicationverified2:30PM Pacific,within30minutesof2:23PMedition. Nextupdate dueby3:00PM whileactive. Deedidentity,estateboundaries,1931coverage,andCIauthorizationremainopen.


### Addie A. Hatch in contemporary newspapers, December 3, 2026

Downloaded and parsed original OaklandTribune issues August16,1913(18pages,9,512,216bytes)andAugust17,1913(48pages,24,680,646bytes)from IA newspaper collection. Searchtext led to printed14/PDF14(Aug16deathnotice)andprinted20/PDF20(Aug17obituary). Visually inspected fullpages and rendered4x/5xdetails. August17headline VeteranCaptainCalledbyDeath prints ZethaniaJ.Hatch,presidentMonticelloSteamshipCo. Body identifies widow Mrs.AddieA.Hatch andsonAllenT. Family-detailcrop public, originalfullPDFprivate. August16deathnotice also identifiesZ.J.HatchandAddieA.Hatch; dateclearlyAugust15,1913. August17obituarydatelineSanFranciscoAugust16saysdeathatMerrittHospitalOaklandearlythismorning. Do notsilentlyreconcileAugust15vs16. HistorydateisAugust17publication, notasserteddeathdate. BothpapersnameAddieA, matching1915platgrantor, strengtheningpossiblefamilyconnectionwithoutclaimingcompleteownership/probatechain. No estatevalue,ownershipshare,willtermsorcurrentfamilyidentitypublished.

Original1917directory endpointn633 visuallycheckedprinted621. Entryprints AddieT(widZepheniahJ),3135EtonavBkly. Published this as a differentrecordinitial,notcorrectedtoA. Sourcefullpage retained.1913directoryOCR hasZephanahJcashierTelAvSavingsBankr5810Claremont; identity/occupation anomalyneedsoriginalscanbeforeuse,unpublished. Webresult1906directoryhasLouiseT,WilliamDandZJatClaremont/Hudson;originalnotyetverified. A fraternitydirectorysearchresultCorneliusFerryHatchatcorner is anotheroriginal-scanlead,unpublished.

Checked September28and29,1915Tribune searchabletext, directly after deeddate; no verifiedmatchingHatchtransfer,HowatorClaremontOaksnotice. OCR absence is notproofnoitempublished. Retainedtext privately. Needdeed2372p285andestaterecords. Originalpre1969countycopyrequestremainsdraft/unsent.

FullHistorynarrativereviewappliedto21eventsandcaptions,all20adjacentjoins,chronologyandstableanchors.Pfrangavenue→captain’s1913obituary→matchinggrantornamein1915nowconnectsbyplaceandrecordednamewithoutclaimingsame-personprooforcausation. Readallsixcontentpages,andbuilt1975/2014tailplusHomeafteroutputtruncationtoensurefullcoverage. Imageslegibleasallowedsurvivingscan,missingprintnotreconstructed. Date/initialdifferencesareexplicit. Buildchecks7HTMLpages,21illustratedchronologicalevents,10parseablered-outlinedSVGs,52publicfiles,alllocallinks/fragmentsandprivate-sourceexclusionpassed. No newmapasset;existingmapoutlinesretained.


### Twentieth-edition publication verified December 3, 2026 at 2:34 PM Pacific

Cloudflare reported52/52filesuploadedandSuccess. RefreshedliveHistory#hatch-widow-1913,counted21entries,readnewstory/captionandconfirmedobituarycroploadednaturalwidth900. Visuallyinspectedwholestoryin1913sequence. FollowedcomparisonlinktoPeople,readnewAddieHatchsectionanddate/initiallimits,scrolledtoshowAugust16deathnoticewithcaptionandconfirmednaturalwidth1000. Bothnewrecordimagesloaded. Allpriorredoutlinedmapsretained. Verifiedpublicationwithin30minutesof2:30PMedition. Nextupdate dueby3:04PM whileactive. Ownershipchainstillrequiresdeed/estatepapers;1931coverageandCIauthorizationremainopen.


### Boyd, Carlos & Company building reports, December 3, 2026

Searched public originalTribune OCR November14,21,28,1915afterplatfiling. Found November14BoydCarlosCompanyArborAvenue entry. Downloadedoriginal25.8MB52pagePDFandvisuallyreadprinted40/PDF40,November14header. FirstcolumnheadedNewLibraryPermitIsIssued isweeklypermitreport;bodylistsBoydCarlosCompanyone-storyfive-roomdwellingeastsideArbor157feetnorthHudson,additionalcost. NumericamountunclearandOCRunreliable;omittedfrompublicprose. Do notclaimtheadditionalcostwasentirehouseprice. Publiccropfaithfultooriginal;missingprintnotreconstructed.

ThencheckedprecedingNovember7issueOCRanddownloaded23.5MB48pagePDF. Visuallyreadprinted47/PDF47,November7header,firstcolumnSmallHousesonPermitList. TwoBoyd,Carlos&Companyentries:one-storygaragenorthsideHudson100feetwestMiles;one-storyfive-roomdwellingeastsideArbornorthHudson. Someprintonsecondaddress/costlineismissing;November14clearlysupplies157feetnorthHudson. Captionskeepreportdatesandfilingdatedistinct. November7publicationistwodaysbeforeNovember9filing,notproofconstructionfinishedbeforeplatapproval. No exactmodernArboraddress,companypartneridentitiesor5572predecessorinferred. Latercitypermit remainsseparate1917record. SavedfullPDFs/OCRprivately,faithfulpublicdetails,andprovenancewithhashes/PDFcropboxes.

November21and28OCRhadnoverifiedClaremontOaksprojectmatch;unrelatedClaremontdistrictadsnotused.1874municipalregisteredmapcachedimagewasfar too pixelated to identifyearlierbuildings/owners,notpublished. GeneralwebresultsforClaremontOaksaremostlyCeresnamesakes;notused. No newlocationmap published.

AppliedfullHistorynarrativereviewto22entries/captions,all21adjacentjoins,chronology,source/eventdatesandstableanchors. Septemberdeed→November7nearbywork→November9platnowcarrieslandandArborAvenueforward;January1917housepermitstillfollowsplatrecord. ReadallsixbuiltcontentpagesincludingLand&placeadditionandAboutsources. All mapredoutlinesretained,neithernewassetisamap. Outputcheckscover7HTMLpages,22illustratedchronologicalevents,10parseableredoutlinedSVGs,54publicfiles,locallinks/fragmentsandprivate-sourceexclusion.


### Twenty-first edition verified December 3, 2026 at 2:40 PM Pacific

Cloudflare reported54/54filesuploadedandSuccess. Refreshed liveHistory#arbor-building-1915,counted22entries,readnewstory/captionsandverifiedbothnewspaperdetailimagesloadednaturalwidth1100. Visuallyinspectedentireentryandthetwooriginalrecorddetails. RefreshedliveLand&place,confirmedBuildingalongthenewstreetssectionanditsworkingHistorybookmark. Publicationverified2:40PM Pacific,within30minutesof2:34PMedition. Nextupdate dueby3:10PM whileactive. No buildingcompletion,exactmodernArboraddress,companypartneridentityor5572predecessorclaimmade. Earlierdeed/estatechainand1931aerialcoverage remainresearchgaps.


### Contemporary report of the house proposal, December 3, 2026

Targeted January1917newspapersaroundJanuary17cityapplication. January21OCRdirectdownloadtimedoutwith130571of1514795bytes; resumetimedoutafter507367additionalbytes. Do notusepartialOCRasabsenceevidence. FullJanuary21PDFsubsequentlydownloaded55MB,all72pagesparsed; completeOCRtextreconstructedfromPDFtextlayerreplacingpartialfile. InitialexactPfrangsearchonlyfoundunrelatedlostbirdnoticebecauseOCRmisreadbuildingentryPfranB. SearchedbuildingpagesClaremont/Forest;foundprinted45/PDF45. OriginalfullpageheaderJanuary21,1917read;permitlistbeginsleftcolumnheadedJanuarytoSeeRecordinBuildingandcontinuesnextcolumn. Native6xdetailclearlyreadsC.J.Pfrangownerandbuilder,1-story6-roomdwelling,eastsideClaremont130feetsouthForest,cost2500. OCR3500waswrong. Matchescityapplicationname/locationandcost. AddedfaithfulpublicnewspapercropandparagraphswithinexistingJanuary17event;noadditionalHistoryeventrequired.

Re-readoriginalcityapplicationTIFFimage3andSeptember30,1974researchsummaryimage17. Applicationcost2500,6rooms,framebuilding;second-storyheightfieldblank.1974summaryrepeatspermit44671,1/17/17,CJPfrang,2500,final2/6/17. Theseareproposalandretrospectiverecords,notreceiptsoffinalconstructioncost. Newspaper1-storydescriptiondiffersfromSanborn1950revision2storyand1975certificate2story. Explicitlypublishedthisrecorddifferenceandlinkswithoutinventingaddedfloor/remodelingdateorassumingnewspaperclassificationcorrect. Architectstillblankandunidentified.

January28newspaper60pages,originalprinted56/PDF56advisuallychecked. Adfor2new2storycementhouses,northwestHudson/Arbor,6and7rooms,cementbasement,Southerngumfinish,whiteenameledbedrooms,blocktoKeyRoute;ownerbuildercontact710WalkerAveunidentified. Do notattributeadPfrang5487Claremontorassertsameasthe1915eastArbordwelling. AddedLand&placeadvertisingcontextwithoriginalfaithfuladimage,datedcreditedcaption,andexplicitmarketingvscompleted-salelimit. No mapassetcreated.

LargefullnewspaperPDFsretainedinignored.local/5572-claremont-source-assets;sourceURLs/hashes/bytecounts,cropsandreadingssavedresearch/sources/construction-newspapers-1917-provenance.json. CompleteOCRandpubliccroppedrecordsremainversioned. No modernprivate-residentnamesfromaggregatorsearchresultswereused.

FullHistorynarrativereviewreadall22events/captionsand21adjacentjoins,stableanchorsanddate/source distinctions. OnlyJanuary17eventexpanded;itsopeningstillcarriesClaremontOakslandfrom1915map,and1918addressrecordstillfollows1917houseproposal. Addedhouse-newspaper-1917paragraphanchorwithoutremovingoldbookmarks. Readallsixbuiltpagesincludingbuildercorroboration,neighborhoodadandAboutsources. Finalreviewlinked1950mapalongside1975certificateasbothrecordtwo stories,notsolelythe1975source. Allmapredoutlinesretained,newassetsaretextrecorddetails. Buildchecks7HTMLpages,22illustratedchronologicalevents,10parseableredoutlinedSVGs,56publicfiles,localassets/links/fragmentsandprivate-sourceexclusionpassed.


### Twenty-second edition verified December 3, 2026 at 2:47 PM Pacific

Cloudflare reported56/56filesuploadedandSuccess. RefreshedliveHistory#house-newspaper-1917,readnewparagraphandone-story/two-storycomparison,confirmed22entries. Scrolledpastoriginalpermitimagesandbacktoloadclipping;verifiednewspaperdetailnaturalwidth1100andvisuallyreadPfrang/location/costwithdatedcaption. RefreshedliveLand&place,readnewHudson/Arboradvertisingsection,scrolledtoloadadnaturalwidth1100,andvisuallyinspectedoriginalad/contactaddressandcaptionlimits. Publicationverified2:47PM Pacific,within30minutesof2:40PMedition. Nextupdate dueby3:17PM whileactive. Architect,story-classificationdifference,earlierownershipchainand1931coverage remainopen. Allredoutlinedmapassetsretained.


### Later maintenance and city-file comparison, December 3, 2026

Compared all21decodedimageframesofcity-building-file-3187980.tifwithcity-microfiche-11284118.tifusingSHA256pixelhashes. Everyimageidenticalinorder/dimensions;secondfileisduplicateevidence,noseparateearliersurvey. Savedfile/framehashesincity-file-duplicate-audit.json. Re-readOctober7,1974surveyimages15–16;typedsecondfloorloft/rearbedroomclosetandsecondfloorbathroom,stories2. Doesnotresolve1917one-storydescriptionorproveflooradditiondate.1933garageownerhandwritingstilluncertain;didnotforceOlsonreading. PublicLOCsearchresult1925volume5isAllendale/Melrose,notthisblock;LOC015webopenfailed. APIsearchwithexactlocation/contributorfacetreturnedzerohitsdespiteknownOaklandvolumes,soquerynotproofnointermediateeditionexists. Oaklandcityguide/OPL/OaklandHeritageAllianceindicatehardcopyblockbooksandSanbornholdings;noexternalcontactsent.

VisuallyreadnativeTIFFimages20–21andpublicderivatives. Roofingpermit48083datedFebruary24,1984;EagleRoofingcontractor,JamesHarrisowner,stated475;composition-shingleworkandfrontwoodshinglerepairs. Wordbeforewithinworkdescriptionuncertain(overlay/garage),nottranscribedandnotspecificallyassignedtomainhouseroof. No finalnotationonthiscard,noassumptioncompletedwork. Gas-meterplumbingpermitissuedMay18,1987,remarksrelocatemeter;finalrowJune1,1987clearlyread. PG&Eintheownerboxnotusedaspropertyownershipproof. Contractornameandprecisemetermove-destinationnotpublishedbecausehandwritinguncertain. Publicgasimagesaretwoseparatelycaptionedfaithfuldetails,notafabricatedsingleform. Preservedsourcerecordandcropcoordinates/hashmetadata.

Re-read1975occupancycertificateownerfield,typedJamesHarris. AddedPeopleparagraphwith1975and1984datedownerreferenceswithoutassertingresidence,continuousownership,fullbiographyorfamilyties. No relianceonmodernaggregatorownershipnames.

FullHistorynarrativereviewappliedto23events/captionsandall22adjacentjoins,chronologyandstableanchors.1975certificate→1984–87maintenancepermits→2014watershednowcarriesproperty/houseforward;2014openingupdatedtoreflectimmediatepriorrecord. Readallsixbuiltpages;re-read1984/2014tailseparatelyafteroutputtruncation. Threefaithfuldocumentdetailsadded,nolocationmap. All existingredoutlinesretained. Buildchecks7HTMLpages,23illustratedchronologicalevents,10parseableredoutlinedSVGs,59publicfiles,localassets/links/fragmentsandprivate-sourceexclusionpassed.


### Twenty-third edition verified December 3, 2026 at 2:52 PM Pacific

Cloudflare reported59/59filesuploadedandSuccess. RefreshedliveHistory#maintenance-1984-1987,counted23entries,readnewstory/captions. Checkednew1980sdecadelinkhref#decade-1980andobservedsettledscrolltargetafterthesmoothanimation(notinitialanimationframe). Verifiedroofimage1000andbothgasdetails1100naturalwidth,allloaded;visuallyinspectedroofpermitandgasissue/finalrowwithcaption. RefreshedPeopleandreadJamesHarrisparagraphanditsownership/residencelimits. Publicationverified2:52PM Pacific,within30minutesof2:47PMedition. Nextupdate dueby3:22PM whileactive. Story-countdifference,architect,earlierlandchainand1931aerialcoverage remainunresolved;allredoutlinedmapsretained.


### Van Woert household, December 3, 2026

Internet Archive original Polk 1938 directory printed page 933, endpoint n934, visually verified Kenneth B Van Woert (Kath M), egg beater manufacturer, 3200 Peralta business address, h5572 Claremont; next lines Kenneth B jr and Stanley r5572. OCR scrambled columns/neighbor entries, so original read controls. Publisher introduction printed page 9 endpoint n8 explicitly calls this 1938 edition. Separate November 1938 street-address telephone directory printed page 57 endpoint n64 lists Van Woert K B r at5572; title endpoint n6 confirms November1938. hOCR index65 differs from endpoint64 because access-format leaves; initial endpoint65 was page58 and not used. Saved original scans, introduction/title, OCR excerpts, hashes/crop coordinates and faithful public details. No exact move-in, ownership or family relationship invented. Kath abbreviation retained as printed.

1937 directory OCR heavily garbled; exact5572 search returned no matches, not absence proof. Downloaded pages657–658 printed652–653 are Olsen/Olson but left-edge text clipped; insufficient to identify a changed Olson address. VanWoert OCR page881 appears nearby; requested endpoint881 was printed876 Vargas, not the VanWoert page, so 1937 residence not published. Original1938 provides the usable evidence. General web search yielded unrelated modern aggregator entries, not used.

Applied full History narrative review to24entries/captions and23adjacent joins, preserving anchors. New1938entry carries the1935Olsonaddress forward;1943Gillopening now followsVanWoert fiveyears later. Read all six contentpages; new record images are text details, no locationmap. All existingred outlines retained.


### Twenty-fourth edition verified December 3, 2026 at 2:59 PM Pacific

Cloudflare reported61/61filesuploadedandSuccess. RefreshedliveHistory#vanwoert-1938,counted24entries,readthewholeentry/captionsandverifiedbothnewimagesloadednaturalwidth1100. Visuallyinspectedcitydirectorydetailandtelephoneentrywithdatedcaptions,pluschangedGilltransition. RefreshedPeople,readnewVanWoertsectionandlimits. Theheadingwasoffviewportbutpresentinrenderedmaintext;notanabsencefailure. Buildchecks7HTMLpages,24illustratedchronologicalentries,10redoutlinedSVGs,61publicfiles,localassets/links/fragmentsandprivate-sourceexclusionpassed. Publicationverified2:59PM Pacific,within30minutesof2:52PMedition. Nextupdate dueby3:29PM whileactive. Olsonidentity/familyrelationships,architect,storyclassification,earlierdeedchainand1931coverage remainopen.


### Household work and business records, December 3, 2026

Resolved archive page mapping using original scandata, not guessed offsets: hOCR index881/leaf881 in1937 maps toaccess endpoint880, printed875. OriginalshowsKennethBVanWoerteggbeatermanufacturer3200Peralta,rSunnyvale;KennethBjr andStanleybothmach KBVanWoert,rSunnyvale. Publisherintroductionendpoint13confirms1937. Doesnotdateexactmove.1939index922mapsendpoint917printed916:KennethB(Kath)h5572Claremont;KennethBjr andStanley factywkr r5572. Originalvisuallyread, publisherintroendpoint8confirms1939.1939employernotnamed;didnotcarry1937employerforwardasfact. Addedfaithful1939detailtoexisting1938HistoryeventandPeople,1937workrecordtoPeople. Gillopeningupdatedfouryearsafter1939record.

1940index931mapsendpoint888printed885after43nonaccessleaves;initialendpoint930wasWilliams927andnotused. CorrectoriginalVanWoertMfgCo3200PeraltamakingTheBestBeaterandBestCoffeeFilter,GA Tettpres,PE Suehsvpres,PV Fischersectreas. Onlybusinessname/address/productwordingpublished,nosale/control-changeorhouseownershipinference. Kennethabovecompanyentryhasnoinitialand5527Shattuck;insufficienttoidentifyhousehold/departure,sounpublished. Publisherintroendpoint10confirms1940. Originalscans,datedintro,cropcoordinatesandhashessaved. Allthreepublicdetailsvisuallyverified.

PatentleadUS2270396,originalfourpagePatentOfficePDFvisuallyreadpage2:canopeningandpouringdevice,KennethBVanWoertSr/JrOakland,applicationDecember3 1937,patentedJanuary20 1942. Descriptionfor smallcansincludingevaporatedmilk. PDFdrawing/textretainedprivatelywithprovenance. Namessameaspairindirectory,butpatentgivesnostreetaddress;keptresearchleadonly. Noassertioninventedat5572,nopublicpatentimage. 1934tube-dispenserandlater1960spatentsareadditionalunverifiedidentityleads,notpublished. Modernarchitect/CCC/KennethLnamesakesexcluded.

AppliedfullHistorynarrativereviewto24events/captions,23adjacentjoins,allstableanchors,chronologyandpublicationdates. Readallsixbuiltpages. Only1938eventexpanded,new1939paragraphanchor;Gillopeningnowexplicitlyfollows1939record. PeopleexplainsearlierSunnyvaleworkandlaterPeraltabusinesswithlimits. No newlocationmap;allredoutlinesretained. Outputcheckscover7HTMLpages,24illustratedchronologicalevents,10redoutlinedSVGs,64publicfiles,locallinks/fragmentsandprivate-sourceexclusion. Gitbackuppushremainsunattemptedafterpriorauto-reviewrejection;userapprovalpending.


### Twenty-fifth edition verified December 3, 2026 at 3:05 PM Pacific

Cloudflare reported64/64filesuploadedandSuccess. Initialbrowserreloadstillshowedcachedpreviousedition;asecondrefreshrevealednew1939anchor. RefreshedHistory,read1939paragraphandfour-yearGilltransition;clickedparagraphloadednewimage1100naturalwidthandvisuallyinspectedrecord/caption. RefreshedPeoplewithsamecachebehavior,readcompleteWorkbeyondthehouse,verified1937and1940imagesloaded1100naturalwidth,andvisuallyinspectedallthreeoriginaldetailsandcaptions. No redeploymentneededforthecachedresponse. All redoutlinedmapsretained. Publicationverified3:05PM Pacific,within30minutesof2:59PMedition. Nextupdate dueby3:35PM whileactive. Patentidentitytiekeptresearchleadonly. Gitpushapprovalstillpending;localcommitsusedwithoutremoteattempt.


### Earlier Hatch corner and household records, December 3, 2026

OriginalHusted1900directoryprinted281endpoint220,visuallyreadHatchheadingandlastentryZJ,rHudsoncorClaremontav. Originaltitleendpoint4confirms1900/FMHusted. Addednew1900Historyentry,withoutassertingquadrant,housefootprintorownership.1910openingnowcarries1900cornerforwardandexplicitlyretainsZephaniahJfullnamethatwouldotherwisehavebeenlostduringtransitionedit.1868HudsonStreet→1900corner→1910specificnortheastcorner→1911mappedblocknowreviewedinsequence.

1906originalprinted236endpoint247listsATremainstudentrClaremontavcorHudson;printed237endpoint248LouiseTMiss,WmDstudent,ZJmastermarinerallcorner. Sourceyearconfirmedtitleendpoint12,copyrightJan1906. Publicproseuses1906ratherthaninferringpublicationmonthfromcopyright;captionpreservesJanuarycopyright. AddedtwoseparatefaithfulrecorddetailstoPeople,noinventedcombinedform. Biography1905listsAllenT,LouiseT,William,Ferry,Adelineaschildren,butdidnotexpanddirectoryATremainorassertWmDidentity/relationshipsfromnamesalone. Sourcefullpages,titlepages,OCRexcerpts,crops/hashesretained.

Checked1895–1898OCRHatchentrieswithoutverifiedClaremontmatch;noabsence/movingdateinferred.1899originalprinted222endpoint213readsGJmastermariner,HudsonnearClaremont(notZJ,notcorner). Keptasprivateinitial-variationleadratherthansilentlycorrectingorclaimingitasthecaptain. Genericwebsearchreturnedmanyunrelatedplaces/people,notused. Originalpublic1895–1906OCR/index/scandata cachedintmp;largeoriginalsnotpublished.

FullHistorynarrativereviewcovers25events/captionsand24adjacentjoins,chronology,source/eventdatesandstableanchors;allpriorHistorysourceIDscomparedwithHEADandpreserved. Readallsixbuiltcontentpages;outputtruncationbetween1938HistoryandPeoplewasrecoveredbyreadingmissingtailandPeoplestartseparately,andnewHatchsectionreread.Threefaithfultextdetailassetsadded,no newlocationmap;allredoutlinesretained. Outputchecks7HTMLpages,25illustratedchronologicalevents,10redoutlinedSVGs,67publicfiles,locallinks/fragmentsandprivate-sourceexclusionpassed.


### Twenty-sixth edition verified December 3, 2026 at 3:10 PM Pacific

Cloudflare reported67/67filesuploadedandSuccess. RefreshedliveHistory#hatch-corner-1900,counted25entries,readfullnewstory/captionandverifiednewimage1100naturalwidthloaded. VisuallyinspectedHatchheadingandZJcornerlineandthetransitioninto1910. Verifiednew1900sdecadehref#decade-1900. RefreshedPeople#hatch-household-1906,readnewparagraph,clickedheadingandscrolledtoinspectboth1906details,each1100naturalwidthloaded. Retainedallmapredoutlines;no newmap. Publicationverified3:10PM Pacific,within30minutesof3:05PMedition. Nextupdate dueby3:40PM whileactive. Earlierestateboundary/deedchain,exactdwellingfootprint,architect,1917storyclassificationand1931aerialcoverage remainunresolved. Backupcommitsstaylocalpendingtheexistingpushapproval.


### Earlier insurance-map evidence and intermediate holdings, December 3, 2026

Re-readofficialLOCcatalog33OaklandentriesandUCBerkeleyMicrofilm31073Oaklandsection. Intermediate1925–29editionsarevolumes4–8,notreplacementvolume3. September1917sixnewadditionalsheetscatalogexists,LOCexplicitlyNotavailableonline;coverageunexamined. Berkeleyguidemicrofilmprovidesaresearchroutebutnotmappedblockproof. GuidegeneralrevisiondatesdifferfromLOCvolume3October1950description;didnotreplacethevisuallyverified1950mapdatewithcatalogsummary.

1903v2catalogitem003andoriginalstreetindex/keyscovereastOaklandnotthiscorner. LOCitem004JSONtimedoutthenHTTP2streamerror;boundedHTTP1.1resourceJSONworked,officialgalleryURLfromcatalogreturned100segments. ManifestreturnedCloudflarechallengeHTML,notusableJSON;didnotsolve/bypasschallenge. OfficialgalleryprovidedcorrectimageURLs:1903v3streetindeximage2,keyimage5,sheet297image42,sheet298image43. IndexClaremont177–276sheet298. Visuallyreadoriginal1903titleandtwoadjacentsheets.297Clifton/Summer/Claremont/Miles;298Claremont/Hudsonandblock5568withlarge2storyDdwellingandoutbuildings. Native2xdetailclearlylabelsCalciumCarbideGasPlantbesideshed. Noownername,purpose/operation/inventorclaimormappedpredecessoronexact5572lotasserted. Exactmodernlotpositionnotestablishedin1903coverage,sonounoutlinedmapaddedtothewebsite. AddeddatedLand&placeparagraphwithdirectoriginalsheetcitationalongsidetheexistingredoutlined1911/1950comparison. Publicsourcetablealsoadded1903. Originalmaps/title/catalogandhashprovenanceretainedprivately.


Full History narrative review for the twenty-seventh edition covered all 25 events and captions, all 24 adjacent joins, chronology, event versus source dates, and existing anchors. History source is unchanged from the twenty-sixth edition. Read all six built content pages in full, including the new 1903 Land & place paragraph and its source entry. No new map is displayed; existing red lot outlines retained. The earlier building evidence is explicitly neighborhood context, without identifying Hatch or a predecessor on the exact modern lot.


### Twenty-seventh edition verified December 3, 2026 at 3:19 PM Pacific

Cloudflare reported 67/67 files uploaded and Success. Refreshed live Land & place, read the new 1903 building-context paragraph and visually inspected its position above the existing 1911/1950 comparison. Verified the original sheet link points to LOC volume 3, image 43 (sheet 298). Refreshed Sources and verified the new entry and 3:15 PM research timestamp. Output validation passed all 7 HTML pages, 25 illustrated chronological History entries, 10 red-outlined SVG maps, 67 public files, local links/fragments, and private-source exclusion. No new map published; all existing red outlines retained. Release verified 3:19 PM Pacific, within 30 minutes of the 3:10 PM edition. Next update due by 3:49 PM while research remains active. Exact predecessor footprint, estate/deed chain, architect, one-story/two-story descriptions, and 1931 aerial coverage remain unresolved. Remote Git push remains pending the existing user approval; no retry attempted.


### Olson and Olsen directory comparison, December 3, 2026

Visually read original 1922 directory pages 1097–1098 (archive oaklandberkeleya00polk, endpoints1104–1105): Olson Fred W salesman h5572Claremont; Ralph A student r5572. Original title endpoint116 and copyright confirm 1922 despite general metadata date1924. Initial tmp cache called1924 due metadata; original year controls all publication. 1923 oaklandberkeleya1923polk original pages1202–1203 endpoints1215–1216: Olson Fredk W salesman h5572; Ralph A clerk r5572. Original title130 confirms1923. 1924 oaklandberkeleya1924polk originals1442–1443 endpoints1451–1452: both target entries under OLSEN, not OLSON. Frank (Edith) salesman h5572Claremont; Ralph clerk r5572. Separate Olson heading begins later in right column. Original title154 confirms1924. All six originals, three titles, crop coordinates, hashes, source URLs and catalog-date warning retained. Names/spellings not silently normalized. No identities merged, family ties asserted, school/employer supplied, or continuous residence/ownership inferred. Six faithful public text details added; no location map. New History entry covers1922–1924;1930opening now follows1924surname variation and notes earlier Ralph A records.


Applied full History narrative review to all 26 events/captions and all 25 adjacent joins. New entry carries the 1921 Fred W record into 1922–1924; the 1930 opening now carries the 1924 Olsen column forward. Original title years control chronology. All previous History IDs compared with HEAD and preserved; only olson-1922-1924 added. Read all six built content pages in full; corrected the new Sources entry to use the existing list structure and reread its built output. Six original document details visually reviewed before publication. Build validation passed 7 HTML pages, 26 illustrated chronological entries, 10 red-outlined SVG maps, 73 public files, local links/fragments, unique IDs, image alt text, and exclusion of private research/raw source formats. No new map; all existing red outlines retained.


### Twenty-eighth edition verified December 3, 2026 at 3:25 PM Pacific

Cloudflare reported 73/73 files uploaded and Success. Refreshed live History#olson-1922-1924, read the complete new entry and captions, counted26 events, and verified all six new images complete with natural width1100. Visually inspected each detail across four screenshots, including the student/clerk entries and the1924Frank(Edith)entry, then the changed transition into1930. Refreshed People; its first response remained cached, second refresh showed the new section. Read new People prose and visually inspected the heading/first image. Refreshed Sources and verified1922source link and3:24research timestamp. All red outlined maps retained; no new map. Publication verified3:25PM Pacific, within30minutesof3:19edition. Next update dueby3:55PM while active. Identity/surname variations, family ties, exact earlier footprint/deed chain, architect/story descriptions, and1931aerialcoverage remain unresolved. Remote Git push pending existing user approval; no retry.


### Pfrang building context and later architectural study, December 3, 2026

Retrieved public original Oakland Tribune June9,1912,44-pagePDF; target PDF37/printed45. Full-page date/header visually verified. Article native text reads C.J.Pfrang (OCR Pfratig wrong), developer Wickham Havens Incorporated reports46lots at Havenscourt for amount close50000, plans bungalows under Havenscourt architectural bureau. Headline rounds50000. Purchase attributed to developer, no independent transaction/completion proof or architect for5572 inferred. Whole article includes photograph captioned pergolas at Havenscourt entrance; not a map and not this property. Two faithful public derivatives rendered without combining/rearranging columns; original page render, fullOCR, metadata, crop coordinates and PDFhash retained. FullPDF in ignored.local only.

Found Jennifer Katz study The Pfrang Brothers of Rockridge, Oakland Heritage Alliance News vol11no3 Winter1991–92 pp1–4, via publisher-hosted PDF. Read all four original pages/images and signature/date, not search-index upload date2023. Study describes Christopher/Herbert as brothers from PlymouthWisconsin, separate businesses, early ForestStreet work, similar plans into late1920s, unknown source of early designs, later Herbert/IrwinJohnson collaborations. Public prose explicitly attributes later study and family recollections; does not transfer Herbert projects/designers to this house. No copyrighted1991–92photos/pages republished. Private PDF/provenance retained. LocalWiki1928clippings actually Herbert/H.C.;1930clipping caption C.J.GoldenGate/Acacia/OceanView but originalIA1930issue metadata empty, so date/specific commission not published from lead. No full-name expansion silently replaces Chris on the primary1917entry.


Twenty-ninth edition review: full History narrative review covered26events/captions and25adjacentjoins, including chronology, event versus source dates and all existing anchors. History source compared byte-for-byte with HEAD and unchanged. Read all six built content pages in full. The newPeoplecontext preserves the contemporary developer attribution and distinguishes the later Katz study from primary house evidence. Article headline/photo/text and enlarged body visually compared to originalJune9issue, printed45. Neither newimage is a locationmap; all existing red map outlines retained. No1991–92article images republished. Build/output validation follows.


### Twenty-ninth edition verified December 3, 2026 at 3:31 PM Pacific

Cloudflare reported75/75filesuploaded andSuccess. RefreshedlivePeople#pfrang-havenscourt-1912 and read complete new1912paragraph/captions and laterstudy. Initialimageobservationoccurredduringloading;after scrollingbothnewimagescomplete,naturalwidth1400. VisuallyinspectedHavenscourtentrancephotograph,fullarticlecaption, enlargedthree-columnbodyandlaterstudytextwithitsarchitectlimit. VerifiedpublisherPDFlinkandnewJune9sourceURLonSources;liveResearchupdate3:29PM. FullHistory/all-six-page review completed beforepublication. Buildchecks7HTML,26illustratedchronologicalevents,10redoutlinedSVGmaps,75publicfiles,localassets/links/fragmentsandprivatesourceexclusionpassed. Newimagesareanewspaperphotograph/report,nolocationmap;allredoutlinesretained. Publicationverified3:31PM,within30minutesof3:25edition. Nextupdateby4:01PM whileactive. Housearchitect,storydescriptiondifference,earlyestatechain/exactfootprint,Olsonidentitiesand1931coverage remainunresolved. Gitpushapprovalstillpending;no remoteattempt.


### Earlier land-record access checks, December 3, 2026

Rechecked current City of Oakland Researching Building Histories guide: city tax block books circa1870–1925 hard copy only. County Clerk-Recorder Real Property Sales & Transfers research page confirms pre1969microfilm searched by hand. No claim that source does not exist or that modern owner records establish early chain. AncestorHunt links FamilySearch catalog438489 (Probate files1880–1961) and572751 (Probate records1857–1920/wills1880–1970). Browser direct572751 redirected toSignIn, not signedin; didnotacceptTerms/createaccount. Catalog holdings not yet independently read, no Hatchcaseassertion. Closed temporarytab; no externalrequestsent. Continued with contemporaneous estate notices rather than treating access limits as absence of probate.


### Surveyor identity and bounded notice searches, December 3, 2026

Original1913directory polkhusteddirect00polk index755/access754 printed737 visuallyread Prather Edw C civ eng1440Bway,rParkWayandDracena. Original1905Irvinevolume2 biography historyofnewcali00irvi,rawleaf477/access454printed883;next455printed884. Titleaccess8explicitVOLII1905. Biography namesEdwardCPrather,AlamedaCountySurveyor;fifteenyearsdeputyworkingroads/bridges,elected1902fouryearterm. Full originals/title and faithfulpublicdetailsvisuallyread;provenancehashes/cropssaved. Identitycorroborationinitialsprofessionlocalitywith1915mapE.C.PratherC.E. Publicrolelimitedtosubdivisionsurveying,nohousearchitect/ownershipassertion. Electionexplicitlyattributedtobiography,notindependentreturns.

Completed12publicOCRdownloadsAug18–23and25–30,1913;fiveOctober1915Sundayissues3/10/17/24/31. ManifesthashesandURLsretained;fullOCRcachedignored.local; no OCRabsenceproof. Aug20PDF14/printed14boardhealthreportnamesZephaniahJHatchwithmedicalcause,notestate/deathdate;notpublished. Aug28PDF8societyreportplansHarrietPurdy/AllenF.HatchweddingandmentionslateCaptainHatchfather;FnotToriginal,notmergedwith1906ATremainor1905AllenT. No completedmarriageassertion. Oct24PDF40printed50permitcolumnleftedgecutsoffcompanybeginninganddirectionfromClaremont;visibledCarlos&Company,1story5roomdwelling,northHudson,200feet,2400. Keptprivatepartiallead,no publishedfullBoydnameorpreciseeast/westlocationclaim. 1903Sanbornnextsheet299originalshowsAdeline/59th/58th/Stanford,notcontinuationofHudsonblock;no newpublicmap,exact1903targetpositionremainsunestablished.


Thirtieth edition review: applied full History narrative review to26events/captions and25adjacentjoins; checked chronology, date distinctions, source scopes and existing anchors. History source byte-for-byte unchanged fromHEAD. Read all six builtcontentpages in full; newPrathersection preserves the distinction between subdivisionsurveyor and housearchitect/owner. Three faithfuldocumentdetails visuallyread against originals. Outputvalidation passed7HTML,26illustratedchronologicalentries,10redoutlinedSVGmaps,78publicfiles,localassets/links/fragments,uniqueIDs,alttextandprivatesourceexclusion. All existingredmapoutlinesretained;no newmapdisplayed. Earlierestate/tractOCRleads retainedprivately,notpromotedtopublicclaims.


### Thirtieth edition verified December 3, 2026 at 3:39 PM Pacific

Cloudflare reported78/78filesuploadedandSuccess. RefreshedlivePeople#edward-prather,readfullnewsection/captionsandverifiedallthreeimagescomplete,naturalwidth1100. Visuallyinspected1913directorydetail,1905biographyheading/roads-and-bridgesparagraph,and1902electioncontinuationwithsourcecaptions. RefreshedSources,verifiednewbiographylinkand3:38PMresearchtimestamp. PriorHistory/sourceanchorsretained;fullHistory/all-six-page reviewandoutputcheckpassedbeforepublication. No newlocationmap;allredoutlinesretained. Publicationverified3:39PM,within30minutesof3:31edition. Nextupdateby4:09PMwhileactive. Deed/probateandearlierownershipremainunexamined;boundednoticesearchesdidnotsettlethem. ClippedHudsonpermitandAllenF/Tvariationkeptprivatelyasleads. Noexternalofficecontact,accountcreation,paymentorremoteGitpush.


### Contemporary Claremont transit context, December 3, 2026

Visually read original Electric Railway Section, Commercial & Financial Chronicle, February 1910, printed/PDF105. Company heading San Francisco Oakland & San Jose Consolidated Ry.; ROAD paragraph lists 1½ miles 55th Street Oakland to Claremont and five ferryboats connecting system with San Francisco. Page header clearly Feb1910; first-page cover prints February26,1909 despite copyright1910, volume90 and source filename cfc_19100226. Public date limited to February1910, as printed on target page. No exact opening day, Hudson timetable or household commuting asserted. Later May10,1910 service-opening date remains secondary-source lead, not established from primary notice. Bounded Tribune OCR May8/10/11 yielded real-estate and right-of-way references, no verified opening notice; nonmatches do not prove absence.

Visually read original AC Transit Transit Times February1961 vol3no10-E cover and printed8/PDF5. Article Buses Added to Carry Traffic Increase names E–Claremont among morning routes; sixteen added buses is across morning/evening commuter network, not sixteen on E. No local Hudson stop/timetable supplied. Two faithful contiguous article/company-entry details rendered; originals and crop/hash provenance retained privately. These are text records, not maps. Existing map red outlines retained.

Thirty-first edition review: applied History narrative review across all26events/captions and25adjacentjoins, chronology, source/event date distinctions and stable anchors. History is unchanged. Read all six built content pages in full. Land & place gains two dated contemporary transit sections; revised their ordering to keep1961 before1965aerial. Sources gains two entries and truthful3:45PM timestamp. New assets visually compared to native originals; no unoutlined location map introduced.


### Thirty-first edition verified December 3, 2026 at 3:46 PM Pacific

Cloudflare reported80/80filesuploadedandSuccess. RefreshedliveLand&place#claremont-transit,readbothnewsections/captionsandverifiedrailwayimage988naturalwidthandbusimage1536naturalwidthcomplete. Visuallyinspectedcompanyheading,ROADinventoryandcaption,thenfullbusarticlewithE–Claremontandnetworkwide16count. RefreshedSourcesandverifiednew1910linkand3:45PMresearchtimestamp. Buildvalidationpassed7HTMLpages,26illustratedchronologicalHistoryentries,10redoutlinedSVGmaps,80publicfiles,locallinks/fragments,alttextandprivatesourceexclusion. AllsixpagesandfullHistoryreviewcompletedbeforepublication. No newlocationmap;existingredoutlinesretained. Releaseverified3:46PM,within30minutesof3:39PMedition. Nextupdateby4:16PMwhileactive. Deed/estatechain,earlierfootprint,architect,storydifference,Olsonidentitiesand1931aerialcoverage remainunresolved. No externalcontact,accountcreation,paymentorremoteGitpushattempt.


### Earlier Gill subscriber record and bounded advertisement search, December 3, 2026

Retrieved original December1940 street-address telephone directory, oaklandalamedabe1940pacirich, through Berkeley Public Library directory index. Scandata leaf63/access62 is printed61; leaf3/access2 is title. Original title explicitly December1940. Original right ClaremontAve(Oak)column lists5572GillDaveLr. OCR misreadsDave asDate; original controls. Faithful public1100x350contiguous detail, original pages, crop/hash provenance retained. Added1940History event before1943 and revised1943opening to pick up immediate predecessor. People and Sources updated. No arrivaldate, ownership, occupation or continuous residence inferred. 1941 city directory OCR no exact house match; not proof vacancy, departure or Gill absence. Original Gill pages not yet visually read, no public1941 claim.

Downloaded11SundayTribune OCR issuesFebruary11–April22,1917;February4timedout. Exact5572andPfrang/spellingvariant search yields no verified house advertisement. Neighborhood contexts include repeated Hudson/Arbor advertisements and vague six-room Claremont descriptions; no attribution to5572. March4CJPfrangTaftdwelling andMarch18garage OCR remain leads until native page review; HCPfrangentries kept separate. Manifest retains URLs, bytecounts and hashes; raw OCR ignored.local. No absence conclusion. Genericwebexactaddress results mostly modern aggregators, not used to identify present residents.

Thirty-second edition review: full History narrative review read all27events/captions and26adjacentjoins, dates and sources. New1939→1940→1943transition reviewed; all prior anchors preserved, gill-1940added. Read all six builtcontentpages in full. Original1940title and page61 visuallyverified; new public detail matches original. Existingmaps retainredoutlines; no newmap. Build/link/image/private-source checks follow.


### Thirty-second edition verified December 3, 2026 at 3:51 PM Pacific

Cloudflare reported81/81filesuploadedandSuccess. Chromeextensionreconnectedasbrowser4; oldbrowser3unavailable, freshdocumentedbindingused. RefreshedliveHistory#gill-1940,readfullentry/caption,counted27events,andverifiednewimagecomplete1100naturalwidth. Visuallyinspectednew1940eventafter1939VanWoertdetailandreadchanged1943opening. Peoplecontainsnew1940paragraph/imageandworkingHistorylink;imagecomplete1100naturalwidth. Sourceslivereport3:50PMresearchtimestampandnewfinding. FullHistory/all-six-content-page reviewandbuildcheckscompletedbeforepublication. Existinganchorsandredmapoutlinesretained. Publicationverified3:51PM,within30minutesof3:46PMedition. Nextupdateby4:21PMwhileactive. Earlierownership,exactpredecessorfootprint,architect,storydifference,Olsonidentitiesand1931coverage remainunresolved. No remoteGitpush,externalcontact,accountcreationorpayment.


### Vernon Park dedication names and 1878 atlas leads, December 3, 2026

Re-read native1868countyTIFF and rendered contiguous dedication-only review crop, coordinate/hashprovenance saved vernon-earlier-land-leads.json. Dedication datedSanFranciscoNovember10,1868 adoptsmapanddedicatesstreets/avenuesintheirshownlocation/dimensions for use of all owners of lots and lands of VernonPark,theirheirsandassigns. ReadsignatureEdwardMartin;secondreadsO.P.Suttonunderlargerview,initialsnotexpanded. Theseare names signing tract dedication, not demonstrated residents/builders of5572 or an inspected earlier deed chain. EdwardMartinSanFranciscobanker andOwenP.Suttonlegislator are identity leads only. OfficialCaliforniaSenate AssemblyService1849–2022 recordpage164 listsOwenP.Sutton Union SanFrancisco1863; search extract examined, nativePDFpage not yet visually verified. Do not merge map signer with legislator from initials/locality alone. Earlier tentativeA.P.reading is not used as fact.

Rumsey catalog primary descriptions located1878Thompson&West OfficialandHistoricalAtlasMapofAlamedaCounty: Oaklandvicinity11–12,list0999.056,printed96–97,scale1:4800,catalogmaps6494.html;vicinity15,list0999.065,printed108–109,scale1:4800,catalogmaps6475.html. Downloaded catalog-linkedSize2images00632018/00632027; both384x224 previews too small for landowner-label or exact parcel reading. Preserved previews/hash andcatalogidentifiersprivately. ModernLunacatalogshellreturnedVerifyAccess/CAPTCHA;not solved/bypassed. Publiclinkedstaticpreviewsworked;oneSize4attempt404,no further guessed-endpoint loop. No unoutlined atlas map published. Need readable originalplate tocompareForest/HudsonblockQandpotentiallandownernames. No1878ownership claim from tiny previews.

WebresultsforVernonParkoftenreferMichigan,Canada,StockportorlaterMountVernontract;excluded. OHA1995/2002articles contain differinggeneraltractdates; original1868filingremainscontrolling. A2017countylegaldescriptionfromdifferentblockIhaspage40ratherthan640;notusedtocorrectnative1868mapor1915tractreference. No new publiccontentorreleaseinthisresearchpass;lastverifiededition3:51PM,nextdue4:21PMwhileactive.


### Vernon Park dedication publication review, December 3, 2026

Stanford SearchWorks searches0999.056 and exact title inaccessible through webtool;boundedcurlreturnsJavaScriptverificationpage,notcatalogresults.No script executedoraccesscheckbypassed. CDNCbrowserhomepage showedCloudflareperformingsecurityverification;nocaptcha solved,no handoffneededforindependentwork;tabclosed. No higherresolution1878plate obtained,nolandownerclaimpublishedfrompreviews.

Publishedscopepreparedfor33rdedition: contiguousnative1868dedication-onlyimage withEdwardMartin/O.P.Suttonsignatures,datedNovember10SanFrancisco. Addedparagraphandimagewithinexisting1868HistoryeventandnewPeople#vernon-park-signerssection. Initialsretained,noexpansiontoOwenorbankerbiography. Dedicatedstreetswordingsummarizedwithoutassertingpresentlegalrights,publicownershiporresidenceon5572. All27Historyevents/captionsand26adjacentjoinsrereadinfull;1868→1900Hudsontransitionstillclear. Allsixbuiltcontentpagesrereadinfull,stableanchorsretained. Newimageistextdedication,notlocationmap;allredoutlinedmapsretained. No unoutlined1878mapshown. Outputchecksfollow.


### Thirty-third edition verified December 3, 2026 at 3:57 PM Pacific

Cloudflare reported82/82filesuploadedandSuccess. RefreshedliveHistory#vernon-park-1868,readfullnewparagraph/caption,verifieddedicationimagecomplete1400naturalwidth,andvisuallyinspecteddate/signatures/captionwithretainedredoutlinedmapbelow. RefreshedPeople#vernon-park-signers,readfullnewsectionandverifiedsameimagecomplete1400naturalwidth. Sourcesnewresearchtimestamp3:57PMandupdatedVernonParkentryverified. Full27event/26joinHistoryreviewandall-six-page reviewcompletedbeforepublication;allHistoryanchorsunchanged. Outputvalidationpassed7HTML,27illustratedchronologicalevents,10redoutlinedSVGmaps,82publicfiles,locallinks/fragments,alttextandprivate-sourceexclusion. No1878atlaspreviewpublished;newimageisdocumenttextonly. Releaseverified3:57PM,within30minutesof3:51PMedition. Nextupdateby4:27PMwhileactive. Earlierestate/deedchain,signerbiographies,exactpredecessorfootprint,architect,storydifference,Olsonidentitiesand1931coverage remainunresolved. No externalcontact,accountcreation,paymentorremoteGitpushattempt.


### County histories and an independent Gill entry, December 3, 2026

Retrieved original public OCR/scandata for Wood/Munro-Fraser HistoryofAlamedaCounty1883,historyofalamed00munr,andHalley CentennialYearBook1876,centennialyearbo00hall. Bounded searchesVernon/Sutton/EdwardMartin/Pryal; manifestwithURLs/hashesandboundedcontexts retainedcounty-history-search.json,fullOCRignored.local. No verifiedVernonPark/signerdetailin1883;1876advertiserindex listsADPryalnurserymanVernonPark. OtherPryalquarry/nurseryreferences concern broader/upstreamdistrict; no exact5572landuseclaim. Searchnonmatchnotabsenceproof. OaklandGeology2019Pryalquarryarticle and1880/1892directorytranscripts are privateleads,notnativeevidenceorpublishedlotclaim.

BerkeleyPublicLibrary1943directorylink resolvesarchivecb_000001. Retrievedmetadata/djvu/scandata/hOCRsearchtextandpageindex. Nativeaccessleaf378 is printed377,leaf6titleVOL1943. Bothvisuallyread. Gillheadinginrightcolumn:DavidLh5572Claremontav,nospouse/occupationonthatline. DistinctfromOctober1943telephoneDaveLbutagreesinitialsurnameaddress/year. Addedfaithfulprivatecandidatecrop,originals,andcrop/hash/sourceprovenance. Firstcropclippedtopofheading;revisedcrop30pixelsup toretaincompleteGillheading;candidate1100x483. No publiceditionyet;nextreleasecanaddthissourcewithnameformsretainedasprinted,withoutoccupationalexpansionorresidenceduration. Earlier1917DavidLGill/NationalBiscuitdifferentaddressremainsunconfirmedidentitylead. Existing1940OCRcachehasnoverifiedexacthouseGillmatch;notabsenceproof.

Lastverifiedwebsiteedition3:57PM;nextupdateby4:27PMwhileactive. ThispasspreservesnewnativeGillproofandboundedland-historysearchresultsprivately;no newunoutlinedmaporunreviewedassetpublished.


### Gill city-directory publication review, December 3, 2026

Prepared34theditionwithnative1943Polkpage377entryDavidLGillh5572Claremontav. Titleleaf6VOL1943andentryleaf378visuallyverifiedinpreviousresearchpass;faithful1100x483detailnowpublicasset. NameformDavidandtelephoneDaveseparatelyretained;nooccupationonthecityline,nopublishedlinkto1917NationalBiscuitnamesake. Addedcityrecordtoexisting1943Historypost,PeopleandSourceswithoutcreatinganotherdatedevent.

AppliedfullHistorynarrativereviewtoall27events/captionsand26adjacentjoins,chronology,source/eventdatesandanchors. RemovedambiguousgenericTheentryparagraphthatcouldmisattributetelephonesubscribertocitydirectory;eachrecordnowfollowedbyitsownimage/caption. Rereadeditedentryafterreorder. Reviewedallsixbuiltcontentpages:unchangedHome,Land&place,Triviasourcescomparedbyteforbytowithreviewedpriorversion;PeopleandSourceschangedsectionsrereadandremainingcontentunchanged. AllpriorHistoryanchorIDscomparedwithHEADandpreserved. Existingredoutlinedmapsretained;newimageistextrecord,notmap. Outputchecksfollow.


### Thirty-fourth edition verified December 3, 2026 at 4:03 PM Pacific

Cloudflare reported83/83filesuploadedandSuccess. RefreshedliveHistory#gill-1943,readcompleteupdatedentryandcaptionsandverifiednewcitydirectoryimagecomplete1100naturalwidth. VisuallyinspectedGillheading,DavidLline,addressandcaptionbetweentelephonerecordand1950transition. Peoplecontainsnewcomparisonparagraphandimage;imagecomplete1100naturalwidth. Sourcesnew1943page377linkand4:02PMresearchtimestampverified. Full27event/26joinHistoryreviewcompletedbeforepublication,allsixcontentpagesreviewedwithunchanged-pagecomparisonsandchanged-sectionrereads. Outputchecks7HTML,27illustratedchronologicalevents,10redoutlinedSVGmaps,83publicfiles,locallinks/fragments,alttextandprivatesourceexclusionpassed. Existinganchorsandredmapoutlinesretained. Publicationverified4:03PM,within30minutesof3:57PMedition. Nextupdateby4:33PMwhileactive. Housearchitect,earlierdeedchain/exactfootprint,storyclassificationdifference,Olsonidentities,signerbiographiesand1931coverage remainunresolved. EarlierNationalBiscuitGilllinknotasserted.No remoteGitpush,externalcontact,accountcreationorpaymentattempted.

### Original 1940 census household, December 3, 2026

Used NARA's official open census bucket and California JSON metadata to locate the block, rather than equating the modern census tract number with the historical one. Original district-description frame m-t1224-00092-00138, printed page 7, places block 11 (Forest, Miles, Hudson, Claremont) in ED 61-12, tract 3. Schedule m-t0627-00445-00145 is sheet 8B, dated April 15, 1940; population reference date April 1. Original header, full sheet, household and employment details visually read. Lines 61–64 list 5572 Claremont: David Gill, head, 58; Helen, wife, 56; Barbara, daughter; Walter, son, 25. Barbara's handwritten age remains difficult to read; an initial reading of 12 was withdrawn after further enlargement, and her age is omitted from public prose pending corroboration. Relationships refer to David as head; no independent maternity claim made. David's occupation is salesman, National Biscuit Co in industry; Walter clerk, Steel Co. No middle initial on David's census name. Sensitive extraneous columns and earnings are not transcribed into the public narrative.

Faithful contiguous household and work crops added with crop coordinates and original SHA256 in research/sources/census-gill-1940.json. Original schedule, district description and extracted metadata retained in ignored repository-root .local/5572-claremont-source-assets/census-1940. The work crop was extended downward after visual review to retain Walter's complete line. No census map displayed; the district description is text. All existing location maps retain red lot outlines.

The 1935 residence answers require comparison with the 1935 Olson and 1938–39 Van Woert directories. No continuous-residence claim published from those retrospective answers. The earlier 1917 National Biscuit Gill remains a separate unverified identity lead until its original entry is read. This edition adds the census household and work evidence, without merging that earlier person or asserting an arrival date or ownership.

Thirty-fifth edition review: read all 28 History events and captions in order, including all 27 adjacent joins; new 1939 Van Woert → April census → December telephone transition reviewed. Corrected relationships to his daughter/son, rather than asserting both parents. Read all six content pages in full. The build includes each reviewed source verbatim, with Sources rechecked after its timestamp update. All earlier History anchors retained, with gill-census-1940 added. Build/link/image/chronology/private-source checks cover seven HTML pages, 28 illustrated events, ten red-outlined historical SVGs and 85 public files. Modern parcel diagram and lidar outline remain unchanged. Cloudflare publication follows.


### Thirty-fifth edition verified December 3, 2026 at 4:12 PM Pacific

Cloudflare reported 85/85 files uploaded and Success. Live History contains 28 events; both new census images loaded at 1600 natural width and were visually inspected with their captions. Read the complete new event, then verified the Gill section on People and the new census source and 4:11 PM update on Sources. A follow-up deployment removed Barbara’s uncertain handwritten age from both pages; after refreshing cached responses, live prose confirms the omission. Her name and relationship remain, and the original source is available for inspection. No claim of exact arrival, ownership or continuous occupancy was added. The three other ages and occupational transcriptions were retained from the original.

Full 28-event/27-join History review and all-six-page review completed; the final two wording omissions were reread in context. All seven HTML files, local links/fragments, chronology, image alt text, prior anchors, ten outlined historical SVGs and 85-file public-only package passed checks. Modern parcel and lidar outlines unchanged. Publication verified 4:12 PM, within 30 minutes of 4:03 PM. Next update due by 4:42 PM while research is active. Private originals remain outside dist. No remote Git push, outside contact, account creation or payment attempted.


### The Bell household in the 1950 census, December 3, 2026

Official NARA California1950 JSON places the Forest–Locksley–Hudson–Claremont area in Oakland ED67-287, blocks10/11. Downloaded its14 public schedule images. The metadata description-image path returned404; that failure was not treated as a missing census district. Exact street number and dwelling serial on the schedules supply the house identification. Original sheet7, line26, image0008, lists5572Claremont, serial79, no one home, and a reference amended to sheet71. Original image0012, sheet71 (70 crossed out), header date sheet startedApril14, lines29–30, lists5572, serial79, BellEugeneW/head/51 and ThelmaM/wife/52. No continuation box checked and nextsheet begins another household. Native header, both full schedules, household and work details visually read. Eugene attendant, ServiceStation; Thelma GeneralOffice. Her industry handwriting not expanded in public prose. Neither employer nor workplace address given. A no-one-home attempt is not a vacancy record; no move-in, Gill departure or property ownership inferred. Census reference dateApril1 distinguished from sheet-start date. Original schedules/metadata in ignored root.local; hashes/crops in census-bell-1950.json. Two faithful public details; no new map.

Added April1950 History event before October1950 insurance-map event, revised the map opening to pick up the Bells’ address, and added People and Sources records. Applied full History narrative review to29events/captions and28adjacentjoins; all earlier anchors retained. All six pages reviewed through changed-section rereads and byte comparisons with previously reviewed content; full History reread in display order. New household crop extended upward to retain complete letterforms. Existing red-outlined maps unchanged. Build checks and publication follow.

Also verified the earlier Gill directory lead in original1917 page548, access560, with page header1917. It prints DavidL, salesmgr NatlBiscuitCo, r3210West. Original and provenance preserved privately. This strengthens a possible same-person career association but no spouse/age on1917line; no public assertion of continuous employment or identity across23years.

### Thirty-sixth edition verified December 3, 2026 at 4:17 PM Pacific

Cloudflare reported87/87files uploaded and Success. Refreshed liveHistory#bell-census-1950, read complete new event/captions, counted29events, and confirmed both Bell census images loaded at1500naturalwidth. Visually inspected the household and work details, follow-up explanation and the revised October1950 map transition. People contains the new Bell section with its source image and History link. Sources contains the1950schedule citation and4:16PM research timestamp. All prior History anchors preserved; all six reviewed source pages match built output verbatim. Build checks passed sevenHTMLpages,29illustrated chronologicalevents, ten red-outlined historicalSVGs,87publicfiles, local links/fragments, alttext and private-source exclusion. No newmap; all prior red outlines retained.

Verified4:17PM, within30minutes of4:12PMedition. Next update dueby4:47PM whileactive. Earlierownership, architect, exactpredecessorfootprint, storyclassification difference and Olson identities remainopen. Original1917Gilllead preserved privately, with no new public identity or continuous-career claim. No remoteGitpush, externalcontact, accountcreation or payment attempted.

### Olson household on the original 1930 supplement, December 3, 2026

Located freely digitized National Archives microfilm T626 rolls102/103 through Allen County Public Library / Internet Archive and a secondary roll-finding guide. Native1940 district-description page7 actually cross-references1930 ED1-50pt,1-52pt,1-56pt; the earlier route notes omitted1-52. Corrected the route after rereading the original, without assuming one district covered all of1940block11. Downloaded metadata, scan indexes and bounded original-frame sets. Index files have no useful printed page recognition. The old guide CGI returned500; no access check bypassed. Regular sheets in the three districts cover nearby streets but are not proof of house absence. Two similarly named nearby records were excluded after original address checks: Cox at5672Claremont and another FredOlson household on Shafter, not5572.

The target is in ED1-56's supplemental sequence, not the regular sheets sampled first: archive15thcensuspopula103unit, accessn122, sheet7B, Supplement, lines90–93. Header enumeration-date blank; census reference dateApril1,1930. Original street number5572 and names visually verified on the native scan. FrankWOlson, head; EdithC, wife; ReynoldF, son; MabelC, daughter. Reported relationships refer to Frank as head. Occupation column reads manager forFrank, with wholesale trade in the industry field; Reynold clerk. Public prose uses the broader wholesale-trade description rather than expanding uncertain final industry letters; no employer named. Ages not transcribed publicly. Original four rows, employment detail and header read together. No assertion that the census resolves all1918Frank/1921Fred/1923Fredk variants, continuous residence, arrival date or deed ownership.

Added the census within existing1930History event, retitled Olson names at the house, alongside the separate city-directory entries. Added People#olson-household-1930 and Sources. Two faithful contiguous crops and original SHA256/coordinates in census-olson-1930.json; native frames/roll metadata/indexes retained in ignored root.local/5572-claremont-source-assets/census-1930. No census map shown; existing red outlined maps retained. Target initial-visit cross-reference in the supplement margin not yet interpreted, so no first-visit linkage claimed.

Thirty-seventh edition review: read all29Historyevents/captions in order and28adjacentjoins, including expanded1930entry and its1924/1933neighbors. Every earlieranchor retained; census added within existingchronology because its exact enumerationday is blank. Reviewed allsixpages via changed People/Sources section rereads and byte comparisons with previously reviewed content; Home,Land&place,Details unchanged. Existing1935directory’s limits refer to that source, not a claim that no family evidence exists anywhere. All six source files embedded verbatim in builtoutput. Build checks/publication follow.

### Thirty-seventh edition verified December 3, 2026 at 4:31 PM Pacific

Cloudflare reported89/89files uploaded and Success. Browser connection had reset and priorbrowser4was unavailable; fresh inventory showed Chrome3, which was rebound using documented APIs. Refreshed liveHistory#olson-1930 to replace a cached response, read the entire expanded entry, counted29events, confirmed both new census details complete at1600naturalwidth, and visually inspected household names, work columns and captions. People contains the new census section; clicking its heading brought the lazy image into view and confirmed complete1600naturalwidth. Sources contains the1930supplement citation and4:29PMtimestamp. The public prose preserves the blank enumeration-date field and reports relationships without resolving earlier name variants.

Full History29event/28join review completed, allsixpages reviewed with changed-section rereads and unchanged comparisons. Outputchecks passed sevenHTMLpages,29illustratedchronologicalevents, ten redoutlinedhistoricalSVGs,89publicfiles, locallinks/fragments, alttext, prioranchors and private-sourceexclusion. Existingmodernparcel/lidaroutlines retained. Verified4:31PM,within30minutesof4:17PMedition;nextupdateby5:01PMwhileactive. No remoteGitpush,externalcontact,accountcreationorpayment. For the next prose pass, specify city-directory in the1930post’s final title-page link label now that census evidence follows the directory figure; its existing target remains the correct directory title.

### Olson household in the 1920 census, December 3, 2026

Stephen Morse's public 1930-to-1920 ED conversion suggested Oakland 1920 district55 for 1930 district1-56. Treated as a finding aid only. Official NARA T625 roll catalog places Oakland ED36–57 on roll88. Internet Archive item14thcensusofpopu088unit, original frame n681, has Oakland/ED55/sheet2A header dated January7,1920. January1 is the census reference date. Native header, household rows and work columns visually read. Lines44–48 show5572Claremont, FredWOlson/head, EdithC/wife, RalphA/son, ReynoldF/son, MabelC/daughter. Fred salesman, wholesale house; no employer named. Ages omitted. Raw frame preserved in ignored root.local; original hash and faithful crop coordinates in census-olson-1920.json. Some earlier sampled frames were initially misread as ED55: n660 is ED53 and n680 is ED55sheet1B. Address/header verification, not that preliminary reading, identifies n681.

Added dated1920History event between1918and1921 with two faithful details; revised1921opening/heading to follow censusFred and1930comparison to retain head-name differences alongside repeatedEdith/Reynold/Mabel. No claim of continuous residence, deedownership, exactarrival or full identity resolution. AddedPeoplehousehold andSourcescitation. Clarified1930titlepagelabel as citydirectory. No newmap; all prior redlot outlines retained.

Applied full History narrative review:30events/captions and29adjacent joins read in display order, including1918→1920→1921and1924→1930→1933. Final revised1921heading, directory-only family limitation and1930comparison read in context. All earlieranchors retained. Reviewed allsixpages using changedPeople/Sources textdiffs and bytecomparisons for unchangedHome/Land&place/Details. Buildpassed sevenHTMLpages,30illustratedchronologicalevents,ten redoutlinedhistoricalSVGs,91publicfiles, locallinks/fragments, alttext and private-sourceexclusion. Prepared thirty-eighth public-onlyZIP. No remoteGitpush or outsidecontact.

### Thirty-eighth edition verified December 3, 2026 at 4:39 PM Pacific

Cloudflare reported91/91files uploaded and Success. LiveHistory#olson-census-1920 contains the complete new event and captions;30events counted. Both newimages complete at1800/1500naturalwidth. Visually inspected the live record, household/work details and source captions. People#olson-household-1920 present with complete1800wideimage. Sources includes1920citation and4:38PMresearchtimestamp. All six reviewed sourcepages embedded verbatim in builtoutput; earlierHistoryanchors retained. Full30event/29join narrative review and allsixpagereview completed beforeupload. SevenHTML,local links/fragments,images,chronology,tenoutlinedSVGs,91publicfiles andprivateexclusion checks passed. Existingmodernparcel/lidaroutlines unchanged.

Verified4:39PM,within30minutesof4:31PMedition. Nextpublicationdueby5:09PMwhileactive. Censusfamilyrelationships are reported relative toFredashead, without independently establishingEdith’sparentage. Allnamevariants retained. No remoteGitpush,outsidecontact,accountcreationorpayment.

### Olson directory evidence and Reynold’s employer in 1928, December 3, 2026

Checked existing1917OCRleadFrankWOlsoncommissionmerchant41163d, without treating it as the Claremontresident. Downloaded public1910directorytext: no verifiedmatchingFrank/FredWentry; OCRabsence not proof of absence. Generalwebsearch gave unrelatedsame-namepeople; noneused. SF1930directorypolkscrockerlang1930direOCRlistsFrankWpresOphirProduceCorOakland, andcompany136Drumm. NoexactClaremontaddressorhouseholdidentitytie; businessleadremainprivate/unpublished. SFGenealogysearchindexsuggests1935phoneFrankW5572Claremont,butnormalPDFdownload403andwebscreenshotfailed; originalunseen,nopublicclaimfromOCRsnippet. IA1935telephoneyearqueryzeroresultsdoesnotproveeditionabsent.1934citydirectorytextreturned500;notinterpretedasmissingrecord.

New native1928evidence: polksoaklandcali1928rlpo printedpages1142/1143, downloadendpointn1099/n1100. Hocrindexesuseleaf1106/1107; initialendpoint1106actuallydisplayed1149. Correctedusingoriginalprintedpageandscandataexcludedleaves; nofirstendpointcontentpublishedastarget. Titleendpoint4visuallyconfirms1928. Page1142: OlsonFrankW(EdithC)h5572Claremontav, nooccupation. Page1143: RalphAslsmnr5572; ReynoldFclkPT-CCor5572. Publisherfirmkeyprinted246/endpoint205identifiesP-TCCoPostal-TelegraphCableCo. HyphenpositiondiffersbetweenthekeyandReynold’sline; samelettersandcontextsupportexpansion. NotPacificTelephone&Telegraph,whichkeyseparatelyabbreviatesPT&TCo. Originalkeyandsourcepagesvisuallyread. Noexactbranch,employmentdates,dutiesbeyondclerk,Frankoccupation,ownershiporcontinuousresidenceasserted.

Twofaithfulpublicdetailsadded;sourcehashes/cropcoordinatesandkey/titleURLsindirectory-olson-1928.json;originalskeptignoredroot.local/directory-1928. Added1928Historyeventbetween1924and1930, revised1930openingtofollowReynold’stelegraphemployer, addedPeopleandSources. Corrected1920sourceheadingleveltoalignwithitsneighbors. No newmap. AppliedfullHistorynarrativereviewto31events/captionsand30joinsinorder,including1924→1928→1930. Allsixpagesreviewed:changedPeople/Sourcesdiffsread,unchangedHome/Land&place/Detailsbytecomparedwithpreviousreview. BuildpassedsevenHTMLpages,31illustratedchronologicalevents,tenredoutlinedSVGmaps,93publicfiles,locallinks/fragments,alttextandprivateexclusion. Public-onlythirty-ninthZIPprepared.

### Thirty-ninth edition verified December 3, 2026 at 4:46 PM Pacific

Cloudflare reported93/93files uploaded andSuccess. InitialliveHistoryresponsewascached;reloadedthesametab,thenreadthecomplete1928entryandcaptions.31eventsvisible;bothnewdirectorydetailscompleteat1300naturalwidth. Clickedheadingandscrolled,visuallyinspectingFrank/EdithlineandRalph/Reynoldlines. People#olson-work-1928presentandReynoldimagecompleteat1300naturalwidth. Sourcescontains1928pages,firmkeyandtitlelinks,and4:44PMtimestamp. Full31event/30joinHistoryreviewandallsixpagereviewcompletedbeforeupload;allreviewedsourcepagesembeddedverbatiminbuiltoutput,oldanchorsretained. SevenHTML,localfragments,alttext,chronology,tenoutlinedSVGs,93publicfilesandprivateexclusionpassed. Modernparcel/lidaroutlinesunchanged.

Verified4:46PM,within30minutesof4:39PMedition.Nextupdatedueby5:16PMwhileactive. No remoteGitpush,externalcontact,accountcreationorpaymentattempted. TheOphirProducebusinessidentityleadandunseen1935phonepagearenotpublicassertions.

### Latest-research publication and narrative pass, December 3, 2026

The user requested a website update with the latest research and maps, applying the narrative voice. This is a requested publication after the earlier ongoing goal was cleared; it does not restart an indefinite research or publishing cycle.

Located openly available copies of the 1878 Thompson & West atlas through Wikimedia Commons and the Internet Archive’s David Rumsey collection. Plates11–12 (0999.056) are readable in the Commons9678×5660copy but cover the area south of the future lot; not displayed as a property map. Plate15 (0999.065), pages108–109, covers Vernon Park, Forest/Hudson, and blockQ. Its public JPEG is1536×898, enough to follow these street/block ties; larger SID exists in the archive inventory but the installed decoder has no MrSID support. No decoder installed or blocked viewer bypassed. Correct public Size4 derivative uses00634027 rather than the Size2file00632027; it returns the same1536×898image. Source URLs, hash, controls, matrix and outline coordinates saved in atlas-vernon-1878.json; originals preserved privately and selected map original retained outside dist.

Added the1878plate to History and Land&place. Red outline transfers the existing approximate1868registration using Forest/Telegraph and Hudson/Telegraph street ties, with the earlier Telegraph alignment used as the modern Claremont orientation. Read original1868map,1878overview,blockQdetail,and rendered newSVG together. Outline is explicitly approximate; no surveyed boundary, exact creek crossing, ownership or later building footprint claimed. The same red polygon appears in the full map and enlarged inset. Plates11–12 are not published because they do not show the location. Earlier unconfirmed1931aerial remains outside public images. No new ownership or signer-identity assertion from these atlas copies.

Applied the History narrative review to all32events/captions and31adjacent joins. Added1868→1878→1900transition through Vernon Park/Hudson. Revised Pfrang1913, Olson1918/1920/1921 and Reynold1928 paragraphs for spoken narrative rhythm and concrete people/work, retaining dates, name variants, citations and limits. No invented scenes or motives. Reread every event/caption in display order. Reviewed Land&place in full and moved the atlas after RanchoSanAntonio and before the1903/1911block discussion. Reviewed Sources changes; Home,People,Details byte-identical to the previously reviewed edition. All earlier History anchors retained; allsix source pages embedded verbatim in builtoutput. Build checks passed32illustrated chronologicalevents,7HTMLpages,11redoutlinedhistoricalSVGs,94publicfiles, local links/fragments, imagealttext and private-sourceexclusion. ExistingmodernparcelSVG and lidarPNG retain their red outlines. Reviewed public-only fortiethZIP prepared.

### Fortieth edition verified December 3, 2026 at 4:54 PM Pacific

Cloudflare reported94/94files uploaded andSuccess. Refreshed liveHistory after the initial cachedresponse; verified32events, readthefull1878entry/caption, and confirmed the newSVG completeat1536naturalwidth. Visually inspected the full map and enlarged redoutline in the livepage. Land&place contains the new earlier-grid section in the intended sequence afterRanchoSanAntonio and beforethebuildingmapdiscussion; newmapcompleteat1536naturalwidth. Sources contains1878citationand4:52PMresearchtimestamp. Revisited1920Historyentryandverified revised narrative paragraphlive. Allsixpagebuildreview,32event/31joinHistoryreview,and94filepublic-onlychecks completed beforepublication. Oldanchors retained. ElevenhistoricalSVGmaps,modernparceldiagram,andlidarviewretainredlotoutlines.

Published and verified the requested latest-research/map update. Approximate historical registration is labeled in the image description and captions. Working leads remain outside publicoutput. No remoteGitpush, externalcontact, accountcreationorpayment. This requested update does not reactivate the cleared ongoinggoal or restart recurring publication.

### Automatic deployment credentials fixed, December 3, 2026

The initial GitHub Actions deployment of main commit a5611e0 failed because the production environment lacked CLOUDFLARE_API_TOKEN. The user approved a new token with Cloudflare Pages Edit access across the selected account, expiring December 3, 2027. Created that token and saved its value only as the encrypted CLOUDFLARE_API_TOKEN secret in GitHub environment 5572-claremont-production. The existing main-only branch rule and account variable remain in place. No credential value entered chat, repository files, or local source files. Cleared the temporary browser variable and clipboard after storage.

Reran the failed job in Actions run47244383501. The job passed in38seconds. Cloudflare lists production deployment507d32f2-b55b-4c7c-928a-6559f1ab8939 as success at5:43PMPacific onDecember3, with94uploadedfiles and the main commit's message. Read its deployment details and uploaded asset list. LiveHistory contains32events; the1878atlas image completes at1536naturalwidth. This confirms automatic publication using the new GitHub secret. The static output matches the previously reviewed fortieth edition, with no changes to History or public assets during credential repair. Updated README to record working automatic deployment, token scope/expiration, and the stopped research automation.
