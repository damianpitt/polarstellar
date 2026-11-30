# PolarStellar

> **Open-source Stellar network intelligence.**\
> Navigate, inspect, trace, and understand the Stellar network from your desktop.

---

## Project Status

**Idea status:** Locked\
**Implementation status:** Pre-alpha 0.0.33 with acceptance safeguards for exports and local evidence saves, account authority/sponsorship and activity inspection, bounded multi-hop graphs with local time/type filters and separate path-payment/merge evidence and chronological timelines, checked transaction-result enrichment and live operation effects, optional SQLite cache, CSV/JSON export, asset inspection/discovery with exact filters and pagination, searchable saved investigations with offline resource/transaction/graph/timeline comparison, read-only contract/RPC events with pinned specification declarations, candidate event interpretations with named unions/Results/errors and muxed account identity, explicit storage-key reads and deterministic/live-checked Stellar Asset Contract links, local account/asset/contract watchlists with bounded batch refresh, snapshot-pair comparison, filters and portable JSON transfer, and portable native build validation\
**Project name:** PolarStellar\
**Primary category:** Open-source desktop blockchain scanner / explorer / investigation toolkit\
**Primary network:** Stellar\
**Smart contracts:** Soroban\
**Primary implementation language:** Python\
**UI framework:** PySide6 / Qt\
**Initial platform focus:** Linux-first, cross-platform from day one

---

# 1. Name and Identity

## PolarStellar

The name **PolarStellar** is a wordplay combining:

- **Polestar** — the North Star, historically used for navigation and orientation.
- **Stellar** — the blockchain network the application is dedicated to.

The metaphor is deliberate:

> **PolarStellar helps users navigate the Stellar network.**

This gives the project a strong identity that is both technical and visual. It naturally supports themes of:

- navigation,
- orientation,
- discovery,
- tracing,
- mapping,
- network topology,
- stars,
- compass points,
- orbit,
- coordinates,
- graph exploration.

### Suggested positioning

**PolarStellar**\
*Open-source Stellar network intelligence.*

Alternative supporting line:

> Navigate, inspect and trace the Stellar network from your desktop.

---

# 2. Product Vision

PolarStellar should **not** be designed as a generic clone of an existing browser-based block explorer.

The stronger idea is a:

> **Desktop Stellar investigation and network intelligence tool.**

A user should be able to paste an:

- Stellar account address,
- transaction hash,
- asset,
- issuer,
- Soroban contract ID,

and progressively inspect what is happening around it.

The project should combine the convenience of a block explorer with the workflow of a network-analysis tool.

A useful mental model is:

> **Wireshark for Stellar**

rather than:

> another StellarExpert-style explorer.

The application should prioritize:

- investigation,
- progressive discovery,
- structured decoding,
- local analysis,
- counterparties,
- asset flows,
- relationship graphs,
- transaction interpretation,
- Soroban contract inspection,
- local export and annotation.

---

# 3. Core User Experience

A user should be able to:

1. Launch PolarStellar.
2. Paste a Stellar address, transaction hash, asset, or contract ID.
3. Get a clear overview immediately.
4. Inspect balances, trustlines, assets, operations, payments, and transactions.
5. Decode individual Stellar transactions into understandable operations.
6. Identify important counterparties.
7. Expand relationships into an interactive graph.
8. Trace flows through the network.
9. Inspect Soroban contracts and events.
10. Export useful data locally.
11. Optionally retain investigation data in a local SQLite database.

---

# 4. Why Stellar Is a Good Fit

Stellar exposes a relatively structured ledger model with first-class concepts such as:

- accounts,
- balances,
- assets,
- trustlines,
- payments,
- transactions,
- operations,
- offers,
- trades,
- ledgers,
- sponsorships,
- signers,
- thresholds,
- Soroban contracts,
- Soroban events.

Unlike Ethereum, where much application meaning is reconstructed from contract calls and logs, Stellar exposes many financial and account actions as explicit ledger operations.

That makes it particularly suitable for a polished desktop scanner.

---

# 5. Stellar Transaction Model

A key design decision is that **operations must be first-class UI objects**.

A Stellar transaction can contain multiple operations.

Example:

```text
Transaction
 ├─ Operation 1: payment
 ├─ Operation 2: change trust
 ├─ Operation 3: manage sell offer
 └─ Operation 4: set options
```

The UI should therefore never reduce a transaction to only:

- hash,
- sender,
- recipient,
- amount.

Instead, PolarStellar should explain the actual operation sequence.

Example transaction view:

```text
TX 2af9...13ce

SUCCESS
Ledger #59483720
Fee: 0.00004 XLM
Operations: 4

1  CHANGE TRUST
   USDC:G...

2  PAYMENT
   2,500 USDC
   GABC → GXYZ

3  MANAGE SELL OFFER
   500 USDC → XLM

4  SET OPTIONS
   Signer added
```

This should become one of the defining UX strengths of the application.

---

# 6. Stellar Data Sources

PolarStellar should use a layered data architecture rather than depending on one API.

The three major sources are:

1. **Stellar RPC**
2. **Horizon**
3. **Hubble**

A local **SQLite index/cache** should sit above them.

---

# 7. Stellar RPC

## Role

Stellar RPC should be considered the **modern primary foundation** for new development.

Use it for:

- current ledger state,
- recent transactions,
- ledger entries,
- Soroban contracts,
- contract state,
- contract events,
- real-time or near-real-time network data.

It is especially important for modern Stellar because Soroban support belongs here rather than in the older Horizon-centric model.

## Important limitation

RPC should not be treated as a full historical analytics database.

Its typical use is recent/current network access rather than indefinite historical indexing.

Therefore PolarStellar should progressively build its own local model where useful.

---

# 8. Horizon

## Role

Horizon remains extremely useful because it provides convenient, parsed REST resources.

Typical account-oriented endpoints include concepts equivalent to:

```text
/accounts/{address}
/accounts/{address}/transactions
/accounts/{address}/operations
/accounts/{address}/payments
/accounts/{address}/effects
/accounts/{address}/offers
/accounts/{address}/trades
```

Horizon is particularly useful for quickly implementing:

- account lookup,
- balances,
- transaction history,
- payments,
- operations,
- offers,
- trades,
- account activity.

It can also be useful for streaming account activity.

Example live-monitor concept:

```text
Watching account G...
─────────────────────

12:03:14  +2,400 USDC
12:05:02  -800 XLM
12:05:02  path payment
12:08:41  trustline created
12:11:03  contract invocation
```

## Architecture rule

The UI should **not** depend directly on Horizon.

Horizon should sit behind a provider/service abstraction so it can be replaced or complemented without changing the GUI.

---

# 9. Hubble

## Role

Hubble should power **deep historical analytics**.

It provides access to Stellar historical data through BigQuery and is suitable for questions such as:

- historical counterparties,
- transaction volume by month,
- asset history,
- trustline history,
- DEX interaction history,
- account creation lineage,
- total incoming versus outgoing flows,
- long-term activity patterns,
- historical account behavior.

Possible UI section:

```text
Address: GCKF....

[ Overview ]
[ Activity ]
[ Assets ]
[ Network ]
[ Historical Analysis ]
```

Historical Analysis could contain:

```text
Top counterparties
Transaction volume by month
Assets historically held
Trustline history
DEX interaction history
Total incoming/outgoing XLM
Activity heatmap
```

## Usage philosophy

Do not use Hubble for every screen refresh.

It is best used selectively for expensive or historical analysis.

---

# 10. Local Data Layer

PolarStellar should include **SQLite** as its local persistence layer.

Possible uses:

- cache fetched accounts,
- cache transactions,
- cache operations,
- store graph edges,
- retain watchlists,
- retain investigation history,
- store local labels,
- store notes,
- avoid repeat API calls,
- progressively build a user-local index.

Conceptually:

```text
Remote RPC / Horizon / Hubble
              │
              ▼
        ingestion layer
              │
              ▼
           SQLite
              │
      ┌───────┴────────┐
      │                │
   accounts            tx
   assets              operations
   contracts           edges
   labels              notes
```

This local-first element should become increasingly important as the project matures.

---

# 11. Data Provider Abstraction

The backend should avoid coupling the rest of the app to a specific API.

Conceptual interface:

```python
class StellarDataProvider:
    async def get_account(...):
        ...

    async def get_transaction(...):
        ...

    async def get_ledger(...):
        ...

    async def get_contract(...):
        ...

    async def get_events(...):
        ...
```

Internally, requests can be routed to:

```text
RPC
    → current ledger
    → recent transactions
    → contract state
    → contract events
    → ledger entries

Horizon
    → parsed account history
    → payments
    → operations
    → offers
    → trades

Hubble
    → large historical analytics

SQLite
    → local cache
    → retained investigations
    → labels
    → derived relationships
```

---

# 12. Recommended Technology Stack

## Core

```text
Python
PySide6 / Qt
SQLite
NetworkX
httpx
qasync
py-stellar-base
PyQtGraph
```

### Python

Primary application language.

Reasons:

- excellent fit for blockchain/data tooling,
- readable and inspectable source,
- strong Stellar SDK support,
- fast development,
- strong data-analysis ecosystem,
- simple local scripting and inspection.

### PySide6 / Qt

Primary desktop GUI framework.

Reasons:

- polished native desktop experience,
- mature widgets,
- strong table and model/view support,
- Linux/macOS/Windows support,
- significantly higher visual ceiling than minimal Python GUI toolkits,
- appropriate for data-heavy desktop applications.

### SQLite

Local application database.

### NetworkX

Graph construction and graph analysis.

Use it for:

- degrees,
- shortest paths,
- connected components,
- neighbor discovery,
- centrality,
- relationship analysis,
- topology computations.

Do **not** rely on NetworkX itself for polished rendering.

### QGraphicsScene / QGraphicsView

Recommended for rendering interactive network graphs inside Qt.

### PyQtGraph

Useful for conventional charts such as:

- account activity over time,
- asset balance history,
- transaction volume,
- inflow/outflow,
- activity frequency.

### httpx

Async HTTP requests.

### qasync

Asyncio integration with Qt.

### py-stellar-base

Main Stellar Python SDK layer.

---

# 13. Qt Widgets vs QML

## Initial decision: Qt Widgets

Start with **Qt Widgets**, not QML.

Recommended building blocks:

```text
QWidget
QMainWindow
QTableView
QTreeView
QGraphicsView
QGraphicsScene
QSplitter
QDockWidget
QTabWidget
QLineEdit
QStackedWidget
```

Reasons:

- everything stays primarily in Python,
- straightforward maintenance,
- excellent for data-heavy applications,
- mature model/view framework,
- less architectural complexity.

QML can be introduced later if a specific UI area benefits from:

- animation,
- custom visual transitions,
- highly bespoke presentation.

It should not be required for V0.1.

---

# 14. Development Platform

## Development machine

Primary development can happen on **macOS**.

Recommended environment:

```text
macOS
   ↓
VS Code / Cursor
   ↓
Python 3.x
   ↓
uv
   ↓
PySide6
   ↓
GitHub
```

The application itself should remain platform-neutral.

---

# 15. Platform Strategy

## Linux-first, cross-platform

PolarStellar should have a strong open-source/Linux identity while remaining available on:

- Linux,
- macOS,
- Windows.

Suggested initial Linux targets:

- Ubuntu 24.04,
- Debian 12.

Linux makes sense as the identity platform because:

- open-source users are a natural audience,
- blockchain/network tooling has a strong Linux user base,
- it differentiates PolarStellar from proprietary desktop crypto applications,
- it fits the project's technical identity.

However, cross-platform support should be part of the architecture from day one.

---

# 16. Dependency Management

Use **uv**.

Local development setup should be as simple as:

```bash
git clone https://github.com/damianpitt/polarstellar
cd polarstellar

uv sync
uv run polarstellar
```

Goals:

- fast installation,
- reproducible environments,
- clean dependency management,
- low friction for local setup and independent forks.

---

# 17. Packaging

Suggested outputs:

```text
PolarStellar

Linux
├── AppImage
├── Flatpak
└── .deb later

macOS
├── .app
└── DMG

Windows
└── MSI / installer
```

Possible packaging tools:

- Briefcase
- PyInstaller

Important consideration:

Cross-platform builds generally need to be produced on the corresponding operating system rather than relying on a single local machine to create every target.

This is a strong use case for **GitHub Actions**.

---

# 18. GitHub Strategy

The repository should be public from the beginning.

Possible repository naming:

```text
polarstellar
```

or under an existing organization:

```text
<organization>/polarstellar
```

The public repo should emphasize:

- clean architecture,
- source accessibility,
- screenshots,
- strong README presentation,
- clear roadmap,
- open-source identity,
- easy install instructions.

---

# 19. Suggested Repository Structure

```text
polarstellar/
│
├── pyproject.toml
├── README.md
├── LICENSE
│
├── src/
│   └── polarstellar/
│       │
│       ├── app/
│       │   ├── main.py
│       │   └── window.py
│       │
│       ├── stellar/
│       │   ├── rpc.py
│       │   ├── horizon.py
│       │   ├── hubble.py
│       │   ├── parser.py
│       │   ├── providers.py
│       │   └── models.py
│       │
│       ├── analysis/
│       │   ├── flows.py
│       │   ├── counterparties.py
│       │   ├── assets.py
│       │   ├── graph.py
│       │   └── heuristics.py
│       │
│       ├── storage/
│       │   ├── database.py
│       │   ├── repositories.py
│       │   └── models.py
│       │
│       ├── ui/
│       │   ├── account_view.py
│       │   ├── tx_view.py
│       │   ├── asset_view.py
│       │   ├── contract_view.py
│       │   ├── graph_view.py
│       │   └── components/
│       │
│       └── resources/
│           ├── icons/
│           └── styles/
│
└── tests/
    ├── test_rpc.py
    ├── test_horizon.py
    ├── test_parser.py
    ├── test_graph.py
    └── test_storage.py
```

This can evolve later, but the separation between:

- data acquisition,
- parsing,
- analysis,
- persistence,
- UI

should be maintained.

---

# 20. Main Application Navigation

Conceptual layout:

```text
┌────────────────────────────────────────────────────────────┐
│  ✦ POLARSTELLAR                    Mainnet ●    Settings   │
├───────────────┬────────────────────────────────────────────┤
│               │                                            │
│  SEARCH       │   ACCOUNT                                  │
│               │                                            │
│  Overview     │   GD7K...P1R                               │
│  Activity     │   ─────────────────────────────            │
│  Assets       │                                            │
│  Operations   │   4,281 XLM       12,522 USDC             │
│  Graph        │                                            │
│  Contracts    │   Account age       4.2 years              │
│               │   Transactions      8,492                  │
│               │   Counterparties     231                   │
│               │                                            │
│               │   RECENT ACTIVITY                          │
│               │                                            │
│               │   ↓  2,400 USDC        GABC...             │
│               │   ↑    580 XLM         GXYZ...             │
│               │                                            │
└───────────────┴────────────────────────────────────────────┘
```

Likely major sections:

- Search
- Overview
- Activity
- Assets
- Operations
- Payments
- Transactions
- Network / Graph
- Contracts
- Historical Analysis
- Watchlist
- Local Notes
- Export

---

# 21. Account View

An account page should include:

## Identity

- account address,
- sequence number,
- account age when derivable,
- home domain where available,
- flags,
- thresholds,
- signers,
- sponsorship information.

## Balances

Example:

```text
ASSETS

XLM                 2,483.21

USDC                12,419.00
Issuer              GA5...
Trust limit         100,000
Authorized          ✓

AQUA                 8,330
Issuer              GB...
```

## Activity

- recent transactions,
- recent payments,
- recent operations,
- recent trades,
- offers,
- contract interactions.

## Network summary

- unique counterparties,
- strongest counterparties,
- inflow/outflow,
- first activity,
- latest activity,
- total interaction count.

---

# 22. Asset and Trustline Analysis

Stellar assets should be treated as first-class objects.

The scanner should understand:

- XLM,
- issued assets,
- asset code,
- issuer,
- trustline,
- trust limit,
- authorization status,
- account exposure,
- transfers,
- trading activity.

Possible future asset screen:

```text
USDC

Issuer: G...
Type: issued Stellar asset

Account balance
Trustline status
Historical transfers
Top counterparties
DEX interactions
Related offers
```

---

# 23. Soroban Support

Modern PolarStellar should support Soroban from early in its roadmap.

The scanner should recognize that:

```text
G... = Stellar account
C... = Soroban contract
```

A contract view could contain:

```text
Contract
────────────────────────

ID
CABC....

Wasm hash
...

Functions
transfer(...)
balance(...)
mint(...)

Recent events
...

Storage
...

Interacting accounts
...
```

Potential data areas:

- contract metadata,
- WASM reference/hash,
- events,
- storage,
- recent invocations,
- interacting accounts,
- decoded function calls when possible.

---

# 24. The Killer Feature: Trace

The strongest differentiator should be **interactive network tracing**.

A user pastes an address and PolarStellar derives relationships around it.

Example:

```text
            Exchange A
                │
          14,000 USDC
                ▼
            GDX...
          /     │      \
         /      │       \
    GABC       GDEF     GXYZ
   36% flow    22%      13%
       │
       ▼
   Contract C...
```

Possible derived metrics:

- top counterparties,
- first-hop recipients,
- first-hop senders,
- second-hop relationships,
- incoming/outgoing ratio,
- unique counterparties,
- asset flows,
- DEX interactions,
- contract interactions,
- account age,
- transaction frequency.

This is the feature that turns PolarStellar from a block explorer into a network-intelligence tool.

---

# 25. Interactive Graph

Recommended graph behavior:

```text
double click node      → investigate account
right click            → copy address
shift click            → add to investigation
mouse wheel            → zoom
drag node               → reposition
hover                   → account summary
```

Additional possible interactions:

- collapse branch,
- expand one hop,
- expand all counterparties,
- filter by asset,
- filter by date,
- filter incoming/outgoing,
- highlight path,
- highlight contracts,
- highlight exchanges or locally labeled accounts,
- hide low-volume edges,
- save graph locally.

Use:

- **NetworkX** for graph logic,
- **QGraphicsScene/QGraphicsView** for visual rendering.

---

# 26. Visual Direction

PolarStellar should look polished and modern, but not like a generic neon crypto application.

## Suggested visual style

- dark charcoal background,
- white/light text,
- restrained Stellar-inspired blue/purple accents,
- strong typography,
- clean spacing,
- high-density information without clutter,
- subtle borders,
- minimal gradients,
- restrained animation.

The network graph can be the visually dramatic part.

Avoid:

- excessive neon,
- generic cyberpunk clichés,
- gratuitous glassmorphism,
- overly colorful token dashboards,
- visual noise.

The aesthetic should communicate:

> technical, investigative, precise, open-source, professional.

---

# 27. Icon Direction

PolarStellar should have a distinct technical/navigation visual identity.

Unlike animal-based application branding, this project should revolve around:

- North Star,
- compass,
- orbital path,
- network,
- navigation,
- coordinates,
- nodes,
- directional geometry.

Possible conceptual mark:

```text
        ◆
       ╱│╲
     ╱  │  ╲
   ─────●─────
     ╲  │  ╱
       ╲│╱
        ◆
```

The final icon should be much more simplified than the ASCII sketch.

Strong direction:

> a geometric North Star / compass mark whose center or negative space subtly references Stellar's orbital/network identity.

Requirements:

- no text,
- recognizable at small sizes,
- works in monochrome,
- works on Linux,
- works as a macOS app icon,
- works as a Windows icon,
- scalable to SVG,
- clean enough for GitHub and documentation,
- visually separate from existing Stellar branding while clearly belonging to the ecosystem.

---

# 28. README Direction

Example opening:

```text
                  ✦
             POLARSTELLAR

       Navigate the Stellar network.

Open-source desktop network scanner and
investigation toolkit for Stellar and Soroban.

Linux • macOS • Windows
```

Suggested README feature section:

```text
Features
• Account inspection
• Asset and trustline analysis
• Transaction decoding
• Stellar operations viewer
• Soroban contract exploration
• Counterparty discovery
• Interactive network graph
• Flow tracing
• Local investigation database
• CSV / JSON export
```

Screenshots should be prominent.

The README should make the project feel like a serious open-source tool, not a classroom application.

---

# 29. CLI Possibility

Even though PolarStellar is primarily a desktop GUI, the backend architecture should make a CLI possible later.

Example commands:

```bash
polarstellar scan G...
polarstellar tx <hash>
polarstellar trace G...
polarstellar watch G...
polarstellar asset USDC:<issuer>
polarstellar contract C...
```

This could be valuable for:

- power users,
- scripting,
- server-side use,
- testing,
- automation,
- OSS adoption.

The GUI and CLI should ideally share the same core service layer.

---

# 30. V0.1 Roadmap

The first release should remain intentionally small and usable.

## V0.1

1. Search account address.
2. Search transaction hash.
3. Search contract ID where feasible.
4. Account overview.
5. XLM and asset balances.
6. Trustlines.
7. Transaction history.
8. Operations viewer.
9. Payments viewer.
10. Transaction detail decoder.
11. Basic counterparty extraction.
12. Simple graph visualization.
13. JSON export.
14. CSV export.
15. Mainnet/Testnet switch.
16. Basic local SQLite cache.
17. Polished Linux/macOS/Windows-compatible Qt UI.

A strong minimal flow is:

```text
paste G-address
      ↓
fetch account
      ↓
show balances
      ↓
fetch recent operations
      ↓
extract counterparties
      ↓
draw transaction graph
```

That alone is enough for a legitimate first public release.

---

# 31. V0.2 Roadmap

Potential V0.2 features:

```text
Soroban contract explorer
live address monitoring
expanded local SQLite indexing
asset pages
DEX trades
graph expansion
address labels
watchlists
local notes
better filtering
saved investigations
```

---

# 32. V0.3 Roadmap

Potential V0.3 features:

```text
Hubble historical analysis
account clustering
deeper flow tracing
historical relationship graphs
local annotations
risk heuristics
advanced watchlists
account behavior summaries
historical asset exposure
activity heatmaps
```

---

# 33. Potential Future Investigation Features

Longer-term ideas:

- address tagging,
- local/private labels,
- exchange label packs,
- entity clustering,
- path tracing,
- transaction flow reconstruction,
- asset-specific flow maps,
- temporal graph filters,
- saved investigations,
- investigation tabs,
- watchlists,
- live alerts,
- suspicious-behavior heuristics,
- account comparison,
- graph snapshots,
- CSV/JSON evidence export,
- local report generation.

Any risk or heuristic feature should be clearly labeled as heuristic rather than presented as authoritative attribution.

---

# 34. Open-Source Philosophy

PolarStellar should be:

- transparent,
- locally useful,
- easy to inspect and fork,
- privacy-respecting,
- dependency-light where practical,
- easy to install,
- easy to inspect,
- easy to fork.

Important project principle:

> The application should provide powerful blockchain visibility without requiring users to surrender their investigation history to a proprietary SaaS dashboard.

Local storage and local annotations support that identity strongly.

---

# 35. Project Personality

PolarStellar should feel like:

- an engineer's tool,
- an analyst's tool,
- a blockchain research workstation,
- a polished OSS desktop product.

It should **not** feel like:

- a retail trading app,
- a token price dashboard,
- a generic wallet,
- an Etherscan clone,
- a noisy crypto analytics website wrapped in a desktop shell.

---

# 36. Technical Principles

1. **API abstraction first**\
   Do not tightly couple UI code to RPC, Horizon, or Hubble.

2. **Operations are first-class**\
   Stellar operations should be easy to inspect and understand.

3. **Local-first where useful**\
   SQLite should progressively make the tool faster and more independent.

4. **Graph analysis is core**\
   Counterparties and network relationships are central to the product.

5. **Soroban is part of modern Stellar**\
   Contract support should be part of the architecture, not an afterthought.

6. **Cross-platform architecture**\
   Linux-first identity, but no platform-specific assumptions in core logic.

7. **Maintenance accessibility**\
   Python, Qt Widgets, uv, clear separation of layers, good documentation.

8. **Polished UI matters**\
   Open source does not mean visually unfinished.

9. **Readable decoding over raw JSON**\
   Raw protocol data should be transformed into useful explanations wherever possible.

10. **Power without unnecessary centralization**\
    Prefer local analysis and export where reasonable.

---

# 37. Initial Build Sequence

A practical implementation sequence:

## Stage 1 — Skeleton

- create public GitHub repository,
- initialize Python project with uv,
- add PySide6,
- create main window,
- add navigation,
- add search bar,
- add mainnet/testnet selector.

## Stage 2 — Stellar connectivity

- add py-stellar-base,
- implement Horizon client,
- implement RPC client,
- create provider abstraction,
- validate G-addresses,
- validate transaction hashes,
- validate C-addresses.

## Stage 3 — Account explorer

- account details,
- balances,
- trustlines,
- signers,
- thresholds,
- recent transactions,
- recent operations,
- recent payments.

## Stage 4 — Transaction decoder

- transaction overview,
- operation list,
- human-readable operation cards,
- success/failure state,
- fee,
- ledger,
- involved accounts,
- involved assets.

## Stage 5 — Local database

- SQLite schema,
- cache accounts,
- cache transactions,
- cache operations,
- save local labels,
- retain recently investigated addresses.

## Stage 6 — Counterparty engine

- extract incoming relationships,
- extract outgoing relationships,
- aggregate volume,
- aggregate frequency,
- calculate top counterparties.

## Stage 7 — Graph view

- generate NetworkX graph,
- render through QGraphicsScene,
- clickable nodes,
- hover summaries,
- one-hop expansion,
- zoom,
- drag,
- filters.

## Stage 8 — Packaging and release

- GitHub Actions,
- Linux build,
- macOS build,
- Windows build,
- screenshots,
- README,
- release notes,
- V0.1.

---

# 38. Suggested First Milestone

The first milestone should be brutally simple:

> **Paste a Stellar G-address and receive a useful visual investigation page.**

Minimum success criteria:

```text
Input
  ↓
Account fetch
  ↓
Balances
  ↓
Trustlines
  ↓
Recent transactions
  ↓
Recent operations
  ↓
Counterparties
  ↓
Simple relationship graph
```

If this works well and looks polished, PolarStellar is already a meaningful open-source project.

---

# 39. Final Locked Concept

## PolarStellar

**PolarStellar is a Linux-first, cross-platform, open-source desktop network scanner and investigation toolkit for Stellar and Soroban.**

It will be built primarily with:

```text
Python
PySide6 / Qt Widgets
py-stellar-base
httpx
qasync
SQLite
NetworkX
QGraphicsScene / QGraphicsView
PyQtGraph
uv
GitHub Actions
```

It will combine:

- Stellar RPC for modern/current network and Soroban access,
- Horizon for convenient parsed account and operation data,
- Hubble for deep historical analytics,
- SQLite for local caching and investigation state.

Its differentiator is not merely showing blockchain records.

Its differentiator is:

> **helping users understand relationships, flows, counterparties, operations, assets, and contracts across the Stellar network from a polished local desktop interface.**

The central metaphor is navigation.

The central feature direction is tracing.

The visual identity is the North Star.

The project name is:

# **PolarStellar**

> **Navigate the Stellar network.**


---

# 40. Repository Baseline and Delivery Boundaries

The repository now contains a working asynchronous account explorer, packaging metadata,
a Python entry point, provider-independent account models, checksum validation, a Horizon
adapter, and automated checks. Search accepts G-addresses and displays sequence number,
home domain, exact balances, issuer or pool identity, trust limits, and authorization.
Mainnet and Testnet use separate endpoints; each snapshot includes its network and source.

Lookups have HTTP timeouts, cancellation, loading and error states. Switching network,
starting another search, or cancelling invalidates old results. The UI clears the previous
snapshot before a new lookup. Failed requests are not automatically retried; users can
retry explicitly. Transactions, operations, and payments are available through independent 20-record,
newest-first pages with Load more, retry, and stale-result rejection. Each page records
its network, source, and retrieval time; coverage is limited to available Horizon history.
Transaction details can be opened from any activity row or by hash search. Details include
status, ledger, fee payer, exact fees, memo, and operations in execution order. Common
Horizon operation fields have readable explanations, with raw JSON retained. Failed
instructions are marked not applied; missing operations remain visibly partial. Closing,
reloading, or changing investigation context invalidates outstanding detail requests.
One-hop counterparty analysis and graph rendering use the loaded Payments records.
Successful direct payments and account funding produce per-asset directional totals with
operation evidence. Path payments, merges, failures, self-transfers, and unsupported parties
are excluded explicitly. The graph renders up to 30 counterparties; the table contains all
fetched relationships. Filters, zoom, pan, node dragging, address copying, and account/transaction
navigation are available. Optional SQLite caching now stores account and activity snapshots for 60 seconds and complete
transaction details for 24 hours. The cache starts disabled, keeps network/query/cursor keys
separate, and preserves original retrieval times. Clear cache removes stored rows and compacts
the database; disabling it alone does not delete saved data. SQLite work runs outside the UI
thread, and invalidation prevents pending requests from repopulating cleared storage.
CSV/JSON export is available in Overview, each activity view, Graph, and transaction details.
Exports capture loaded records without additional requests. Graph exports honor filters and
include all table relationships with supporting transfers, without the canvas node cap.
Schema version 1 records network, source, per-page retrieval/cache provenance, loaded time
range, pagination boundary, coverage, software version, and export time. Transaction exports
retain raw evidence and partial-operation warnings. Monetary values use exact strings in JSON;
CSV contains metadata columns and JSON-encoded nested evidence. Spreadsheet formula-like
cells receive an apostrophe prefix; consumers should import amounts and identifiers as text.
Empty results preserve metadata. UTF-8 files are saved locally and atomically replaced only
after writing succeeds. Exports are unencrypted and independent of cache clearing.
General XDR decoding and advanced contract exploration remain planned.
Assets navigation was enabled in 0.0.7. Issued assets are identified by case-sensitive code,
issuer G-address, and network. Users can search directly or navigate from balances and
Payments (destination asset for path payments). Horizon statistics preserve exact amounts
and distinguish unknown fields from zero. Authorization-state balances and holding-location
statistics are shown separately without a circulating-supply claim. Issuer flags include
approval, revocation, immutability, and clawback when provided. Issuer navigation opens the
account and its account-wide activity, not an asset-filtered activity feed. Native XLM has a
local definition with no issuer/flags or supply lookup. Pool shares and standalone contract
tokens are unsupported. Asset lookups are live, bypass the existing cache, support cancellation
and stale-result rejection, and export statistics/flags/provenance to CSV or JSON.
Contracts navigation is enabled for limited read-only RPC inspection in 0.0.10. See CHANGELOG.md for versioned
feature history. Update its Unreleased section with each implemented feature or fix and
keep package metadata and the lockfile aligned whenever the version changes.

Python 3.12 is the development baseline. Runtime dependencies are PySide6, qasync, httpx,
and the Stellar Python SDK (`stellar-sdk`). NetworkX powers the relationship model; SQLite provides an optional, expiring response cache.
The uv lockfile is committed for reproducibility. `__init__.py` files are intentional Python
package source; `__pycache__` and `.pyc` files are generated and excluded by `.gitignore`.

# 41. Scope and Non-Goals

The application is a read-only investigation workstation. V0.1 will not create wallets,
request seed phrases, hold private keys, sign or submit transactions, place trades, or
provide investment recommendations. It will not promise complete historical coverage,
identify real-world owners from addresses alone, or equate a graph connection with
ownership or misconduct.

V0.1 focuses on account investigation, transaction interpretation, recent counterparties,
a basic graph, local caching, and export. Contract recognition and a limited inspection
path are desirable where feasible; the fuller Soroban explorer is a V0.2 deliverable.
Hubble, long-term indexing, clustering, and risk heuristics remain later work.

# 42. Data Integrity and Service Contracts

Before implementing each provider, verify its current official API documentation,
endpoint availability, authentication, retention limits, and rate limits. The preceding
provider descriptions express intended responsibilities, not guaranteed service capabilities.
Hubble access may require the user's own cloud configuration and incur query charges;
it must be optional, explicit, and separate from routine application refreshes.

- Include network identity in every cache key, relationship, and export.
- Preserve asset identity by asset code and issuer; keep native XLM distinct.
- Use exact decimal or integer representations for monetary values, never binary floats.
- Preserve transaction and operation identifiers, ordering, and operation source overrides.
- Record source, retrieval time, ledger or cursor where available, and coverage boundaries.
- Show pagination limits, partial results, stale cache entries, and unavailable history clearly.
- Separate payment flows from other interactions; do not infer transfers from every operation.
- Do not combine volumes across assets without an explicit conversion methodology.
- Preserve raw source data alongside readable decoding where useful; expose unsupported
  operation types honestly and exclude failed operations from successful flow totals.

Provider adapters normalize remote responses into shared domain objects. Services coordinate
fetching, decoding, persistence, and analysis. UI code displays service results. Remote work
must be cancellable and must not block the Qt event loop. Switching networks or searches
must invalidate stale in-flight results. HTTP timeouts, bounded retries, pagination, and
clear errors belong in the acquisition layer.

Contract storage and function discovery depend on available ledger keys, metadata, and
contract specifications; do not promise arbitrary complete storage enumeration. Validate
account and contract identifiers with the SDK's checksum-aware decoding, not prefixes alone.

# 43. Local Data and Privacy

Place application data in platform-appropriate user directories using Qt standard paths.
Keep credentials out of source control and exports. Public API providers can observe
requested addresses even though investigations and annotations are stored locally.
SQLite storage is local, not automatically encrypted. Define schema migrations, cache
expiry, and explicit deletion controls before retaining investigations persistently.

Export JSON and CSV with network, source, coverage, time range, and stable identifiers.
Handle spreadsheet formula injection in CSV text fields. Local labels and notes must be
visibly distinguished from externally sourced facts. Exporting annotations must be explicit.

# 44. First Milestone Acceptance Criteria

The first functional milestone is complete when:

1. A valid G-address can be investigated on the selected network; malformed inputs produce
   a clear validation message before a request is sent.
2. Account balances and trustlines preserve issuer identity and exact amounts.
3. Recent transactions and ordered operations show their actual fetched coverage.
4. Transaction details explain supported operations and display unsupported ones honestly.
5. Counterparties are derived from supported operations with documented semantics.
6. A one-hop relationship graph links edges to the operations that justify them.
7. Network failures, nonexistent accounts, empty activity, and partial responses have
   usable states without freezing the UI or fabricating zero values.
8. Mainnet and Testnet results never mix, including after switching during a request.
9. Relevant parsing and service tests pass using deterministic fixtures without public API
   dependence; a separate manual live check confirms the chosen endpoints.

The remaining V0.1 work adds broader views,
and release packaging. Passing this milestone alone does not imply the whole V0.1 is shipped.

# 45. Open Source and Release Practice

PolarStellar is an open-source project, not affiliated with the Stellar Development Foundation.

Documentation must distinguish implemented, experimental, and planned capabilities.
Each release should describe the data coverage and known limitations of supported features.
CI checks the skeleton on Linux, macOS, and Windows; successful CI is not a substitute for
interactive usability checks or native packaging validation. Build native release artifacts
on their corresponding systems and test them before describing a platform as supported.

The public specification is the canonical scope document. Update it when scope changes;
keep personal investigation data and private working notes outside version control.


## V0.0.8 implemented slice — saved investigations

Named investigations persist in a separate schema-versioned application-data SQLite database.
Accounts, transactions, and assets retain network identity and portable evidence snapshots;
account saves include already-loaded activity/graph evidence. Reopening is offline through a
read-only JSON evidence viewer. Graph layouts are not restored. Local names, notes, and labels
are explicitly saved and distinguished from source facts; annotations are opt-in in exports.
Live refresh bypasses cache, appends a new resource snapshot, and retains old evidence. Account
refresh does not fetch activity automatically. Deletion is confirmed; exported files and cache
are independent. Storage is unencrypted, capped at 20 MB per investigation, and refuses future
schema versions. Watchlists and advanced tracing remain future slices.


## V0.0.9 implemented slice — bounded graph expansion

Graph > Explore multiple hops opens an independent trace seeded with up to five loaded
root payment pages. Expansion is explicit: one 20-record page per action with per-account
cursors, retry, cancellation and stale-result rejection. Limits are three undirected discovery
hops, ten fetched accounts and five pages per account; the canvas displays forty nodes while
the table/export retain all filtered edges. The selector includes undisplayed discovered nodes.
Operations are deduplicated across accounts; conflicting, failed, unsupported, self-transfer,
and mismatched observations are excluded. Exact per-asset directed edge totals retain evidence.
Same-asset simple directed route queries support from-root/to-root direction, a target, at most
three edges and one hundred routes. They do not claim chronology, common ownership, continuity
of the same funds, or complete history, and do not aggregate money across hops.
CSV/JSON exports and saved expanded-graph evidence include filters, routes, limits, sources,
original retrieval/cache timestamps, per-account pagination/time coverage and unfetched accounts.
Saved graph evidence is offline and not eligible for single-resource refresh. Trace state is
independent of later root pagination; reopening a closed trace starts a new snapshot. Network
or investigation reset closes active traces. Existing caching applies; no new providers/dependencies.


## V0.0.10 implemented slice — contract instances and RPC events

Contracts accepts checksum-valid C-addresses directly or from main search. Public RPC
endpoints are Gateway Mainnet and SDF Testnet; getNetwork passphrases are verified on every
lookup/page. Only getNetwork, getHealth, getLedgerEntries and getEvents are allowed.
The known persistent instance key reveals executable type, WASM hash when applicable,
last-modified/live-until ledgers, instance storage and raw XDR. No live instance is an uncertain
absence, not proof of nonexistence. Source verification, WASM/spec downloads, arbitrary storage
key discovery, contract invocation, simulation and transaction submission are not implemented.
Events are contract-type, ascending, 20 per page, at most 50 pages. The default start is the
most recent 1,000 ledgers clipped to provider retention; an explicit retained start is supported.
The captured end ledger is enforced locally on cursor pages, which omit start/end bounds as
required by RPC. Unique event IDs are deduplicated, conflicting evidence/cursor cycles rejected,
and errors retain earlier pages. Scalar ScVals decode without precision loss or inferred token
decimals; complex/unsupported XDR remains raw. Events are not treated as payment flows.
Export and saved contract evidence retain instance data, events, query boundaries and per-page
provenance. Saved contract snapshots reopen offline; use Contracts to capture new evidence,
not single-resource library refresh. Queries are live and bypass response cache. Cancellation
and context changes invalidate late results. No new dependencies or credentials are required.


## V0.0.11 implemented slice — portable native packaging

Build-only PyInstaller 6.22.3 is locked in a packaging dependency group. A native build
script produces onedir Linux/Windows archives and macOS app archives, each with build
metadata, project/third-party licenses and SHA-256 checksums. The GitHub matrix builds
Ubuntu 22.04 x86_64, Windows Server 2022 x86_64, and macOS 15 arm64.
Mac Intel was included in the initial validation but is no longer a development or
distribution target. Native packaging is manual-only; routine pushes run source checks
without building/uploading native bundles. Release archive uploads remain paused.
Each generated archive is extracted into a fresh directory and its frozen app is launched
without development Python/Qt path variables. Linux uses Xvfb with the native X11 plugin.
An offline smoke mode checks Qt startup/rendering/navigation, async responsiveness, exact
account fixture data, SDK XDR, SQLite investigation save/reopen, exports, NetworkX and TLS
certificate support. Reports and screenshots accompany successful workflow artifacts.
Smoke checks use temporary storage, never existing user investigations, and do not query
live networks. Builds remain pre-alpha portable apps; system installers, Developer ID /
Authenticode signing, Apple notarization, and broad clean-machine compatibility validation
remain planned. macOS ad-hoc signatures are verified for bundle integrity. Application data
uses normal user directories independently of the bundle. See docs/RELEASES.md for scope.


## V0.0.12 implemented slice — local watchlists

The Watchlists sidebar organizes validated account G-addresses, exact code/issuer asset
identities (including native XLM), and contract C-addresses in named local lists. Entries
carry their own Mainnet/Testnet identity, optional local labels/notes, and at most one
latest snapshot. Duplicate additions within a list preserve annotations and snapshots;
identical resources may be bookmarked in multiple lists. Selection and annotation work
are offline, and unsaved notes require a choice before switching entries or closing.

Open in explorer explicitly switches to the saved network and follows normal cache
settings. Manual Refresh bypasses caching and updates only that entry's latest snapshot:
account details/balances, issued-asset statistics, or available contract instance details.
Native XLM uses a local definition. Activity, graph expansion and contract events are
not fetched by watchlist refresh. Failures retain old snapshots; generation checks reject
late results after cancellation/context changes, and atomic storage preserves intervening
annotations and refuses to recreate deleted entries. No automatic polling or alerts run.

Watchlists use a separate schema-1, unencrypted SQLite file in application data. Bounds
are 100 lists, 500 entries per list, 10 MB per list, 100-character list names, 200-character
labels, and 10,000-character notes. Clearing response caches or deleting investigations
does not remove watchlists. Local annotations are not transmitted to providers. Snapshot
history belongs in investigations. Watchlist import/export, filtering, batch refresh,
change alerts and encrypted storage remain future work.

Source startup validation now also creates and reopens a disposable watchlist and navigates
the new sidebar page. Native bundle builds/uploads remain manual and paused; existing
0.0.11 native validation does not imply new 0.0.12 packaged apps were tested or released.


## V0.0.13 implemented slice — issued-asset discovery and filtering

Assets now has separate Inspect asset and Discover assets tabs. Discovery queries
Horizon /assets with optional exact, case-sensitive code and checksum-valid issuer
filters; both blank explicitly browses issued-asset statistics. Requests load 20 rows
per manual click, ascending, capped at 50 pages / 1,000 returned records. Asset cursors
use Horizon's code_issuer_type token rather than numeric activity cursors. Requests
stay on the selected fixed network endpoint; provider-supplied next-page URLs are ignored.

Rows retain full code/issuer identity, exact parsed balances/counts, unknown fields,
flags and retrieval provenance. Native XLM, pool shares and standalone contract tokens
are excluded. An XLM code filter concerns issued assets named XLM. Values are not prices,
valuation, circulating supply or endorsements. Discovery is live, uncached and not an
atomic ledger snapshot. Submitted filters remain fixed despite unsubmitted form edits.

Failed/cancelled pages retain earlier rows/cursors. Generation checks reject late results
on restart/network context changes. Identical overlaps retain original observations;
conflicting overlaps, cursor cycles, malformed rows and mismatched query/network results
are rejected atomically. Empty pages mark only the current query end; caps/end boundaries
are not lifetime completeness. CSV/JSON exports capture loaded rows, frozen filters,
network, page provenance and limits without fetching anything.

Inspect selected asset/double-click performs a separate exact-pair lookup while keeping
discovery results available. Saving/bookmarking resources requires the inspector tab,
preventing an older inspector snapshot from being confused with a selected catalog row.
No issuer metadata crawling, prices, ranking, contract-token discovery or background
monitoring is implemented. Dependencies are unchanged; native uploads remain paused.


## V0.0.14 implemented slice — watchlist filtering and portable JSON

Watchlists now combines offline substring search over committed identity/annotations
with exact saved-network and resource-type selectors. Visible rows map to stable entry
IDs, so edit/open/refresh/remove actions cannot target an underlying hidden row. Unsaved
notes are protected when filters would hide their entry. Filter-preserving refreshes
retain drafts; filters clear if concurrent saved annotation changes would hide that draft.

Portable JSON schema 1 transfers full network/kind/identifier and asset code/issuer
identities only by default. Optional list names/labels/notes require an explicit sharing
choice, reset on list changes. Export can include the whole list (default) or a filtered
subset without recording the search query. Unsaved edits, snapshots, evidence, database
IDs, creation history and private paths never transfer. Export snapshots committed state,
validates byte/schema bounds, and writes atomically using the existing export writer.

Import accepts UTF-8/BOM JSON up to 10 MB / 500 entries. It rejects unsupported schemas,
duplicate JSON fields/identities, invalid checksums/networks, inconsistent or noncanonical
asset identities, unknown fields, snapshots/foreign IDs, nonstandard numeric constants,
and invalid annotation types/lengths. Validation finishes before storage opens. A single
transaction creates a separate list with new local IDs and no snapshots, never merging
or overwriting existing lists. Quota/write failures roll back the whole new list.

Imported annotations are local interpretations; their presence proves no network fact.
All filtering/import/export is offline; reopening and manual refresh retain existing
explicit network behavior. SQLite schema 1 and dependencies are unchanged. Portable
JSON is not an evidence backup, encrypted file, or CSV import feature. Native builds
and release uploads remain manual and paused, and Mac Intel remains excluded.


## V0.0.15 implemented slice — local tracing time and operation-type controls

Graph / Explore multiple hops adds applied From/Until ISO date-time inputs with explicit
zones, inclusive UTC comparisons and at most microsecond precision. Blank boundaries
are unbounded. Operation selection supports successful payment/create_account transfers
only. Apply validates all inputs before replacing state; Clear restores all supported
operations/times locally. Unsubmitted/invalid edits do not alter exports or saved traces.

Graph/table totals, same-asset directed routes, and transaction evidence all select the
same matching operations. Evidence preserves original time and adds original operation
type. No path payment, merge, failed operation or other unsupported transfer is reclassified
as a direct transfer. Malformed/naive transfer times are excluded with explicit counts.
Conflicting observations are rejected before filtering; unique operations are never doubled.

Discovery distances, account/asset selectors and expansion eligibility remain based on
unfiltered valid loaded relationships. Filters never reset cursors, relax depth/account/
page/path/canvas bounds or issue requests. Applying filters during expansion affects new
accepted evidence without changing its frozen account/network query. Coverage describes
all fetched pages/records, normalized known UTC spans and unknown times; unsupported
exclusions are separate from time/type-hidden counts. No interval or route guarantees
complete history, chronological fund flow, ownership, or cross-hop amounts.

Exports and offline investigation snapshots capture applied interval/type metadata with
matching evidence/routes and full fetch provenance/limits. Older saved JSON is unchanged.
Transfer evidence now stores operation_type; cache format keys move from revision 1 to 2
so old snapshots are refetched on explicit lookup rather than assigning guessed types.
SQLite schemas/TTL/dependencies remain unchanged. Native builds/uploads remain paused.


## V0.0.16 implemented slice — broader operation observations

Expanded tracing now normalizes successful path-payment strict-send/strict-receive and
account-merge records from the existing account Payments endpoint. These are separate
OperationLink observations, never direct Transfer values. Actual source/destination
amounts and assets retain exact decimals and issuer identity; source_max/destination_min
remain explicit requested limits. Ordered path assets are not inferred accounts or
liquidity providers. Account merges use explicit account/into endpoints and retain unknown
XLM balance amounts, even if an unexpected amount field is present.

The expanded graph has separate direct-total and operation-observation tabs; dashed gold
arrows distinguish additional relationships. Selecting observation evidence reveals actual
sides, limits/path, original time/operation ID and a transaction-inspector shortcut. The
one-hop graph retains its direct-payment/funding-only totals. Same-asset routes still use
only direct transfers/funding; path payments never enter them, including same-asset paths.

All five supported operation types participate in local time/type selection, defaulting
to all supported types. Asset filtering matches either endpoint identity, never intermediate
assets alone. Unfiltered valid endpoints determine discovery/depth and manual expansion
within existing three-hop, ten-account, five-page, 100-route and 40-canvas-node bounds.
Overlapping evidence is deduplicated; conflicts, failed/self operations, wrong networks,
invalid timestamps and incomplete/invalid path details remain excluded before filtering.
Filtering and tab changes make no requests; cancellation/stale-result protection persists.

CSV/JSON and offline investigations keep direct_transfer_total and operation_link records
separate with additive record_kind fields. Merge amounts remain null/blank, never zero.
Full loaded coverage, cache/source/cursor provenance, applied filters and routes remain
attached. Cache key revision 3 refetches incompatible older activity on explicit lookup;
SQLite schemas, TTL, dependencies and previously saved JSON investigations are unchanged.

No new endpoint, effect/result decoding, chronological continuity claim, automatic crawl,
conversion route, exchange-rate estimate or cross-hop amount is introduced. Native builds
and release uploads remain paused; Mac Intel remains excluded. The next tracing slice is
chronological evidence tools: ordered observations with explicit ambiguity/coverage limits.


## V0.0.17 implemented slice — chronological evidence tools

The expanded graph now includes a Timeline tab over valid supported unique loaded
observations. UTC time orders timestamp groups; equal instants use stable operation-ID
presentation order, preserved in oldest-first/newest-first views. IDs are not decoded into
ledger/execution order. Original timestamps remain in evidence. Shared-time counts cover
all valid unique supported observations before local filters/account focus, so hidden peers
cannot remove known ambiguity. Invalid/unknown times remain excluded with full coverage.

Timeline focus selects either endpoint of a discovered account without fetching. Applied
inclusive time/type and endpoint-asset filters carry over; route target/direction do not
select timeline rows. Exact gaps compare the earlier distinct selected timestamp using
integer microseconds; earliest groups have no gap. Gaps do not establish inactivity,
missing records or coverage continuity. No running balances or cross-hop totals are added.

Rows expose original/UTC times, exact direct amounts, separate path sides/limits/assets,
unknown merge balances, operation IDs/transaction hashes and every observation-page
source/account/cache/retrieval/cursor. Duplicate copies become one row with multiple
provenance entries; conflicts and existing structural exclusions are reused before selection.
Selecting evidence or double-clicking a timeline row opens the transaction inspector.

The visible tab determines export/save scope: graph tabs retain expanded_graph snapshots;
Timeline produces trace_timeline with flat timeline_operation records, applied query/count/
span/ordering/ambiguity metadata and full trace provenance/cursors/limits. Empty results
retain metadata. Timelines are saved separately to avoid repeating all timeline rows in
an expanded graph CSV. Saved timelines reopen as frozen JSON offline, with refresh disabled;
old investigation evidence remains unchanged. No SQLite/cache schema or dependency changes.

Local control changes make no requests, reset no cursor, cancel no pending expansion and
relax no resource cap. Accepted pages update current timeline selection; cancellation and
network/context stale-result guards remain intact. Native builds/uploads stay paused and
Mac Intel stays excluded. Planned further work includes effects/result-based enrichment and
advanced contract specifications/storage/event interpretation.


## V0.0.18 implemented slice — checked results and live operation effects

Transaction inspection now decodes optional result_xdr against envelope_xdr on the searched
network, requiring an exact XDR round trip, matching envelope hash/fee/status/source/fee payer,
complete ordered operations, Horizon TOID ledger/transaction/index alignment and matching
operation types/sources. Fee-bump decoding checks inner hash/status explicitly. Result codes
are preserved; a successful merge's sourceAccountBalance supplies exact stroops/seven-decimal
XLM after endpoint checks. Failed transactions never expose applied balances. Missing,
malformed, incompatible or mismatched optional evidence produces a result-specific limitation
while basic transaction/raw data remain available. Checks establish reported-data structure/
identity consistency, not independent consensus or signature verification.

The inspector's Operation effects tab fetches one ascending live page only on explicit click,
with twenty records/page and five pages/operation, independent operation cursors and fixed
network endpoints. Every record binds its compound token/padded ID/source operation link;
links are never followed. Credits/debits retain exact assets/issuers and ledger amounts;
account creation/removal have readable details; other kinds retain raw evidence. Failed or
unloaded transactions cannot load applied effects. Partial/error/capped/end-of-results states
remain explicit; end-of-results is not proof of complete history.

Merge comparison requires an exhausted loaded selection with one destination XLM credit,
one source removal and the checked result amount. Matching, partial/ambiguous and contradictory
sources remain separately visible; no credit summing or amount fallback is performed. Result
and effect evidence never rewrites graph/timeline observations or enters direct totals/routes.

CSV/JSON and the real Save transaction action retain result codes/amounts, original raw XDR,
all explicitly loaded effect pages/source/retrieval/cursors and comparison notices. Saved JSON
remains readable offline; explicit transaction refresh preserves old evidence and does not
fetch effects automatically. Selection changes during pending effects preserve the original
query; failure retry keeps rows/cursor; dedicated effects cancellation and transaction reload/
close generations reject cancellation-resistant stale responses.

Cache key revision 4 refetches incompatible snapshots on explicit lookup; cached account/
activity keys also move with the shared revision. Refused results are not cached as complete
one-day snapshots, while absent optional XDR remains explicitly Not provided. Existing SQLite
schemas/TTL, dependencies and historical saved JSON remain unchanged. Native builds/uploads
stay paused and Mac Intel stays excluded. Advanced contract specifications and richer event
interpretation remain a planned next slice.


## V0.0.19 implemented slice — declared specifications and candidate event fields

Contracts now offers explicit read-only Specification loading after an instance inspection.
The optional RPC lookup verifies network/passphrase, requests fresh instance and pinned code
keys together, rejects changed/archived/missing executables or wrong keys and verifies the
WASM SHA-256 against the inspected hash. It extracts one contractspecv0 custom section without
WASM execution/compilation. Native/absent instances have no fabricated built-in specification.

Readable author-declared signatures/docs, structs/unions/enums/errors and event definitions
retain original SCSpecEntry XDR. Missing/empty specs are distinct from malformed/unsupported
ones. Bounds are 2,000,000 WASM bytes, 256 KiB spec bytes, 256 entries, 4096 sections and explicit
parse/type depth limits. Optional failures/cancellation retain prior accepted instance/events/
metadata; reset/network changes invalidate late responses. No function calls or simulations.

Candidate event interpretation matches contract identity, prefix symbols/compatible strings,
exact topic/data counts and SINGLE_VALUE/VEC/MAP layouts. Supported common scalar/composite/
named-struct/U32-enum shapes retain exact unscaled values; generic Val retains raw XDR.
Unknown/unsupported or ambiguous declarations/encodings remain Raw only. Duplicate keys,
fields and mismatches are refused. Work/depth/value-size bounds prevent unbounded recursive
interpretation. Failed/unknown call status remains explicit. A candidate binds WASM/spec
digests and does not establish historical ABI, author claims, token decimals or fund flow.

The main contract snapshot exports per-event interpretations and compact spec context;
contract_specification exports full declarations once. Save resource stores both artifacts
as separate evidence documents, avoiding full-spec repetition per event CSV row. WASM binaries
are not persisted in these artifacts. Offline JSON and prior saved evidence stay unchanged.
SQLite/cache schemas/TTL and dependencies remain unchanged. Source smoke parses a local spec
and exact event value without RPC/execution. Native builds/uploads stay paused; Mac Intel stays
excluded. The planned next slice is explicit contract storage-key inspection with raw/XDR key
validation, snapshot provenance and no claims of automatic storage enumeration.

## V0.0.20 implemented slice — explicit contract storage-key reads

Contracts → Storage key reads one explicitly supplied ScVal key at a time for the inspected
contract. Symbol input accepts 1–32 ASCII letters/digits/underscores; ScVal XDR supports
composite keys without guessing their application meaning. Persistent and Temporary are
separate explicit choices. No automatic lookup, alternative-durability fallback, enumeration,
source-code inference, archive restoration, TTL extension or contract execution is performed.

Provider validation precedes I/O: checksum-valid C-address, canonical/full-consumption key
XDR (4096 decoded bytes), depth 16 / 512 nodes, no internal instance/nonce values or duplicate
map keys. Every explicit request verifies the endpoint's network passphrase, then sends one
LedgerKey to getLedgerEntries. Response checks require matching outer key and inner entry
type/contract/key/durability, bounded canonical entry XDR (256 KiB, parse depth 32), real uint32
ledger metadata and modification ledger no later than RPC latest. Response envelopes retain
the existing 5,000,000-byte cap and read-only method allowlist.

Accepted evidence includes the exact requested ScVal/LedgerKey XDR, contract, network, fixed
RPC endpoint, retrieval time, latest ledger, modification and optional live-until ledger,
decoded common scalar/exact integer values, original entry XDR and RPC entry fields. Missing,
expired, unknown-TTL and live-at-reported-ledger results are distinct. Missing is not proof
of nonexistence; RPC data is not independently verified consensus. No monetary units, balances
or storage meaning are inferred. Reads are current-state observations, not historical state
or state at an event's ledger. They may differ from the earlier inspected instance/event window.

The dedicated CSV/JSON contract_storage artifact retains the last accepted lookup, including
zero-record missing-entry observations. Main contract exports carry compact storage context;
the separate artifact contains the value/raw evidence. Save resource stores that artifact
once alongside contract/events and any specification, reopening as frozen offline JSON.
Form edits, failures and cancellation cannot relabel accepted evidence; reset/network changes
clear it and generation checks reject late results. A successful new lookup replaces only
the in-memory storage observation: save/export before moving to another key to retain both.

No new dependencies, cache revision/TTL or SQLite schema changes. Storage bypasses the optional
cache; keys are disclosed to the selected public RPC provider, with disk persistence only
through explicit export/save. Startup smoke checks a local supplied-key/entry fixture and
exact integer without RPC. Native builds/uploads remain paused; Mac Intel stays excluded.
The next planned contract slice is broader event/type compatibility, starting with supported
named union/result shapes while retaining raw evidence, ambiguity checks and coverage limits.

## V0.0.21 implemented slice — broader event/type compatibility

Pinned contract specifications now interpret supported named union variants, unwrapped Result
values and generic/declared errors in event topic/data fields, recursively within supported
composites. Union values must be nonempty vectors with an exact symbol case tag, followed
by exactly the declared positional payload types. Empty variants have no trailing values.
Unknown/string tags, wrong arity/types, duplicate case names or duplicate named declarations
remain raw or ambiguous; no coercion or discarded trailing evidence is allowed.

Result selects Err only for ScError, otherwise Ok; neither branch has a wrapper vector. The
error declaration must be ERROR or a uniquely named error enum, including when reading Ok.
Named error enums now require SCE_CONTRACT with a known, unique case/code. Prior error-enum
interpretation incorrectly accepted U32; that is corrected. Ordinary enums still require U32.
Generic Error retains the exact contract/host category and numeric code, plus SDK-known host
code names. Host errors cannot identify a contract's named case. Unsupported/unknown/ambiguous
types retain raw evidence rather than manufacturing a unique matching event.

Payload Ok/Err, variant names and author-declared error names are separate from actual call
or transaction outcome. Original successful/failed/unknown call status and RPC topic/value
XDR remain intact, as do contract/WASM/spec provenance and historical-ABI uncertainty. No
financial semantics, ownership, token units, applied changes or independent consensus are inferred.

The shared 4096-step work budget now includes named-type/case scans, with depth 16. Reaching
either limit invalidates all candidates, even if another match was already decoded. Existing
value-size, topic, spec and XDR parse limits remain. Unsupported muxed-address shapes remain raw.

Live event displays and CSV/JSON exports carry nested cases/branches/errors in their existing
interpretation fields. Save resource freezes them alongside raw events and the separate spec
document. Older saved JSON is unchanged, including its software version and earlier annotations.
No RPC methods/requests, dependencies, cache key revision/TTL, SQLite or export schema changes.
Local startup smoke exercises a real union/Result spec and exact integer/error fixtures without
RPC, WASM execution, calls or submissions. Native builds/uploads stay paused; Mac Intel excluded.

The next planned contract slice is muxed-address event compatibility: preserve full address
identity, underlying account and exact routing IDs without ownership or fund-flow inference.

## V0.0.22 implemented slice — muxed account event compatibility

Contract event scalar decoding now retains the full M-address, underlying G-account and
exact uint64 routing ID as a decimal string. Zero is a present routing ID; the maximum
18446744073709551615 is preserved without floating-point conversion. The full M-address
remains the value identity: shared underlying accounts do not collapse separate routing IDs.
Addresses round-trip through SDK/XDR without losing their encoded components.

Pinned event interpretation supports SC_SPEC_TYPE_MUXED_ADDRESS for G/C/M ScAddress values,
while ordinary SC_SPEC_TYPE_ADDRESS accepts only G/C. This corrects the prior generic SDK
path that could label M-addresses as ordinary Address. G/C values have no fabricated routing
ID; overlapping ordinary/muxed declarations remain ambiguous. Non-address strings/bytes,
unknown variants, malformed/trailing payloads and unsupported encodings remain raw. Typed
fields work in supported nested composites, unions/Results, data layouts and dynamic topics.

Raw scalar details are available without a specification; named typed fields still require
the explicit pinned specification load. Existing CSV/JSON and Save resource retain full
identities, exact routing IDs, original RPC/XDR and source/network/ledger/spec context.
Older saved evidence is unchanged. Pagination detects routing-ID changes as evidence conflicts.
Separate account/routing-like event fields are not synthesized into addresses or transfers.
Call status, historical executable uncertainty and bounded coverage remain explicit.

No ownership, person, balance, fund-flow, graph edge or alias is inferred. No automatic account
lookup, signing, submission or additional RPC request occurs. G-account search/watchlist rules,
dependency versions, cache revision/TTL, export/SQLite schemas and earlier snapshots are unchanged.
Only muxed account ScAddress is supported by the locked SDK 16.1.0; newer muxed-contract/other
variants remain raw until a separately validated compatibility update.

As a related key-validation safeguard, muxed account ScVals are rejected before I/O in supplied
contract storage keys, including nested vectors/maps. Routing IDs are not stripped to query
another key. Returned storage values can still retain M-address details. Existing byte/node/
depth limits remain unchanged. Local source smoke validates M/G/zero/maximum routing identity
and ordinary-vs-muxed type separation without RPC. Native builds/uploads remain paused;
Mac Intel remains excluded.

The next planned slice is Stellar Asset Contract identity linking: connect inspected assets
to their contract identities with explicit network/issuer checks and metadata provenance.

## V0.0.23 implemented slice — Stellar Asset Contract identity linking

Assets → Inspect asset → Stellar Asset Contract derives the reserved SAC identity locally
from exact asset/network XDR. Native XLM and issued XLM, code case, issuers and networks stay
distinct. Retain asset XDR, network hash, contract-ID preimage and a frozen asset metadata
snapshot. Derivation is not deployment confirmation. No reverse asset discovery or arbitrary
contract-token metadata is inferred from C-addresses.

An explicit Check live SAC identity action verifies RPC network/passphrase and reads the known
derived instance with the existing allowlisted read-only inspector. Confirmation requires
matching source/contract/key/durability/raw instance, a built-in Stellar Asset executable,
valid ledger bounds and known live TTL. Missing, unknown/expired TTL or WASM instances remain
unconfirmed, retaining available evidence. RPC state is not independent consensus or endorsement.
Mutable admin/name/symbol methods, deployment, simulation and submissions are not used.

Asset statistics/flags retain Horizon source/time; native definitions stay local. RPC retrieval/
ledger/TTL are separate provenance, not simultaneous historical state. Export asset_contract_identity
with complete metadata, derivation and optional instance evidence; the main asset export has
compact context. Save resource stores both artifacts as frozen offline evidence. No migration,
cache revision/TTL or dependency changes. Old saved snapshots remain unchanged.

Inspect derived contract explicitly navigates with accepted identity, not form edits. Optional
check failures and cancellation retain accepted asset/link; reset/network/new-asset generations
reject stale responses. Existing refresh paths do not automatically check SAC identity. Source
smoke exercises native derivation/network separation and local built-in instance confirmation.

Native builds and workflow artifact uploads resume for this version on Linux x86_64, Windows
x86_64 and macOS arm64. Mac Intel remains excluded. Native run 40120185412 succeeded on all
three: 509 source tests/lint per job, eight extracted/frozen offline checks per target and
successful archive/checksum plus separate small-report uploads. Build commit is
779357b343c2b4929ae14a3762ed054eb0e74d3e. Uploaded manifests/reports/screenshots were reviewed;
sizes/downloads and signing/clean-machine limits are recorded in docs/RELEASES.md.
Public release publication stays separate from workflow artifacts.
The next planned slice is watchlist batch refresh and change comparison, with explicit refresh,
per-resource network/identity separation and clear previous/current snapshot provenance.

## V0.0.24 implemented slice — watchlist batch refresh and snapshot comparison

Manual Refresh visible entries freezes the selected list's visible stable identities and
their saved networks/issuers. Maximum batch size is 50; larger scopes are refused without
requests or silent truncation. Sequential reads bypass the cache and use existing account,
asset/native-definition and known contract-instance lookups, with no extra activity/event/
spec/storage/SAC checks. Per-entry errors are isolated and successes commit independently.
Selection stays offline and does not alter the queue. Cancel/list/network/filter/removal
changes reject unfinished/late responses while retaining completed work. Batch progress is
session-local; full per-entry snapshot pairs persist across restart.

Single and batch success atomically rotate current into previous and save the new observation.
Capture each committed baseline before I/O; identity and compare-and-swap checks under the
SQLite write lock refuse changed baselines and never recreate deleted entries. Intervening
annotations and unsaved selected drafts are retained. Failed lookups/saves do not rotate a pair.
Schema 1 gains optional previous_snapshot and a digest binding it to the current JSON; older
versions' snapshot-only writes are detected as unverified pairs, with no false comparison.
No database migration/dependency/cache revision/TTL change; the existing 10 MB list cap covers
both observations, and quota failures roll back the whole write.

Offline comparison covers documented account, asset and instance fields. Balance identity
includes exact asset/issuer-or-pool; storage comparison uses key/value XDR rather than decoder
presentation. Exact finite decimal equality needs no arithmetic/context rounding. Unknown/null
fields never become zero. Retrieval/export times, moving RPC retention/latest-ledger counters
and decoder descriptions are excluded; source/retrieval/cache/ledger provenance stays visible.
At most 2000 projected/union fields are compared; unsupported/ambiguous/oversized evidence is
Not comparable, never a partial no-change claim. Full snapshots remain available. Changes are
observations between reads, not complete history, transfers, ownership, causation or atomic state.

Current/Previous/Change comparison tabs expose original evidence and readable before/after
fields. Separate comparison CSV/JSON exports contain changes/provenance; full pair JSON retains
both documents without repeating raw evidence per CSV row. Portable bookmark JSON still excludes
snapshots, pair metadata and batch reports. Source startup smoke checks persisted exact pairs.
No native builds/uploads are run for this slice; latest validated binaries remain 0.0.23.
Mac Intel remains excluded. The next planned feature is saved-investigation snapshot comparison:
choose two observations of the same resource, preserve originals/notes and compare with explicit
network/issuer and coverage safeguards.

## V0.0.25 implemented slice — saved investigation snapshot comparison

In Investigations, select a numbered saved entry and choose **Compare selected snapshot
(offline)**. The selected entry is the baseline and the second picker offers other observations
of the same resource in that investigation. The direction follows the user's selection.
Both entry and evidence identities must match the full saved network and address or
case-sensitive asset code and issuer. Legacy native XLM labels with a trailing colon are
recognized without merging issued XLM. Both saved asset statistics layouts are supported.

Compare account sequence, home domain and balances/trustlines by exact issuer or pool;
asset type, statistics and flags; or known contract availability, executable, WASM hash,
modification ledger, TTL and instance storage by raw key/value XDR. Keep original amounts,
unreported fields and explicit nulls distinct. Only compare up to 2,000 projected/union
fields. Refuse unsupported, ambiguous, mismatched or oversized core evidence with an
explicit status and no partial diff.

Show original source/retrieval provenance, document creation times, supplemental evidence
counts, and saved contract event coverage separately for both entries. Changes to loaded
activity, counterparties, events, specifications, SAC checks, or explicit storage reads
are outside the field comparison. Transactions and traces remain available as saved evidence.
Observed differences describe the selected snapshots and do not establish flow or causation.

Comparison reads committed local evidence and keeps the selected pair pinned during any
background reload. CSV/JSON exports contain the selected entry numbers, scope, provenance,
status and field changes. Comparison reports omit investigation names, notes and labels.
Full original evidence stays available through the library and investigation export.
No SQLite schema change, migration, cache change, or new dependency is required.
Native packaging remains manual. The latest validated native bundles are 0.0.23.

The next planned slice is investigation organization. Add offline search and filters by
case name, label, resource identity, and network, with safeguards for unsaved annotations
when the visible selection changes.

## V0.0.26 implemented slice — offline investigation organization

The Investigations library applies local substring search to saved case names, comma-separated
labels and saved resource identity fields. An exact-label filter matches one complete label.
Text comparison ignores case and outer whitespace without normalizing the identities stored in
evidence. Notes, drafts and raw evidence are outside the search scope.

A Mainnet or Testnet filter requires at least one saved entry on that network. When a query
matches a resource identity, the matching entry must itself be on the selected network. Case
name and label matches require any entry on the selected network. All networks includes cases
without evidence. Filters change the case list while the complete case stays available when
opened or exported.

Apply filters together with the button or Enter. Counts distinguish matching from total cases.
Retain selection by stable saved ID and keep its editor and open evidence when the case stays
visible. Confirm before filtering or switching away from an unsaved draft. Declining restores the
previous controls or selection. Explicit saves reveal a case that leaves the active scope and
explain any filter reset. A live refresh reloads the matching case and preserves locally edited
fields alongside newer saved annotations.

Search and filters are session-only. They need no network, database migration, dependency change,
or additional data indexing. Native packaging remains manual.

The next planned slice is saved transaction evidence comparison. Compare observations of the same
transaction hash and network, keep operation and effect provenance, and distinguish differences
in loaded evidence from differences in supported fields.

## V0.0.27 implemented slice — saved transaction evidence comparison

Investigations can compare two saved observations of the same transaction hash and network.
Compare reported summary fields and exact fee stroops, available envelope/result/result-meta
XDR, raw operation fields by full operation ID, and explicitly loaded effects by canonical
operation-effect cursor. JSON object order and navigation links are excluded. Raw monetary
text, value types and array order remain exact, including formatting differences.

Reparse saved transaction and effect JSON offline to check identities, summary consistency,
execution order, canonical effect identity, requested/continuation cursors and normalized
effect values. Refuse incompatible evidence with no partial report. Limits are 2 MB per raw
JSON object, 2,000 fields and 4 MB of projected values per observation, and 2,000 union fields.
Legacy saves without effects stay readable and show their unknown coverage.

Each side retains source, original retrieval time, document time, loaded/reported operation
counts, partial status, saved result interpretations, and per-operation effect page source/time,
cursors, loaded count and limit/end-of-available-results state. Saved result interpretations
remain context alongside the reported fields. No new consensus verification is asserted.
The report describes differences between observations and does not assert transaction mutation
or reconstruct missing effect history. CSV/JSON freeze the displayed report and exclude
investigation names, labels and notes. Original entries and annotations remain intact.

Source and frozen startup checks reopen disposable saved transaction observations and compare
a local effect through the production dialog and JSON export. Native builds and workflow uploads
completed for Linux x86_64, Windows x86_64 and macOS arm64 for this slice. The source and native
runs each passed all 587 tests per platform. Each extracted native app passed eight offline
checks with its native Qt display plugin. Reports/screenshots were downloaded and reviewed.
The release documentation records artifact links, exact build commit, sizes and signing limits.
Mac Intel remains excluded.

The next planned slice is saved graph and timeline evidence comparison. Match observations by
root account and network, expose filters and coverage for each side, and compare loaded
relationships and evidence identities while keeping original sources available.

## V0.0.28 implemented slice — saved graph and timeline comparison

The offline investigation comparison dialog accepts expanded_graph and trace_timeline entries.
Choose a second observation of the same saved type, root G-address and network. Compare
directional relationships by sender/recipient/asset identity, exact totals and supporting
operation IDs. Match individual direct-transfer/path/merge observations by operation ID with
their transaction, full network/asset/endpoint identity and exact amounts. Compare equivalent
decimal/time representations without rewriting original evidence. Keep merge balances unknown
and path-payment source/destination observations separate.

Each side exposes original account/page source, retrieval/cache/cursor context, applied
asset/time/type filters, route target/direction, account focus, exclusions, expansion limits,
unfetched accounts, timestamp ambiguity and timing gaps. Different display order stays in scope.
Unreported evidence can reflect a changed selection or fetch boundary and remains unknown.
Reports do not infer fund continuity, cross-hop amounts or complete history.

Validate saved context, exact aggregate support, timeline/evidence consistency and source
references. Refuse ambiguous, incompatible or oversized comparisons without partial output.
Bounds are 1,000 saved rows, 2,000 projected/union operation/relationship records and 4 MB each
for projected values and context per observation. Full 1,000-operation timelines remain
supported. Older graph rows without record-kind/type fields keep their unknown type.

CSV/JSON freeze the displayed changes/scope/provenance without case names, notes or labels.
Original saves remain intact. Startup checks compare two saved selections using disposable
local evidence. The current native bundles are 0.0.27; this slice updates source.

## V0.1 readiness review — 2026-11-21

This review maps the original section 30 checklist to implemented entry points. Functional
coverage describes available bounded workflows. Acceptance and release qualification need
their own evidence before a V0.1 release is declared complete.

| Original roadmap items | Current implementation | Remaining qualification |
| --- | --- | --- |
| 1–3 account, transaction and contract search | Validated G-address/hash/C-address lookups through Horizon/RPC | Fresh live endpoint acceptance checks |
| 4–6 account overview, balances and trustlines | Sequence/home domain, exact balances, full issuer/pool identity, trust limits and authorization | Broader account identity/authority fields from sections 21 and 37 |
| 7–10 transaction history, operations, payments and details | Independent pagination, ordered instructions, supported explanations/raw fields and result/effect evidence | Interactive review of errors, partial data and unsupported formats |
| 11–12 counterparties and simple graph | Evidence-backed direct totals, bounded expansion, path/merge observations and timeline tools | Interaction/performance/usability review on target platforms |
| 13–14 JSON and CSV | Local exports with exact values, source/coverage and annotation controls | Export acceptance with realistic investigations |
| 15–16 network switching and SQLite cache | Network-scoped lookups/storage, stale-result rejection, optional expiring cache | Interactive cancellation/network/cache regression checklist |
| 17 polished Linux/macOS/Windows Qt UI | All three native builds pass automated startup checks in 0.0.27 | Polish and manual clean-machine acceptance |

The first 16 functional roadmap areas have implementations. Item 17 has a working
cross-platform UI and automated native checks, with polish and manual qualification still
open. The first-milestone acceptance criteria in section 44 also require a separate live
endpoint check. Automated fixture tests alone do not close that criterion.

Before first-release completion, the remaining workstreams are:

1. Account-detail completion from the wider first-build requirements. Add signer keys/weights,
   low/medium/high thresholds, account flags and available sponsorship data with exact
   provider provenance and compatibility for older saved/cached observations.
2. Acceptance and UI hardening. Review loading, cancellation, errors, missing/partial data,
   compact displays, graph interactions, larger local investigations and export flows.
3. Release qualification. Run fresh live read-only endpoint checks, interactive clean-machine
   testing on Linux/Apple Silicon/Windows, resolve findings, and publish the documented V0.1
   release. Signing, installers and updates can be separately scoped where they remain planned.

The longer specification also describes potential trades/offers and asset interaction views,
live watchlist monitoring, broader local/history indexing, Hubble, advanced contract invocation
interpretation, clustering and heuristics. Those are later capability areas. They are not
requirements to postpone the deliberately small section 30 V0.1 workflow indefinitely.

The next planned implementation slice is account authority and security details. Show signer
keys/weights, thresholds, flags and available sponsorship information alongside network/source
evidence, preserving read-only behavior and compatibility with older observations.

## V0.0.29 implemented slice — account authority and sponsorship

Overview now has Balances and Authority & sponsorship tabs. The authority pane shows reported
low/medium/high thresholds, the matching account Ed25519 master-key weight, issuer flags,
signer key/type/weight and signer reserve sponsor, account reserve sponsor/counters,
subentries and last-modified ledger. Balance rows retain available reserve sponsors.
The existing Horizon account response supplies these fields with the original network,
source, retrieval time and cache label. No extra lookup or authorization operation is added.

Known Ed25519, preauth, SHA-256 hash and signed-payload signer encodings are validated with
the SDK, including canonical signed-payload round-trip checks. Unknown future types retain
bounded key text with an explicit label. Validate unsigned weight/threshold/count/ledger
ranges, boolean flags and G-address reserve sponsors. Preserve zeros/false values and keep
missing values unknown. Invalid optional fields carry warnings while base balances remain
available. Refuse an entire malformed/duplicate/oversized signer selection as unavailable.
Bound signer selections to 100 records and retained raw configuration to 2 MB.

The raw tab preserves reported configuration and balance sponsorship identity/row positions.
Exports, investigations and watchlist snapshots include the available fields. Comparisons
match signers by exact type/key and compare known weights, thresholds, flags, sponsors,
counts and ledger context. Raw formatting and warning prose stay outside state comparison.

Old cache objects remain readable by filling only the new Account.authority and Balance.sponsor
fields as unknown. Existing revision-4 keys, expiry and original retrieval times remain valid.
New normalized types pass codec validation and all other missing/extra fields still fail
closed to live fallback. Saved historical documents remain intact and retain their unknown
coverage. SQLite schema and dependency versions require no changes.

Public configuration is an observation at retrieval time. Effective authorization depends
on transaction/operation requirements and signer types. Reserve sponsorship describes reserve
responsibility without attributing key ownership. Search/network invalidation clears the pane
and the existing generation checks reject late results. The current native apps are 0.0.27.

## V0.1 readiness follow-up — 2026-11-22

The account-detail workstream identified in the 2026-11-21 review is implemented in 0.0.29.
The remaining first-release workstreams are acceptance/UI hardening and release qualification.
This closes the planned signer/threshold/flag/sponsorship gap while the original release
acceptance criteria still require interactive review and fresh live endpoint checks.

The next planned slice is V0.1 acceptance and UI hardening. Review loading/cancellation,
errors, unavailable and partial data, compact displays, graph interactions, export flows
and larger saved investigations. Fix reproducible issues and record the actual checks
before moving to interactive clean-machine testing and release qualification.

## V0.0.30 implemented slice — acceptance and local evidence safeguards

Export controls now report failures while preparing evidence before opening a destination
picker. Existing files remain untouched when a selected snapshot is unavailable. Short
cached payment rows remain readable but cannot enable asset navigation without a complete
identity. Existing exact values, network separation and atomic export writes are retained.

Investigation notes/name/labels use targeted updates to the latest committed case. Only
fields edited in that view are changed. Evidence saves and explicit refresh completion
append under a SQLite write lock, so another view's newer annotations and observations
survive. Deleted investigations are not recreated by stale views. Failures retain drafts
and roll back the update, including the existing 20 MB bound. Concurrent edits to the same
annotation field retain the last successful save; versioned annotation merging is outside
this local persistence safeguard. Database schema, dependencies and old evidence are unchanged.
Existing investigation/watchlist reads no longer assign the same schema version on every
connection. Initialize unversioned storage once, avoiding repeated disk transactions and
allowing reads of committed state during an uncommitted local edit. Unknown versions fail
without being overwritten.

Regression coverage includes unavailable export preparation, short payment selection,
two stale case views, deleted-case draft retention, four independent concurrent evidence
appends, and a rejected oversized write with complete rollback. Populated macOS UI examples
were reviewed using synthetic fixtures and temporary databases, without live requests.
Local screenshots and their capture helper are excluded from Git and source/wheel packages.

The [acceptance record](docs/ACCEPTANCE.md) separates automated source checks and fixture UI
review from release gates that remain open. This source version does not declare V0.1 complete
or imply new native bundles. Latest validated native applications remain 0.0.27.

The next planned slice is release qualification: fresh read-only Horizon/RPC checks,
interactive clean-machine testing on Linux, macOS Apple Silicon and Windows, fixes for
verified findings, and a documented V0.1 candidate. No Mac Intel build is planned.


## V0.0.31 implemented slice — release qualification automation

An explicit `--live-check --live-report <path.json>` mode uses production Horizon/RPC
parsers without opening desktop libraries. Check both networks independently, verify
passphrases/health, inspect public account/activity/transaction/effects/asset samples, and
read an event-selected contract, available event pagination, native-XLM SAC and a pinned
WASM specification only when sampled. Retain public identifiers, providers, UTC times,
cursors, ledger ranges and independent failures. Never infer absent history or ownership.

Qualification is bounded to 64 requests and 150 seconds per network. Discovery uses one
recent transaction page and one 20-event page within 50 recent ledgers. Reject transaction
writes and foreign origins before transport access. No arbitrary storage enumeration,
user keys, wallet creation, signing or transaction submission is involved. A missing WASM
sample or explicit storage key remains untested live coverage, with offline fixture coverage
recorded separately. Normal launches do not run qualification requests.

Native packaging now feeds separate fresh-runner qualification jobs for Linux x86_64,
macOS Apple Silicon and Windows x86_64. Verify archive checksums and clean source/version/
architecture manifests, extract and launch the frozen program in a disposable directory
without installing project/Qt/SDK dependencies. Verify native Qt plugins, eleven offline
startup/desktop workflows and read-only live checks from that executable. New Qt widget
clicks cover nine-page compact navigation, saved notes/labels reopening and invalid-search
recovery. Runtime schemas/dependency versions are unchanged; Mac Intel remains excluded.

The acceptance record distinguishes automated hosted-runner checks from interactive
clean consumer-machine acceptance. The manual record template leaves OS approval prompts,
file dialogs, graph gestures, accessibility and other interactive checks explicitly pending.
The completed source run passed 661 tests per platform, lint, locked version/dependency checks
and source archive/wheel builds. Native build and fresh-runner qualification passed on all
three targets from clean source `6fd97686a644cc9eb252080e20462209d631e5ba`. Each frozen app
passed eleven offline checks and bounded live workflows on both networks. Reviewing the
initial Windows screenshot exposed unreadable native tabs; explicit dark tab styling fixes
the contrast in the final reviewed build. Native binaries and local GUI captures remain outside Git.

Testnet payment-history timeouts occurred in the first Linux/macOS qualification attempt
and the second macOS attempt. Failed qualification jobs were rerun against unchanged archives;
Linux then passed on attempt 2 and macOS on attempt 3, with Windows passing on attempt 1.
Retain those failed observations as an availability limitation. Successful samples do not
prove continuous provider health. Built-in SAC samples did not exercise live WASM
specifications or explicit storage-key queries. Exact run links, artifacts, request counts,
retained ledger ranges and outstanding checks are recorded in docs/ACCEPTANCE.md and
docs/RELEASES.md. Interactive clean-machine acceptance remains Not run. This version does
not declare V0.1 complete or publish a stable release.

Next planned slice: interactive candidate acceptance on the three target desktops, fixing
verified findings and closing the remaining V0.1 gates before release publication.


## V0.0.32 implemented slice — interactive review and desktop access

Review the verified 0.0.31 macOS arm64 candidate on the available development host: normal
launch, live public account lookup, native JSON/CSV destination panels, cancel, export
parsing, declined overwrite and recoverable error feedback. This is partial native UI
evidence; it does not establish clean-machine acceptance or Gatekeeper approval.

Correct horizontal/zero-delta trackpad events that unintentionally zoomed out. Direct and
expanded canvases gain bounded keyboard plus/minus zoom and zero-to-fit, retaining ordinary
arrow panning. Add native Navigate page/search menus, Command/Ctrl+1–9 page shortcuts,
important accessibility names and visible focus borders. View → Text size supplies session-only
100/125/150/200-percent text enlargement while preserving loaded evidence and search/network.
The system's display scaling, system dialog sizing and graph node labels retain their own scope.

Nine new synthetic Qt cases cover navigation, trackpad boundaries, pixel scrolling, keyboard
zoom/fit, text sizing and node dragging with retained arrows/evidence. Runtime dependencies,
local schemas, provider endpoints, network separation and export formats are unchanged.
The source version is 0.0.32; uploaded portable candidates remain 0.0.31. Source CI passed
670 tests per platform and package checks. A clean-source local macOS 0.0.32 archive passed
eleven frozen-app checks and native menu/text/export review; it is not uploaded. Detailed
source identity, observed results and untested gates are in docs/INTERACTIVE_ACCEPTANCE.md.

Next planned slice: complete remaining clean-machine interactive acceptance on Linux and
Windows and macOS quarantine, physical gestures, scaling and screen-reader checks; resolve
findings, repeat exact native candidate qualification and prepare a V0.1 release candidate.
No V0.1 completion or stable release is implied.


## V0.0.33 implemented slice — native keyboard traversal and acceptance follow-up

Native review finds that a text/list-only Tab policy can skip contract format and durability
selectors and buttons. Choose Qt all-controls traversal before creating the application
windows and dialogs. Tab/Shift+Tab reach enabled controls with ordinary focus policies;
disabled controls remain skipped. This affects only the running application and does not
change OS keyboard/accessibility preferences, system approval panels or native file dialogs.
Two regression cases cover the restricted-policy scenario, selecting an XDR format without
network I/O, button access, disabled-control skipping and leaving controls in both directions.

Live Mainnet review loads a pinned WASM contract specification and exports 27 declarations
through a native panel, including accepted replacement of a disposable review destination.
An explicit symbol-key read retains a no-entry response with full identity and ledger
uncertainty. The corrected native app reads and exports one explicitly supplied persistent
key with exact bytes, network and ledger/TTL evidence. A real read-only export destination
produces a recoverable error with original evidence retained; a writable retry succeeds.
Native pointer/keyboard review covers node drag/arrow updates, wheel zoom, scrollable pan,
keyboard fit and transaction evidence in a populated seven-relationship/20-record direct
graph. Detailed bounded observations are in docs/INTERACTIVE_ACCEPTANCE.md. Published protocol source is only sample/key
selection context, not proof that a deployed executable matches that source. No functions
are executed, no storage keys enumerated and no transactions signed/submitted.

Version 0.0.33 keeps runtime dependencies, schemas, providers and export formats unchanged.
Source CI passes 672 tests per platform, lint, locked dependency/version checks and source
archive/wheel builds. A clean-source local Mac 0.0.33 archive passes eleven frozen-app checks
and the native review above. At the November 29 source update, uploaded native candidates
remained 0.0.31; local review builds
and captures stay outside Git. These checks do not certify expanded graphs, physical
multitouch/momentum behavior or assistive readers on unavailable target desktops.
Next planned slice: close remaining clean-machine, platform approval, physical gesture and
assistive-reader gates on available target desktops, resolve findings and requalify an exact
V0.1 candidate. Automated/source checks do not complete unavailable interactive checks.


## V0.0.33 follow-up — native uploads and requalification, 2026-11-30

Build and upload portable 0.0.33 Linux x86_64, macOS Apple Silicon and Windows x86_64
candidates from clean source `d70b243c1595b1473ff5a980855eb303d2488b00`. They include the
menu/text/graph access improvements and native keyboard correction. Mac Intel remains
excluded. No application code, runtime dependency, schema, provider or format changes;
software version stays 0.0.33. Binaries are 30-day workflow artifacts outside source Git,
with adjacent checksums, clean-source manifests and separate small validation reports.
Local Software GUI captures/exports and private application data remain excluded.

Source CI and all three native package jobs pass 672 tests per platform. Each built archive
and separate fresh-runner check passes eleven offline workflows with native Qt plugins,
without installed project/Qt/SDK launcher packages. Linux/Windows pass bounded live
Horizon/RPC checks on both networks on attempt 2. Mac passes Mainnet and both RPC checks,
but Testnet payment-history requests time out on three sampled accounts/attempts. Its live
qualification remains incomplete and the overall workflow is failed. Preserve every failed
report; failed-job retries reuse unchanged archives and do not omit provider checks.
Root cause remains unestablished. See docs/RELEASES.md and docs/ACCEPTANCE.md for exact
archive identities, report links, request counts, ledger ranges and platform limits.

Built-in SAC samples do not exercise WASM specifications or explicit storage-key reads.
Short Testnet histories do not supply second activity pages or failed transactions. These
bounded observations do not prove lifetime coverage, continuous endpoint health or clean
consumer-machine usability. New hosted Mac bytes differ from the locally reviewed archive;
earlier manual observations stay tied to their own exact candidate.

Next planned work: investigate Testnet payment-history timeouts and repeat the Mac live
gate; complete clean Linux/Windows and remaining Mac OS approval, native dialog, physical
gesture, display-scaling and assistive-reader review. Resolve observed failures, then qualify
an exact V0.1 release candidate. Uploaded pre-alpha apps do not complete V0.1 acceptance.
