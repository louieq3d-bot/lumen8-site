---
title: "Get started with Lumen8"
description: "Learn how to open Lumen8, choose a product, navigate its main views, search for places and use the command palette."
product: lumen8
lang: en
section: getting-started
slug: get-started-with-lumen8
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Get started with Lumen8

Lumen8 is a browser-first decision platform for rural electrification across 8,493 unelectrified Indonesian villages. It opens on a Home page that lists every product, then opens the workspace for the product you choose.

## Before you start

Open Lumen8 through your organisation's deployment. [CHECK: whether a hosted deployment is provided to customers]

For a local deployment, the full stack runs at `http://localhost:8787/`. The full stack supports the 3D twin and engineering exports. The static-only entry point does not support these features.

## Opening Lumen8

1. Open Lumen8 in your browser.
2. The landing page appears at a bare or unknown address.
3. You can also return to Home through the **HOME** rail button or the header **SYSTEMS** chip.
4. Home opens in the `home` router mode. It has no map or header menu.
5. Choose **Platform**, **My work** or **System**.

## Choosing a workspace or product

### Platform

**Platform** contains the product wheel. Fifteen dioramas stand on one ring inside a watch-style bezel.

- The product at 12 o’clock is selected. A colour arc marks its sector, and its model stands in the middle on a pedestal of its own colour.
- The copy beside the wheel gives the product’s category, one-line description and three things it does.
- The wheel turns one product at a time. Hovering over the wheel or copy holds it in place. Selecting a product stops the turn.
- Hovering over a product makes it rise and grow. The selected product grows further.
- The large model is animated. People walk, vehicles and boats move, energy runs and steam rises.

A strip below the wheel shows continue, health and numbers. Every product also appears as a card.

To open a product, select it on the wheel or its card. It opens in the same workspace as its rail button.

### Product rail

Products are grouped on the **module rail** in the application header. Each rail button opens the matching product.

Home records each mode change. The **Continue** list on Home shows products you opened, newest first.

### My work

**My work** lists information held by this browser and the server, including:

- The product you last used and the products you opened, with their last-used times.
- Bookmarked villages and notes written in a village’s detail panel.
- Saved views containing filters, sizing and map layers.
- Engineering packages stored on the server.
- A one-click start for a new study.
- What each product keeps in this browser and the documents the platform can produce.

These items come from persisted browser state, product stores and the engineering-run store. Empty sections explain how to populate them.

### System

The **System** tab shows the status of the services and data sources used by the platform. It includes:

- The overall state, service counts, median response and slowest responses.
- What each product can do with its current services.
- A topology diagram of the browser, application server, supporting services and external data APIs.
- Services grouped by host, with response times and recent checks.
- The last hour of structured application-server requests, including 4xx and 5xx responses and response times.

The header **SYSTEMS** chip polls the status endpoint once a minute. It turns amber or red when a service is degraded or down.

## Navigating the main views

Lumen8 provides these primary views:

| View | Purpose |
|---|---|
| `#/analyst` | Default four-panel analyst workspace |
| `#/mission` | Full-screen Mission Control cockpit |
| `#/field` | Mobile-optimised field view |
| `#/village/:id` | Village profile for the selected village |

The application shell includes an application header, command palette, detail panel, filters and bookmarks. It also provides **Skip to detail panel**, **Skip to map** and **Skip to module rail** for keyboard users.

### Keyboard shortcuts

| Key | Action |
|---|---|
| `/` | Focus search |
| `Ctrl+K` | Open command palette |
| `Ctrl+M` | Open Mission Control |
| `Ctrl+F` | Open Field mode |
| `R` | Reset map |
| `S` | Satellite basemap |
| `M` | Streets basemap |
| `T` | Topo basemap |
| `D` | Dark basemap |
| `B` | Bookmark |
| `C` | Compare |
| `P` | PDF |
| `?` | Help |
| `Esc` | Close panel |

## Using search

Press `/` to focus search. Its placeholder is **Search village / province / lat,lon**.

Village search matches village names. Province names are also matched, so entering a province name is the quickest way to filter the screen.

[CHECK: are regency, household range, unelectrified range, minimum peak sun hours and bounding-box filters available in the current visible search UI?]

Exact village matches appear first. A misheard name returns the closest real names and marks them as fuzzy matches. Because village names can repeat across provinces, several results may match. Check how many there are and which provinces and regencies they belong to before choosing one.

In the Utility workspace, the place search accepts a pasted `lat, lon` coordinate and offers **Go to lat, lon**.

## Using the command palette

Press `Ctrl+K` to open the command palette. It provides one place to reach products, map layers, panels and actions.

Available actions include:

- Opening a product by name.
- Switching the basemap.
- Toggling villages, grid, irradiance and roads.
- Opening a detail panel on a tab.
- Opening the economics, engineering, Genesis or roadmap panels.
- Focusing a village or clearing the selection.

[CHECK: whether the command palette lists all of these actions in the current build]

You can also ask JARVIS to perform supported actions by voice or command.

## If something goes wrong

- If **System** reports that the engineering server is not reachable, stored runs appear once the server responds.
- If the request log is unavailable, Home states that the request log is not available from that application server.
- If displayed information may be stale, check its source in the map layers and filters, then confirm platform health in **System**.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
