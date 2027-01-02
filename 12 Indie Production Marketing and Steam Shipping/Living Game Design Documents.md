---
title: Living Game Design Documents
tags: [gdd, interview, questionnaire, startup, анкета, интервью, опросник, вопросы, design-document, диздок, документация, решения]
status: local-guidance
---

<!-- tldr:start -->
- Match GDD weight to project phase: start with a 5-8 question Core Brief for prototypes and jams, maintain a concise living doc for vertical slices, and reserve deep questionnaires strictly for full production requests.
- Keep one source of truth via links, and clearly separate proposals, accepted decisions, built behavior, and verified evidence.
<!-- tldr:end -->

# Living Game Design Documents

## Proportional Kickoff Discovery | GDD interview

Lightweight living docs beat heavyweight Waterfall GDDs (see [[Indie Production Discipline Warmup and Finishing Games]]). Pick the tier that matches the current milestone:

| Tier | Best For | Scope |
| --- | --- | --- |
| **1. Prototype Brief** (default) | Rapid prototypes, jams, new experiments | 5-8 core questions: player fantasy, core verb, win/fail loop, camera/scale, visual anchor, target platform/constraints, v1 done-line |
| **2. Vertical Slice Living Doc** | Active indie demos, multi-system slices | Core loop, key systems, Art Direction Brief (palette, references, out-of-style bounds), UX/audio rules, open questions |
| **3. Full Production Spec** (optional) | Large narrative/multi-chapter games or explicit request | Modular deep-dive question bank covering full arc, endings, networking, localization, budgets, and acceptance criteria |

1. Read all supplied materials first and never re-ask settled facts. For direct prototyping requests, state assumptions concisely and start building without blocking on a questionnaire.
2. When running a brief or deep dive, ask short thematic groups, allow "N/A", "defer", or "decide within bounds", and separate confirmed facts, agent proposals, open items, and delegated choices. Silence never approves major scope shifts.
3. Author a project-specific **Visual Direction / Art Bible** (see [[Visual Identity and Aesthetic Boards]]) instead of locking projects to a fixed 6-style catalog. Honor `UNITY_STYLE_LIBRARY` only when explicitly supplied by the user.
4. The 93-question Russian template [GDD.ru.md](../_tools/templates/GDD.ru.md) is **strictly optional** - use it only when the user explicitly requests a full Russian production GDD interview.

For an active Unity project lacking equivalent docs, scaffold `GameDocumentation/GameVision.md` only when actually implementing (never on read-only checks):
`python3 ${UNITY_ART_VAULT:-$HOME/Documents/UnityArtVault}/_tools/project_memory.py "/path/to/game" --create GameVision`

## Feature Card | Design brief

Record goal, observable behavior, inputs, cost/risk, world response, cancellation, failure state, and verification criteria, plus a brief rationale for why this approach won. For ideas, a hypothesis plus experiment is enough; for built features, link the scene, asset settings, and latest test evidence. Never present an agent proposal as an approved requirement.

## Decision Log Example | Decision log

| Field | Example |
| --- | --- |
| ID and status | `DEV-02`, accepted for vertical slice |
| Decision | Keep manual threshold entry and panel selection active |
| Rationale | Lets players hesitate or retreat upon hearing an audio cue |
| Alternative | Auto-boarding removes the threshold choice |
| Dependencies | Door sensor, input map, save/load, audio, lighting |
| Verification | Trigger call, step back, wait for close, re-summon cleanly |
| Revisit trigger | Playtesters repeatedly miss arrival signal |

## Maintenance | Maintenance

When a rule changes, trace linked hints, tests, save schemas, and bug notes; update the single primary entry and cross-links rather than duplicating summaries. Keep "implemented" distinct from "verified in build/Play Mode," and leave unresolved conflicts visible. See [[Persistent Project Memory]] and [[Systemic Content and Mechanics Matrices]].

**Xkoster examples** · [Purpose of a design doc, 49:19](https://youtu.be/89bhqEnBrFQ?t=2959) · [Finish plan, 2:02](https://youtu.be/9OE7e9-UXD4?t=122)

Methodology and checks adapted for UnityArtVault; external links point to attributed observations rather than Unity specifications.
