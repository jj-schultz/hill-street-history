# Red outlines on location maps

User rule, December 3, 2026: “For every map that shows the location, show a red outline of the lot or the house on the map.” Saved in root AGENTS.md and persistent preference note. Apply to the selected Claremont site, including geographical aerial views. Never invent a parcel registration or outline a whole subdivision as if it were the current lot.

## Current published status — December 3, 2026 at 2:04 PM Pacific

All twelve distinct location views currently displayed have red outlines: ten historical-map/aerial SVGs, the modern county parcel diagram, and the lidar-derived terrain map. Historical registrations are labeled approximate unless the red line traces the lot drawn on the historical sheet. The 1965 aerial now has an approximate modern lot outline and inset on both History and Land & place.

The unregistered 1931 frame is retained privately rather than displayed as a location view. Its flight catalog remains linked, and the public text explains that coverage of this property has not been confirmed. Its image-index point is not a footprint. Finding a demonstrably covering earlier frame remains research work; the unsupported hypothesis that the lot falls outside this frame has not been published as fact.

## Initial draft inventory — superseded by releases below

- Modern parcel SVG: source updated to red outline; not yet republished. County APN 14-1258-57 geometry is authoritative for this diagram.
- New terrain: 2 km USGS 1 m DEM crop successfully retrieved using HTTP ranges. Preview has the county polygon projected to EPSG:26910 in red. `render_terrain.py` reproduces the preview. Not yet in public output.
- 1950 Sanborn house detail: lot outline can be traced along the map’s property lines, approximately (164,385), (650,376), (650,588), (165,595) in the 1000x1044 public image. Review the tracing at full resolution before publication. The house itself is also identifiable if a footprint outline is clearer.
- 1950 block excerpt: derive the same polygon through the crop transform, not a separate guess. House detail is IIIF region pct:44,12,18,16 on the full 2400x2820 view, resized to1000. Block excerpt starts at full-view(1090,125), width1110,height1500, resized to1000.
- 1915 Claremont Oaks: current parcel is part of lot12, not all of lot12. Assessor map confirms its west100ft portion. Candidate approximate outline in the2400x1599 derivative runs (708,181)→(943,181)→(943,274)→(708,274). Check north/south offsets against assessor scan and county polygon before publishing.

## Initial unresolved inventory — superseded by releases below

- 1911 Sanborn full sheet and block excerpt: future-lot position needs a documented registration using street corners and the later parcel. Do not infer it from the changing creek bends.
- 1868 Vernon Park: blockQ relationship is verified by1915plat, but exact modern lot placement has not been registered.
- 1857 Peralta ranchos full map and Temescal detail: regional only; precise parcel position unresolved. A visible red lot outline will need a defensible registration and probably an inset at this scale.
- 2014 watershed map: register known street intersections to the modern parcel; add a scaled lot polygon, with an inset if necessary.
- 1931 and1965 aerials: image centers are indexed near the site, but frame registration remains unresolved. Use multiple stable road intersections and check independent residuals before drawing a small lot outline.

External links to unmodified original documents remain source citations. Preserve original scans privately and generate separate annotated display assets. Update captions to explain red outlines and any approximate alignment. Review the full History page and all six pages before the next publication. Latest verified public edition: December3,1:17PM Pacific; do not claim these drafts are live.


## Published outline update — December 3, 1:44 PM Pacific

Eight self-contained annotated SVGs are now displayed:1857full/detail,1868VernonPark,1911full/block,1915ClaremontOaks,and1950house/block. ModernparcelSVG isred;newUSGSterrain map uses the actual county polygon inred. Originals moved to sources/public-map-originals, outsidepublicoutput; originalarchival external links retained. Captions explicitly distinguish approximate modern overlays from historical lot lines.

1857alignment: CityofBerkeley HistoricMapsPhotosMapServer layer14 georeferences the same map. SIFTfit to countycopy:521inliers,483distinctreferencepointlocations,104held-outcorrespondences,median1.04px,95thpercentile2.38px. Transferfull→detail:1869inliers,median0.26px,95thpercentile0.87px. These residuals check image-copy alignment, not the municipality’s absolute geographic accuracy; all lot positions remain labeledapproximate.

1911uses printedscale1.5pixels/foot (0–150feet≈224.4pixels), Forest/Claremontstreetintersection, and the countyparcel’sstreetbearing. 1868uses Forest/Telegraphstreettie and originalblockQgeometry, with approximatealignmentexplicit. 1915outlinesonlythewesternportionoflot12.1950tracesexistinglotlinesandtransfersidenticalpointsintoblockexcerpt. Geometryandcontrolsareinmap-outline-manifest.json,map-outline-extra.json,andmap-outline-control-validation.json.

Remaining: watershedandtwoaerials. Watershedcandidateintersectionsgave3.75pxfourthcontrolresidual,butvisualfreewaycheckdidnotcorroborateit; candidatewasREJECTED andnotpublished. Existingunoutlinedwatershedimageisretainedpendingbetteralignment. Aerialfitsfrommodernand1996referencesfailed; a1965→1931fitwith13nominalinlierswasdegenerate(only4distinctreferenceand2distincttargetlocations),explicitlyREJECTED. Neveruseitsnear-zeroheld-outresidualasvalidation. Noaerialoutlinepublished.

### Watershed outline published, December 3, 2026

Accepted an approximate orientation overlay after isolating the PDF's gray street vectors from its gold drainage lines. Earlier affine controls had mistaken drainage or nearby streets for junctions and were rejected. Final model is a similarity transform (no shear) between geocoded Claremont/College and Forest/Claremont street junctions, with county parcel coordinates projected in EPSG:26910. Scale 0.154175 px/m agrees with the printed approximately154px 1000m bar. Surrounding Alcatraz/Ashby junctions check the correct street grid but show several pixels of cartographic/picking discrepancy; no independent parcel accuracy is established. Lot topology is east of Claremont, south of Forest, north of freeway. This generalized regional map is unsuitable for asserting a creek crossing or a surveyed lot boundary. Accepted JSON retains controls, matrix, offset, projected polygon and limitations. Added self-contained SVG with red polygon, leader and clearly approximate inset; original PNG moved to private source originals. Both History and Land&place captions explain limits. Two aerial frames remain pending and are not represented as completed outline work.

### 1965 aerial outline published, December 3, 2026 at 2:04 PM Pacific

Manual affine alignment uses three identified junctions on the original photograph: Claremont/College, Forest/Claremont and College/Chabot. Modern public geocoder coordinates are projected to EPSG:26910. Control picks, centered affine matrix, source/native dimensions and county ring are retained in sources/aerial-1965-manual-registration.json. Independent Claremont/Chabot check differs0.62reviewpx; College/Birch differs5.39reviewpx. These residuals and the non-orthorectified image limit the result to approximate orientation, not parcel surveying or exact historic footprint placement. The red polygon overlays the unchanged reduced photograph and includes an enlarged inset. Inset is at lower right to preserve the date/frame identifiers along the upper margin. Source TIFF and unannotated derivatives remain private. Full-source links remain available.

Automated1931registration attempts were rejected: croppedRootSIFT similarity5inliers; mirrored4; geographicallyguidedhomography8nominalinliersincluding a duplicate location. These are insufficient to verify a frame footprint. No speculative1931lot outline was drawn. Retaining the frame privately prevents an unverified image being presented as a property view while investigation continues.
