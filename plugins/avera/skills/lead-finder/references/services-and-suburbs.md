# Services and suburbs

## Service → Google categories

Pass the category ids to `business_data_business_listings_search` (up to 10). Use the search term for the Maps top 3 hook (`"[term] [suburb]"`). If a service isn't listed, run the listings search with no categories and a `title` filter, or rely on Google's local results view.

| Service said | Search term | Category ids | GHL Business category |
|---|---|---|---|
| landscaper, landscaping | landscaper | landscaper, landscape_designer | Trades: home jobs |
| concreter, concreting | concreter | concrete_contractor | Trades: home jobs |
| electrician, sparky | electrician | electrician, electrical_installation_service | Trades: home jobs |
| plumber | plumber | plumber, gasfitter | Trades: home jobs |
| painter | painter | painter, painting | Trades: home jobs |
| fencing | fencer | fence_contractor | Trades: home jobs |
| carpenter, decking | carpenter | carpenter, deck_builder | Trades: home jobs |
| tiler | tiler | tile_contractor | Trades: home jobs |
| roofer, roofing | roofer | roofing_contractor | Trades: home jobs |
| plasterer | plasterer | plaster_contractor | Trades: home jobs |
| air con, HVAC | air conditioning | air_conditioning_contractor, hvac_contractor | Trades: home jobs |
| arborist, tree lopping | arborist | tree_service, arborist_service | Home services |
| builder | builder | builder, home_builder, construction_company | Trades: builder and commercial |
| excavation, earthmoving | excavation | excavating_contractor, earth_works_company | Trades: builder and commercial |
| cabinet maker, joinery | cabinet maker | cabinet_maker, kitchen_remodeler | Trades: builder and commercial |
| cleaner, cleaning | cleaner | house_cleaning_service, cleaning_service | Home services |
| mowing, gardener | gardener | gardener, lawn_care_service | Home services |
| handyman | handyman | handyman | Home services |
| massage, physio, counselling | (as said) | massage_therapist, physiotherapist, counselor | Health and wellness |
| dance, fitness, classes | (as said) | dance_school, gym, yoga_studio | Classes and community |
| cafe, bakery, shop | (as said) | cafe, bakery, store | Walk-in shop |

## Suburb centres (approximate)

Use these as `location_coordinate` = `lat,lng,radius_km`. Default radius 10 km in Geelong suburbs, 15 km for towns, 20 km for rural areas. For a suburb not listed, take the coordinates of the first matching listing or search `[suburb] VIC coordinates`.

| Suburb | Lat | Lng | Radius |
|---|---|---|---|
| Geelong | -38.1499 | 144.3617 | 8 |
| Geelong West / Newtown | -38.146 | 144.342 | 8 |
| Belmont / Highton | -38.174 | 144.327 | 8 |
| Grovedale / Waurn Ponds | -38.205 | 144.325 | 8 |
| Armstrong Creek / Mount Duneed | -38.234 | 144.355 | 8 |
| Lara | -38.023 | 144.406 | 10 |
| Corio / Norlane / Bell Park | -38.085 | 144.350 | 8 |
| Leopold | -38.190 | 144.464 | 8 |
| Torquay / Jan Juc | -38.331 | 144.326 | 12 |
| Anglesea | -38.408 | 144.186 | 15 |
| Lorne | -38.541 | 143.976 | 20 |
| Ocean Grove / Barwon Heads | -38.268 | 144.508 | 10 |
| Drysdale / Clifton Springs | -38.168 | 144.568 | 10 |
| Portarlington / Queenscliff | -38.190 | 144.655 | 12 |
| Bannockburn / Teesdale | -38.045 | 144.140 | 15 |
| Winchelsea | -38.243 | 143.989 | 20 |
| Colac | -38.340 | 143.585 | 20 |
| Bacchus Marsh | -37.675 | 144.438 | 15 |
| Ballarat | -37.562 | 143.850 | 15 |
| Werribee | -37.900 | 144.660 | 10 |

Big radii around Geelong pull in Melbourne's west and the Mornington Peninsula, so keep them tight and run neighbouring suburbs separately.
