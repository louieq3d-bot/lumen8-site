---
title: "Save and share a village view"
description: "Save filters, bookmarks and comparisons, then share a village view through named views or a deep link."
product: lumen8
lang: en
section: how-to
slug: save-and-share-a-village-view
status: review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Save and share a village view

Use filters, bookmarks, comparison lists, named views and village deep links to organise the Village energy map and share a selected view.

## Before you start

Open the Village energy map. Its module button is **DESA**, and its route is `#/analyst`.

## Use filters to define a view

1. Enter a village, regency or province name in **Search village / province / lat,lon**.
2. To move directly to coordinates, enter latitude and longitude in the same search field.
3. Adjust the filters as needed:
   - **Only unelectrified**
   - **UNELEC HH**
   - **ELEC %**
   - **TOPOGRAPHY**
   - **PRIORITY TIER**
   - **PROVINCES**
4. To clear every filter, use **Reset filters**.

The map, lists and charts update to show the filtered results.

## Bookmark a village

1. Select a village to open its dossier.
2. Press **B**, or select **Bookmark (B)** in the dossier.
3. Find the village under **BOOKMARKS** in the sidebar.

You can remove the bookmark from the same dossier controls. [CHECK: The exact control label for removing a bookmark is not specified.]

## Build a comparison list

1. Select a village.
2. Press **C**, or select **Add to compare (C)**.
3. Repeat this for each village you want to compare.
4. Select **Open compare view** to view the list side by side.

The comparison list holds up to 8 villages. [CHECK: The exact procedure for removing a village from the comparison list is not specified.]

## Save a shareable view

1. Set the map, filters and selected village as required.
2. Open **Views** from the header menu.
3. Save the current filter, mode and compare configuration as a named view. [CHECK: The exact save controls and confirmation steps are not specified.]

Use **Views** to reopen named filter, mode and compare snapshots.

## Share a village deep link

Copy the address from the browser after selecting a village. The link preserves the current search, filters and selected village.

You can also open a village directly with this route:

```text
#/village/<village-id>
```

Replace `<village-id>` with the village’s numeric identifier. [CHECK: The exact steps for copying the URL from the interface are not specified.]

## Tips

- Use **Open compare view** after adding at least one village to the comparison list.
- Use **Reset filters** before creating a new broad view if previous filters are still active.
- Select a village before opening **Genesis** or **Engineering**, because both require a selected village.
- Use **Views** to reopen named filter, mode and compare snapshots.

## If something goes wrong

- If a shared link does not reopen the expected view, check that the copied address contains the village route and current filters.
- If **Open compare view** is unavailable, confirm that a village has been added to the comparison list.
- If bookmarked or saved items do not appear, check that the correct village or view is selected. [CHECK: No additional recovery steps are specified.]

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
- [Navigate in three dimensions](../how-to/navigate-in-three-dimensions.md)
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
