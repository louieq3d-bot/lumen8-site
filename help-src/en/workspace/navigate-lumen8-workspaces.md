---
title: "Navigate Lumen8 workspaces"
description: "Learn how to switch between Lumen8 product workspaces and use the shared shell, map, detail panel and system status."
product: lumen8
lang: en
section: workspace
slug: navigate-lumen8-workspaces
status: needs-review
check_markers: 26
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Navigate Lumen8 workspaces

Lumen8 provides separate product workspaces within a common application shell. Switch from Home using the product wheel or product cards, then use the shared header, module rail, command palette and detail panel to navigate.

## Available product workspaces

The **Platform** tab presents a product wheel and a card for each product. The workspaces include:

- **Village** for rural electrification analysis.
- **Behavioral Twin** for household and community behaviour.
- **Utility** for utility-scale solar and storage design.
- **Telco** for tower sites, tariffs and lead screening.
- **Maritime** for vessel traffic, berth calls and shore power.
- **Agri** for field boundaries and agricultural indicators.
- **Agrivoltaics** for crop, climate and energy modelling. [CHECK: is this workspace label and capability summary visible to customers?]
- **Grow** for controlled-environment crop design. [CHECK: is this workspace label and capability summary visible to customers?]
- **Aqua** for aquaculture design, simulation and market analysis. [CHECK: is this workspace label and capability summary visible to customers?]
- **Hydro** for catchment analysis, scheme design and finance. [CHECK: is this workspace label and capability summary visible to customers?]
- **Geothermal** for prospect screening and economics.
- **Wind** for wind resource, turbine siting and energy yield. [CHECK: is this workspace label and capability summary visible to customers?]
- **Supply Chain** for sourcing, landed cost, purchase orders and shipments.
- **Finance** for project funding, lender matching and investment analysis. [CHECK: is this workspace label and capability summary visible to customers?]
- **Portfolio** for portfolio cockpit views. [CHECK: is this workspace label and capability summary visible to customers?]
- **Jarvis** for voice, commands, conversations and product navigation. [CHECK: is this workspace label and capability summary visible to customers?]

Select a product in the wheel or its card to open that workspace. The selected product appears in the large central diorama, with its category, description and key capabilities beside it.

## Before you start

Switch workspaces from Home using the product wheel or product cards. Some tools require you to select a village, site or other record first.

## Switch between workspaces

1. Open **Home** using the **HOME** rail button, the header **SYSTEMS** chip or the **go home** command.
2. Open the **Platform** tab.
3. Select a product in the product wheel or on its product card.
4. To open another product, return to **Home** and select it.

The **Continue** list on Home records the products you have opened, newest first. Select an entry to return to that product.

## Use the application shell

The application header is available in product workspaces, while Home has no header menu. It contains the home control, product menus and **SYSTEMS** status. The module rail provides access to platform products and Home.

Some products provide their own header menu rows:

- **Telco**
- **Marine**
- **Agri**
- **Wind**
- **Geothermal**

Each product menu keeps its controls in two rows. [CHECK: the exact controls shown in each product menu are not described.]

## Find and open major tools

Press **Ctrl+K** to open the **command palette**. Use it to access major tools and modules. Jarvis can also open products, run studies and answer questions in natural language.

Press **/** to focus search.

Common product tools include:

- **Village** study and engineering workflows. [CHECK: are these command-palette command names and groupings confirmed?]
- **Agrivoltaics** modelling, comparison and reporting. [CHECK: are these command-palette command names and groupings confirmed?]
- **Grow** design, crop growth, energy, finance and reporting. [CHECK: are these command-palette command names and groupings confirmed?]
- **Aqua** farm design, simulation, validation and export. [CHECK: are these command-palette command names and groupings confirmed?]
- **Hydro** screening, design, cost, finance and reporting. [CHECK: are these command-palette command names and groupings confirmed?]
- **Geothermal** screening, economics and dossier export. [CHECK: are these command-palette command names and groupings confirmed?]
- **Maritime** port investigation, berth design, operations and business case. [CHECK: are these command-palette command names and groupings confirmed?]
- **Supply Chain** sourcing, landed cost, purchase orders, shipping and evidence. [CHECK: are these command-palette command names and groupings confirmed?]
- **Behavioral Twin** and **Finance** analysis tools. [CHECK: are these command-palette command names and groupings confirmed?]

## Work with the map and detail panel

Many map-based workspaces share a map area and a detail panel.

1. Select a map feature or record.
2. Review its information in the detail panel.
3. Press **Esc** to close the open detail panel or other panel.
4. Select **Skip to detail panel** or **Skip to map** to move directly between these areas.

The village detail panel provides the **OVERVIEW**, **ECONOMICS**, **INTELLIGENCE**, **GRID**, **CLIMATE**, **REGULATORY**, **TELCO**, **MARITIME** and **AGRI** tabs.

Some workspaces open supporting tools in modal dialogs rather than in the main detail panel. These include comparison, engineering, finance and export tools.

## Change the map view

Use these keyboard shortcuts to change the basemap:

- **S** for satellite.
- **C** for streets.
- **T** for topography.
- **D** for dark.

Press **R** to reset the map.

The Village workspace also provides filters, bookmarks and layer controls. You can save a set of filters, sizing settings and map layers as a saved view.

## Compare records and open supporting tools

The Village workspace provides a compare control and a **Compare Villages · side-by-side** dialog. [CHECK: is record comparison available in every workspace, and is this control behaviour customer-visible?]

Other useful shortcuts include:

- **B** for bookmarks.
- **C** for compare.
- **P** for PDF.
- **?** for help.

[CHECK: the exact availability and behaviour of these shortcuts within each workspace are not described.]

## Use System status

Open **Home** and select **System** to review:

- Overall platform state.
- Service and API health.
- Product capabilities affected by a degraded or unavailable service.
- Server and external API topology.
- Response times and recent request information.

The header status chip checks system status once a minute. It changes from **SYSTEMS OK** to a degraded state when a dependency is impaired. The **System Map** shows the browser, application server, supporting services and outside data APIs.

## Find your work

Open **My work** on Home to review:

- Products you opened and when.
- Village bookmarks and notes.
- Saved views.
- Data kept in the browser.
- Available document types.
- Engineering runs stored on the server.
- A starting point for a new study.

**My work** reads from browser and server storage rather than sample data. An empty section explains how to add an item.

## Tips

- Use the **command palette** when you know the tool but not its product location.
- Use **Home → My work** to return to recent work.
- Check **SOURCE** and **DATA** before interpreting data in the Agri workspace.
- Check **System** when a product is unavailable or shows stale information.
- Press **Esc** to close an open detail panel or other panel.

## If something goes wrong

- If a workspace does not open, return to **Home** and select it from the product wheel or a product card.
- If a village-specific tool is unavailable, select a village first and reopen the tool.
- If figures or layers look stale, check **Home → System**, then review the source freshness shown by the relevant workspace.
- If you cannot find a saved item, check **My work** for the corresponding section and its empty-state guidance.
- If a keyboard shortcut does not work, open the command palette. [CHECK: is the command palette an available fallback for every keyboard shortcut?]

## Related

- [Get started with Lumen8](../getting-started/get-started-with-lumen8.md) [CHECK: verify this documentation link target.]
- [Choose and compare villages](../getting-started/choose-and-compare-villages.md) [CHECK: verify this documentation link target.]
- [Explore village map layers](../how-to/explore-village-map-layers.md) [CHECK: verify this documentation link target.]
- [Ask a village question](../how-to/ask-a-village-question.md) [CHECK: verify this documentation link target.]
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md) [CHECK: verify this documentation link target.]
