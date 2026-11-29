---
title: "Explore a behavioural twin"
description: "Learn how to simulate agents, inspect behaviour, and compare predicted and observed indicators in a behavioural twin."
product: lumen8
lang: en
section: how-to
slug: explore-a-behavioural-twin
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Explore a behavioural twin

The **Digital Twin** module provides a behavioural simulation of a village. You can run household and community agent simulations, inspect the reasoning and actions behind each result, and compare predicted conditions with observed indicators.

The reference twin is **Desa Serubeba** in Nusa Tenggara Timur, with 481 households and 128 persona agents. Village identity and registry fields come from the official PLN village registry. Behavioural series are synthetic, and the EMS is a simulator rather than a meter.

## Before you start

- Open the **Digital Twin** module.
- The workspace opens the full-depth reference twin, **Desa Serubeba**.
- The **ENGINE** chip shows whether the inference engine is online or offline.
- If the engine is offline, MIRA uses a recorded transcript and PULSE uses fixture answers. Other views continue to work from static data.

## Run a household and community simulation

1. Open **MIRA**.
2. Choose a simulation month. The available range is **M01** to **M12**.
3. Select a demo speed:
   - **Demo · fast** uses 4 live agents.
   - **Standard** uses 12 live agents.
   - **Full live** runs all 128 agents and takes around 80 seconds.
   - **Replay only** uses recorded data.
4. Select **RUN TICK ▸**.
5. Review the agent segments in **AGGREGATES**. Each segment identifies the action selected by one persona agent, such as consume, trade, attend, plant, harvest, communicate or defer.
6. Check the **ENGINE** chip while the tick runs. The panel reports **LIVE**, **REPLAY** or **SYNTHETIC**, depending on the data source used.

The **PULSE** dock runs in both directions. It can answer a household question using village data and can ask a question whose typed response is added to the calibration dimensions.

## Inspect agent behaviour

1. Open **MIRA**.
2. Select **RUN TICK ▸**.
3. Review the four model inputs:
   - **A Agent state**
   - **B Memory recall**
   - **C Graph neighbourhood**
   - **D World state**
4. Review the **REASONING STEP**, including the model name, temperature and token counter.
5. Review the four model outputs:
   - **E Typed action**
   - **F Memory write**
   - **G Graph write**
   - **H State delta**
6. Select an agent segment to inspect its chosen action.
7. Open **▲ RAW ENGINE** to review live requests to `/api/twin/mira`.
8. Select **COPY CURL** to copy a request for the agent on stage.

The **MIRA** view also shows whether memory recall and graph writes have been stored. If there is no live inference, the panel states that it is running from the transcript.

## Inspect the knowledge graph

1. Open **GRAPH**.
2. Review the synthetic village lattice, including its nodes, edges and strata.
3. Use **STRATA** to review the node types and their counts.
4. Review the listed relationships, including kinship, located_at, owns, employs, member_of and witnessed relations.
5. Select a household in the **Dive into a household…** picker.
6. Review its two-hop neighbourhood and the relationship between household, assets, people, livelihoods and institutions.

The graph is a synthetic structural model. It is not a record of real people.

## Compare predictions with observed conditions

### Review calibration

1. Open **CALIBRATION**.
2. Select **PLAY 12 MONTHS ▸**.
3. Choose an indicator in **DIMENSION**.
4. Compare the **PREDICTED TRAJECTORY VS OBSERVED SIGNAL** with the P10–P90 envelope.
5. Review **ENVELOPE VS M01** to see how the plausible range has narrowed.
6. Review **RESIDUAL NORM DECAY** and the point where the residual crosses the 0.18 threshold.
7. Check the attribution strip. It either explains what is attributable or displays **Not attributable** with a reason.
8. Review the **HOLD-OUT BACK-TEST** card for in-sample error, held-out error, degradation, confidence–error correlation and the weakest dimensions.

A residual norm below 0.18 changes the twin’s state to **PRODUCTION-TRUSTED**. A twin above the threshold remains **CALIBRATING**.

### Review indicators

1. Open **INDICATORS**.
2. Review all 14 indicator dimensions across six domains.
3. Compare **PREDICTED**, **OBSERVED**, **VARIANCE** and **CONFIDENCE** for each row.
4. Check each indicator’s observation source and cadence.
5. Use **STATUS** to distinguish indicators that are **Ahead**, **On track** or **Behind**.

An indicator is ahead when its variance is above 5 per cent and behind when it is below minus 5 per cent. Variance shows movement relative to the twin’s forecast. It does not by itself establish that the mini-grid caused the change.

## Review signed monthly results

1. Open **DELTA**.
2. Select the reporting month.
3. Review the residual, state, payload size and provenance.
4. Select **VERIFY SIGNATURE**.
5. Confirm that the Ed25519 signature is valid for the displayed payload.
6. Select **FLIP A BYTE & RETRY** to test the tamper check.
7. Select **SHOW THE EXACT CANONICAL BYTES THAT WERE SIGNED** to inspect the signed payload.
8. Review the excluded data under **Never crosses the perimeter**.
9. Check the attribution and tranche-release conditions.

A valid signature verifies the displayed bytes. It does not turn a synthetic series into a measured observation.

## Tips

- Use **CALIBRATION** to understand how closely the twin tracks its observed series.
- Use **INDICATORS** to identify where the forecast and observation differ.
- Use **DELTA** to check the integrity of the published monthly result.
- Treat **Ahead** and **Behind** as monitoring claims unless an impact claim is supported by a counterfactual.
- Check the provenance chip before using a number in a report: **LIVE**, **REPLAY** or **SYNTHETIC**.

## If something goes wrong

- If the **ENGINE** chip shows unreachable, **MIRA** will run from the transcript and **PULSE** will use fixture answers.
- If the browser has no speech recognition engine, both speech stages remain fixtures.
- Browser speech recognition supports Indonesian (`id-ID`). It cannot accurately represent Kupang Malay or Rote.
- If the EMS endpoint is unreachable, **TELEMETRY** shows **EMS endpoint unreachable** and draws no data.
- If a scope filter appears, remember that **Scope enforcement is advisory**. It filters the browser view and records access; it is not access control.

## Related

- [Build a utility digital twin](../how-to/build-a-utility-digital-twin.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
- [Glossary](../reference/glossary.md)
- [Frequently asked questions](../reference/faq.md)
