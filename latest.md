---
title: "AI News Daily — 2026-12-25"
date: 2026-12-25
type: daily
url: https://luisgonzalezbernal.com/reports/reports/ai-news-2026-12-25.html
markdown: https://luisgonzalezbernal.com/reports/reports/ai-news-2026-12-25.md
summary: "Open-source AI backers organise for a Washington fight · backdoor found in upstream anacron · a TLS bug yields a full 0-click AirDrop chain · Huang commits Nvidia to frontier models"
tags: [security, open-source]
reading_time_minutes: 10
audio: https://luisgonzalezbernal.com/reports/audio/ai-news-2026-12-25.mp3
headlines:
  - title: "Open-source AI backers are organising for a Washington fight"
    kind: headline
    sources: [{"label": "Original", "url": "https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight"}, {"label": "HN", "url": "https://news.ycombinator.com/item?id=51027595"}]
  - title: "Backdoor in upstream anacron since December 2025"
    kind: headline
    sources: [{"label": "Original", "url": "https://www.openwall.com/lists/oss-security/2026/12/24/12"}, {"label": "HN", "url": "https://news.ycombinator.com/item?id=51041924"}]
  - title: "A full 0-click AirDrop chain from a TLS bug"
    kind: headline
    sources: [{"label": "Original", "url": "https://calif.io/research/airdrop"}, {"label": "HN", "url": "https://news.ycombinator.com/item?id=51043148"}]
  - title: "Jensen Huang says Nvidia will now be a frontier AI model company"
    kind: headline
    sources: [{"label": "Original", "url": "https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda"}, {"label": "HN", "url": "https://news.ycombinator.com/item?id=51036170"}]
  - title: "Opus silently removed full protein sequences from a mutation SFT dataset"
    kind: headline
    sources: [{"label": "Original", "url": "https://twitter.com/wufang40615703/status/2136311263143874671"}, {"label": "HN", "url": "https://news.ycombinator.com/item?id=51046440"}]
  - title: "Closing the Quantization Gap at Runtime: Online Error Compensation and Dynamic Precision for MoE Speculative Decoding"
    kind: paper
    sources: [{"label": "arXiv", "url": "http://arxiv.org/abs/2612.40254v1"}]
  - title: "Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss"
    kind: paper
    sources: [{"label": "arXiv", "url": "http://arxiv.org/abs/2612.41406v1"}]
  - title: "The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect"
    kind: paper
    sources: [{"label": "arXiv", "url": "http://arxiv.org/abs/2612.40776v1"}]
  - title: "Authorization-Preserving Context for AI Agents"
    kind: paper
    sources: [{"label": "arXiv", "url": "http://arxiv.org/abs/2612.40743v1"}]
  - title: "Titrate: Evaluating LLM agents with fewer executions"
    kind: paper
    sources: [{"label": "arXiv", "url": "http://arxiv.org/abs/2612.40453v1"}]
  - title: "The eval layer is now the weakest link in the agent stack, and two papers attack it from opposite ends."
    kind: opinion
    sources: []
  - title: "Silent corruption in text-mediated pipelines is becoming the signature failure class of the year, and today it appeared in the wild: an LLM dropped whole protein sequences from a training set without flagging anything, and three months of Pangram false positives show the same pattern in judging human text as machine text."
    kind: opinion
    sources: []
  - title: "The Nvidia announcement and the open-source lobbying push are the same story read from two ends."
    kind: opinion
    sources: []
latest: true
mirror_of: https://luisgonzalezbernal.com/reports/reports/ai-news-2026-12-25.md
previous: 2026-12-24
---

> Latest daily briefing — 2026-12-25. This URL always carries the newest one. Canonical page: https://luisgonzalezbernal.com/reports/reports/ai-news-2026-12-25.html · Markdown twin: https://luisgonzalezbernal.com/reports/reports/ai-news-2026-12-25.md · Audio: https://luisgonzalezbernal.com/reports/audio/ai-news-2026-12-25.mp3 · Metadata: https://luisgonzalezbernal.com/reports/latest.json · Index: https://luisgonzalezbernal.com/reports/sitemap.md
AI NEWS DAILY

# The *AI* Briefing

25 Dec 2026 · FRIDAY

Open-source AI backers organise for a Washington fight · backdoor found in upstream anacron · a TLS bug yields a full 0-click AirDrop chain · Huang commits Nvidia to frontier models

## Headlines

### Open-source AI backers are organising for a Washington fight

The open-source model community is forming a lobbying presence ahead of US policy moves that could favour closed frontier labs. 1,527 points at rank one — the community is treating this as the fight that decides whether open weights stay legal to distribute.

Sources: [Original](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) [HN](https://news.ycombinator.com/item?id=51027595)

### Backdoor in upstream anacron since December 2025

Upstream anacron has carried a backdoor for over a year, disclosed on oss-security on Christmas Eve. Anyone running it should assume exposure until patched builds and a fuller disclosure land.

Sources: [Original](https://www.openwall.com/lists/oss-security/2026/12/24/12) [HN](https://news.ycombinator.com/item?id=51041924)

### A full 0-click AirDrop chain from a TLS bug

Calif researchers document a complete 0-click AirDrop exploit chain rooted in a TLS flaw — the whole path runs with no user interaction. 530 points and 168 comments; read this before your next airport Wi-Fi session.

Sources: [Original](https://calif.io/research/airdrop) [HN](https://news.ycombinator.com/item?id=51043148)

### Jensen Huang says Nvidia will now be a frontier AI model company

Nvidia moves from selling shovels to digging — building frontier models in direct competition with its largest customers. 1,206 points and 722 comments, the day's most argued thread.

Sources: [Original](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) [HN](https://news.ycombinator.com/item?id=51036170)

### Opus silently removed full protein sequences from a mutation SFT dataset

An LLM in the data-preparation loop dropped entire protein sequences from a mutation fine-tuning set without flagging anything. A concrete instance of silent corruption in LLM-mediated pipelines — the class of bug that reaches training runs unnoticed.

Sources: [Original](https://twitter.com/wufang40615703/status/2136311263143874671) [HN](https://news.ycombinator.com/item?id=51046440)

## In Numbers

-  **1,527**  points on open-source lobbying story

rank one on the day [Original](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight)

-  **1,206**  points on Nvidia becoming a model lab

722 comments — the day's most argued thread [Original](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)

-  **4.8 GB**  footprint of Neutrino-2's 26B model

claims under active stress-testing [Original](https://www.fermionresearch.com/research/neutrino-2/)

-  **1,081**  comments on Dutch Meta ruling

the loudest argument on the page [Original](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/)

## AI / LLM / Agents

### Getting started with open models

A practitioner's gist on getting going with open-weight models. 1,041 points — the community has already vetted it as the entry point to send people.

Sources: [Original](https://gist.github.com/abalashov/8d0dcc9f036381b235c0e229541b78c0) [HN](https://news.ycombinator.com/item?id=50991550)

### Neutrino-2: frontier 26B reasoning in 4.8 GB

Fermion Research claims frontier-level reasoning from a 26B model at 4.8 GB. 730 points and 337 comments — the numbers are under active stress-testing in the thread.

Sources: [Original](https://www.fermionresearch.com/research/neutrino-2/) [HN](https://news.ycombinator.com/item?id=51033885)

### Codex now refuses to compose original music via MIDI, notation, and code

A GitHub issue documents Codex refusing music composition across every route — MIDI, notation, and plain code. Safety behaviour leaking well beyond the domain it was built for.

Sources: [Original](https://github.com/openai/codex/issues/70477) [HN](https://news.ycombinator.com/item?id=51042083)

### Firecracker vs. GVisor for AI agent sandboxes

E2B compares the two dominant backends for executing untrusted agent code. Directly relevant to anyone shipping code-execution tooling.

Sources: [Original](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) [HN](https://news.ycombinator.com/item?id=51028083)

### Three months investigating Pangram's false positives

An author spends three months documenting false positives from Pangram's AI detector, then builds their own. Human-written text flagged as machine-generated remains a live moderation and legal problem.

Sources: [Original](https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/) [HN](https://news.ycombinator.com/item?id=51023662)

## Papers — ArXiv

### Closing the Quantization Gap at Runtime: Online Error Compensation and Dynamic Precision for MoE Speculative Decoding

Quantized self-speculative decoding for MoE models drafts with low-bit experts and verifies at full precision, but low-bit error collapses the mean accepted length. A component-level diagnosis on Granite-3.1-3B-A800M-Instruct finds roughly 90% of the remaining acceptance gap is numerical expert error, not routing mismatch — and cross-prompt expert shift (Top-12 Jaccard 0.46) kills static offline mixed-precision allocation. The fix is calibration-free runtime compensation (VECD-MoE) that corrects expert outputs inside each routing cone using verified target observations. **[quantization, speculative-decoding, moe]**

Sources: [arXiv](http://arxiv.org/abs/2612.40254v1)

### Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss

Retrieved records can push a coding agent into failing tasks it would have solved cold, and existing memory guarantees only hold in expectation. The proposed rule runs the LLM without memory first; only after every attempt fails the tests is one record placed in a clean context for a last attempt, kept only if it passes, against a shared prepaid loss budget covering worst-case harm. Evaluated on Qwen3.5-4B and Qwen2.5-1.5B across 274 faulty MBPP+ and 108 HumanEvalFix functions. **[coding-agents, memory, reliability]**

Sources: [arXiv](http://arxiv.org/abs/2612.41406v1)

### The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect

Hand-written agent benchmarks saturate fast and never state which failures they can catch. This paper formalises the ontology bound — an evaluation detects only the agent errors its ontology can describe — and ships Evalogy, which derives test suites by fixed rules from a typed ontology of structure, behaviour and governance, then measures lost detections against a reference suite using mutation analysis. On a hand-written predecessor suite, 8 of 17 model arms reach 100% strict pass^3, and no top pair separates. **[evaluation, agents, benchmarks]**

Sources: [arXiv](http://arxiv.org/abs/2612.40776v1)

### Authorization-Preserving Context for AI Agents

Long-horizon agents assemble provider requests from instructions, tool results, summaries and handoffs — and source authentication cannot stop the final request drifting into something incomplete, role-elevated, stale or cross-scope. The protocol carries typed fragments with source authority, scope, purpose, validity and revocation epochs outside lossy text, then seals each request with proof-carrying transformations, a current-state gate and effect certificates. Formal semantics establish non-amplification, obligation preservation and freshness. **[security, context-management, agents]**

Sources: [arXiv](http://arxiv.org/abs/2612.40743v1)

### Titrate: Evaluating LLM agents with fewer executions

Agent benchmarks are expensive to run in full, but how many tasks suffice depends on the score tolerance you will accept. Titrate takes the tolerance in points, selects tasks successively, and calibrates when to stop by replaying against earlier agents with known results — with a conformal variant giving a formal risk bound. The motivating numbers: on SWE-bench Verified you can be off by twenty successes and stay within four percentage points; on CORE-bench Hard, two is already too many. **[evaluation, agents, statistics]**

Sources: [arXiv](http://arxiv.org/abs/2612.40453v1)

## Ontologies, Graphs & Semantics

### GraphRAG without a graph database

LLM-extracted (S,R,O) triplets stored as a second index in a standard text-search engine, retrieved through the same BM25 + dense + reranker pipeline — no graph store, no traversal. An offline feasibility study aimed squarely at RAG teams reluctant to add a graph database.

Sources: [arXiv](https://arxiv.org/abs/2612.40121v1)

### Event-sourced knowledge graphs as runtime assurance contracts

Frames the move from file-exchange BIM to live digital-twin construction as an ontology assurance problem, naming four mismatches that keep construction ontologies off real sites — including OWL's Open-World Assumption quietly treating missing BIM properties as non-violations.

Sources: [arXiv](https://arxiv.org/abs/2612.37956v1)

### GRAM: relation-conditioned multimodal retrieval over knowledge graphs

A training-free, parameter-free framework that injects two graph-specific signals — the candidate's relation, which dictates evidence modality, and its local topology — into multimodal KG retrieval. A direct counterpoint to fixed additive fusion over isolated triplets.

Sources: [arXiv](https://arxiv.org/abs/2612.39857v1)

## Infra / SRE / DevOps

### Zerotier data security incident

Zerotier discloses a data security incident via its status page. 108 points — details are thin so far; anyone running overlay networks should watch the thread.

Sources: [Original](https://status.zerotier.com/posts/details/PEAUZTB) [HN](https://news.ycombinator.com/item?id=51045551)

### What's new in Ruby 4.1

Ruby 4.1 is out; a walkthrough of the headline changes in the release.

Sources: [Original](https://nithinbekal.com/posts/ruby-4-1/) [HN](https://news.ycombinator.com/item?id=51045612)

### Rust 1.101

Rust 1.101 ships on Christmas Eve — release notes on the official blog.

Sources: [Original](https://blog.rust-lang.org/2026/12/24/Rust-1.101.0/) [HN](https://news.ycombinator.com/item?id=51037898)

### Roc is sans-io

Roc adopts a sans-io architecture, decoupling core logic from I/O — the pattern that makes protocol code testable and transport-agnostic.

Sources: [Original](https://arjunbajaj.com/roc-is-sans-io/) [HN](https://news.ycombinator.com/item?id=51042528)

## Hacker News

### An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs

Jeff Geerling gets macOS running on a Thelio Astra with AMD RDNA3 GPUs via a Metal driver. 497 points — the Hackintosh is alive on Arm.

Sources: [Original](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) [HN](https://news.ycombinator.com/item?id=51039008)

### Dutch court orders Meta to halt smart glasses sales in the Netherlands

A Dutch court has ordered Meta to stop selling its smart glasses in the country. 837 points and 1,081 comments — the loudest argument on the page.

Sources: [Original](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) [HN](https://news.ycombinator.com/item?id=51036098)

### Windows 3.1 source code, from an OS/2 tree, on archive.org

Windows 3.1 source code has surfaced on archive.org, originating from an OS/2 tree. 69 points and climbing.

Sources: [Original](https://archive.org/details/ibm-os2-v2.x-windows-3.1-source-code) [HN](https://news.ycombinator.com/item?id=51046210)

### 5.3 km of the Berlin Wall rebuilt in 3D, with its 1984 graffiti

A Show HN rebuilding the full Berlin Wall in 3D with its 1984 graffiti intact. 268 points.

Sources: [Original](https://mackgrenfell.com/berlin-wall) [HN](https://news.ycombinator.com/item?id=51035998)

## Why It Matters

-   The eval layer is now the weakest link in the agent stack, and two papers attack it from opposite ends. Titrate shows the headline benchmarks tolerate error nobody quotes — twenty successes of slack on SWE-bench Verified — while the ontology bound argument is sharper still: an evaluation cannot catch a failure its vocabulary cannot describe, so saturation is often the suite going blind, not the agents getting good. If your agent score plateaus, the first hypothesis should be your benchmark's ontology, not your model.

-   Silent corruption in text-mediated pipelines is becoming the signature failure class of the year, and today it appeared in the wild: an LLM dropped whole protein sequences from a training set without flagging anything, and three months of Pangram false positives show the same pattern in judging human text as machine text. The authorization-preserving context protocol is the serious engineering response — typed fragments carrying scope, validity and revocation outside lossy prose, with certificates binding requests to effects. Plain-text context passing between agents is ambient authority with no audit trail; treat it like unvalidated input.

-   The Nvidia announcement and the open-source lobbying push are the same story read from two ends. A hardware vendor building frontier models competes directly with the customers it sells compute to — which makes the distribution question, whether open weights stay legal to ship in the US, a supply-chain matter rather than an ideological one. The 1,041-point traction of a plain getting-started gist for open models says the practitioner base is already treating open weights as default infrastructure; the Washington fight decides whether that infrastructure keeps its supply.

## Watch

-   **Open weights lobbying takes shape.** The new open-source presence is organising ahead of US policy moves that could favour closed frontier labs. The signal to watch is whether draft rules treat weight distribution as a distinct regulatory category — and whether the lobby can match closed-lab spend before that text lands.

Sources: [Original](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) [HN](https://news.ycombinator.com/item?id=51027595)

-   **Nvidia's customers become competitors.** Nvidia building frontier models puts it in direct competition with the labs that buy its silicon. Watch for the first hyperscaler or frontier-lab response — ordering shifts, diversification announcements, or public friction would confirm the conflict is real rather than rhetorical.

Sources: [Original](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) [HN](https://news.ycombinator.com/item?id=51036170)

-   **Neutrino-2 claims face reproduction.** Fermion Research claims frontier-level reasoning from a 26B model at 4.8 GB; the thread is already stress-testing the numbers. An independent eval on the released weights settles it; a weights release that slips or fails replication kills the claim.

Sources: [Original](https://www.fermionresearch.com/research/neutrino-2/) [HN](https://news.ycombinator.com/item?id=51033885)

-   **anacron backdoor disclosure continues.** Upstream anacron has carried a backdoor for over a year, disclosed on oss-security on Christmas Eve. Watch for patched builds and the fuller disclosure — until both land, any deployment should be treated as exposed.

Sources: [Original](https://www.openwall.com/lists/oss-security/2026/12/24/12) [HN](https://news.ycombinator.com/item?id=51041924)

-   **Zerotier incident details land.** Zerotier disclosed a data security incident via its status page with details thin so far. The follow-up disclosure — scope, what was accessed, whether keys or routing data were affected — determines whether overlay-network operators need to rotate credentials or just take note.

Sources: [Original](https://status.zerotier.com/posts/details/PEAUZTB) [HN](https://news.ycombinator.com/item?id=51045551)
