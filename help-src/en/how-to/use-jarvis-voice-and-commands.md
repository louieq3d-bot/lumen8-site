---
title: "Use JARVIS voice and commands"
description: "How to give JARVIS typed or spoken commands in Lumen8, choose a recognition route, and navigate to modules and views."
product: lumen8
lang: en
section: how-to
slug: use-jarvis-voice-and-commands
status: needs-review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Use JARVIS voice and commands

JARVIS is the voice assistant inside Lumen8. You can type commands or speak them. It can open modules, navigate to products and views, read the current screen, explain visible information, and work with controls shown on screen.

## Before you start

JARVIS uses several inputs for voice:

- A self-hosted recogniser is preferred.
- The browser's own recognition is a fallback.
- An offline recogniser is available through the local laptop microphone route.

Voice processing may require microphone access. If the browser blocks access, allow the microphone for `127.0.0.1` in its permission prompt or site controls, then try again.

## Use text commands

1. Open the **Command palette**.
2. Enter a command or question.
3. Review the proposed action when confirmation is required.
4. Respond with **Yes** when you want JARVIS to proceed.

You can also use the command palette to open modules and views. For example, choose **Mode: Mission Control** to open Mission Control.

Useful text requests include:

- "open mission control"
- "go home"
- "take me to maritime"
- "open the village map"
- "read the screen"
- "summarise what I am looking at"
- "compare two villages first, and I'll keep that evidence in focus for the next question."
- "select a village"
- "look it up online"

Commands with one clear interpretation are handled directly. Ambiguous requests are passed to the language engine.

## Use voice commands

1. Open JARVIS.
2. Allow microphone access if your browser requests it.
3. Wait for the microphone indicator to show that listening is active.
4. Speak your request.
5. Review any proposed action and say **Yes** if required.

For example, you can say:

- "take me to maritime"
- "give me a tour"
- "open the engineering studio"
- "read the screen"
- "select a village"
- "rotate it thirty degrees"
- "show me 3 pm"

The command ribbon shows what JARVIS heard and what action it performed.

## Control browser recognition

You can choose how spoken commands are recognised in JARVIS settings.

### Use self-hosted recognition

Choose **Self-hosted** recognition when available. This route uses the self-hosted listening service and does not require browser speech recognition.

### Use browser recognition

Choose **Browser recognition**. The interface warns that audio is sent to the browser vendor. If browser recognition is unavailable, typed commands and spoken responses remain available.

### Use the offline laptop microphone

Choose the offline recognition option when you want local transcription through the laptop microphone route.

If the microphone cannot be opened:

1. Check that a microphone is connected or enabled in your operating system's sound settings.
2. Check the browser's site permissions.
3. Allow microphone access for `127.0.0.1` if requested.
4. Try the microphone action again.

## Control JARVIS during speech

- Short sounds such as coughs, bumps or murmurs only pause JARVIS. Speech resumes where it stopped.
- Say **Stop**, **Shut up**, **Be quiet**, **Enough**, **Hold on**, **Wait**, **Pause** or **Cancel** to stop it.
- Say **Go on**, **Continue** or **Carry on** to resume.
- A new request spoken over JARVIS replaces the current response.
- Say **Forget my voice** to stop recognising only your voice.
- Say **Only my voice** to restrict spoken commands to your voice.

JARVIS ignores its own voice when it is picked up by the microphone.

## Navigate to modules

You can navigate with typed or spoken requests.

### Use a direct request

Say or type:

- "take me to maritime"
- "go to the Agri PV module"
- "open the village map"
- "take me to the Aquaculture studio"
- "open the supply chain module"
- "go home"

JARVIS opens the named product and follows its registered module route.

### Use a product step or view

Ask for the named step, tab or view. For example:

- "go to step eight"
- "open the economics tab"
- "open the twin fleet view"
- "open the dossier"
- "go to the 3D view"

If a view is inside a step, JARVIS first reaches the step and then opens the view.

### Use the keyboard

Press **Ctrl+K** to open the command palette. Select **Mode: Mission Control** to open Mission Control.

Press **Ctrl+M** to open Mission Control from anywhere in the app.

## Read and change what is on screen

Ask JARVIS to:

- "read the screen"
- "summarise what I am looking at"
- "what am I looking at?"
- "select a village"
- "select a random site"
- "set clearance at 4 m"
- "set the tilt to 25"
- "run the design"
- "show economics"

JARVIS gives visible controls temporary handles, such as `c1`, `c2` and `c3`. You can refer to a control by its handle or by the words shown on it.

Screen-changing actions proposed by the language engine require your confirmation. A deterministic command that directly expresses your instruction can run without a separate model-generated confirmation.

## Use online research

JARVIS asks before it searches the public web. Say or type:

- "look it up online"
- "find the answer online"

Respond with **Yes** when prompted. JARVIS then uses the search results as the basis for its answer and lists the sources.

## If something goes wrong

### I did not catch a command

Wait until the offline microphone indicator appears, then speak again. You can also type the command.

### The microphone is blocked

Allow microphone access for `127.0.0.1` in the browser permission prompt or site controls. Then try again.

### No microphone was detected

Connect or enable the laptop microphone in your operating system's sound settings.

### Speech recognition is unavailable

Use another recognition option. Typed commands and spoken responses remain active.

### The spoken response is not playing

If the voice service does not respond, the reply remains on screen. The next reply can try the voice service again.

### The wrong action ran

Stop JARVIS and repeat the request with the module, step or control name. JARVIS does not report an action as completed unless the action tool confirms that it changed the screen.

## Related

- [Ask a village question](../how-to/ask-a-village-question.md)
- [Compare project scenarios](../how-to/compare-project-scenarios.md) [CHECK: is this help-centre page available and supported?]
- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
