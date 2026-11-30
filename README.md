# PolarStellar

### Navigate the Stellar network.

An open-source desktop investigation toolkit for Stellar, with read-only Soroban contract and event inspection.
Explore accounts, inspect transactions, and understand relationships between counterparties
from a local desktop workspace.

**Current version: 0.0.33 · Pre-alpha**

**Linux-first · Cross-platform Python / Qt application**

[Getting started](#getting-started) · [Features](#features) · [First investigation](#your-first-investigation) · [Roadmap](#roadmap) · [Changelog](CHANGELOG.md)

---

## About the project

PolarStellar brings account information, transaction explanations, and relationship analysis
into one desktop tool. Its focus is helping you understand what happened on the network
and which records support that interpretation.

The name combines **Polestar**, a reference point for navigation, with **Stellar**.
That navigation theme guides the product: start with an account or transaction, inspect
its activity, and follow the evidence to connected accounts.

The application is useful for exploring payment activity, checking asset and trustline
information, investigating transaction instructions, and examining direct counterparties.
It is read-only: no private keys are required, and it does not sign or submit transactions.

PolarStellar is an open-source project, **not affiliated with the Stellar Development Foundation**.

## At a glance

| Area | Available in 0.0.33 |
| --- | --- |
| Account lookup | G-address validation, exact balances/trustlines, signers, thresholds, flags, and reserve sponsorship |
| Recent activity | Transactions, operations, and payments with independent pagination |
| Transaction inspection | Status, ledger, fees, memo, ordered operations, checked result codes/merge balances and live effects |
| Counterparties | Incoming/outgoing totals by asset, with supporting operation evidence |
| Relationship graph | Bounded multi-hop expansion, local time/type filters, direct-transfer routes, separate path/merge evidence and chronological timelines |
| Local caching | Optional SQLite snapshots with expiry and clear-cache controls |
| Contracts | Read-only instances, explicit storage-key reads, pinned declared specifications, candidate event fields and paginated RPC events |
| Assets | Issued-asset discovery, exact statistics, native XLM, and locally derived/live-checked Stellar Asset Contract links |
| Investigations | Searchable local evidence collections, notes, explicit refresh, and resource/transaction/graph/timeline comparison |
| Watchlists | Local lists, offline filters, portable JSON, annotations, manual batch refresh and snapshot-pair comparison |
| Local export | CSV and JSON snapshots with source, coverage, and supporting evidence |
| Networks | Separate Mainnet and Testnet investigations |
| Release checks | Opt-in bounded live checks and separate fresh-runner native qualification |
| Desktop access | All-controls Tab traversal, native page/search menus, keyboard graph zoom/fit and session text sizes up to 200% |

> **Pre-alpha:** native portable builds are unsigned preview applications. System installers,
> signing/notarization, storage-key discovery and source-code verification remain planned.

## Getting started

### Native downloads

The [Native builds workflow](https://github.com/damianpitt/polarstellar/actions/workflows/native.yml)
runs manually and produces Linux x86_64, Windows x86_64, and macOS Apple Silicon bundles.
Check each candidate's recorded validation status before downloading. Draft releases
are visible only to repository maintainers; published downloads will appear on the
[Releases page](https://github.com/damianpitt/polarstellar/releases).

Current source and latest uploaded native candidate: **0.0.33**. Download the Linux x86_64,
Windows x86_64 or macOS Apple Silicon archive/checksum artifact from the
[native build and qualification run](https://github.com/damianpitt/polarstellar/actions/runs/46326579187).
All three extracted apps passed eleven offline desktop checks on separate fresh hosted
runners. Linux and Windows also passed bounded live Horizon/RPC checks on both networks.
macOS passed Mainnet and both RPC checks, but Testnet Horizon payment requests timed out
in three attempts. Its live qualification remains incomplete, so the overall native run
is not green. These are pre-alpha candidates; passing samples do not establish continuous
provider availability.

Separate `native-validation-<target>` and `qualification-<target>` artifacts contain small
manifests, reports and screenshots. See [release documentation](docs/RELEASES.md) for direct
downloads, sizes, tested commit, rerun history and coverage limits. Artifacts expire after
30 days. Interactive clean-machine review and public release publication remain pending.

Extract the complete archive, then launch the Linux executable, Windows `.exe`, or macOS
`.app` inside `PolarStellar`. Runtime Python/uv installation is unnecessary. Keep the bundled
libraries with the executable. Check the matching `.sha256` file and validation report.
These are portable apps rather than system installers; Windows builds are unsigned and
macOS builds are ad-hoc signed, without notarization.

The uploaded apps include the **Navigate** page/search menus, **View → Text size** (100–200%)
and focused-graph **+ / − / 0** zoom/fit keys. Page shortcuts are Command+1–9 on macOS and
Ctrl+1–9 on Linux/Windows; the standard Find shortcut focuses and selects investigation
search. Text size applies to this session and preserves loaded context. At larger sizes,
use the existing page/table scrolling. See the [interactive review](docs/INTERACTIVE_ACCEPTANCE.md)
for macOS observations and pending three-platform acceptance.

Version 0.0.33 makes Tab and Shift+Tab reach normal enabled selectors and buttons even when
the native theme limits traversal to text/list controls. This applies within PolarStellar
and does not change OS preferences. Native approval panels and system file dialogs retain
their own keyboard behavior.

See [native builds and release validation](docs/RELEASES.md) for dependencies, architecture
selection, platform approval prompts, local builds, and exact validation limits.

### Requirements for running from source

- Git to clone the repository.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) to manage Python and dependencies.
- A desktop environment capable of running Qt applications.
- Internet access for live Stellar lookups.

Python **3.12** is the development baseline. The repository includes a Python version file
and a dependency lockfile for reproducible setup.

### Install and launch

```sh
git clone https://github.com/damianpitt/polarstellar.git
cd polarstellar
uv sync --locked
uv run polarstellar
```

Check the installed application version:

```sh
uv run polarstellar --version
```

### Platform notes

Linux is the primary target. Source checks run on Linux, macOS and Windows. The separate
native workflow builds on Ubuntu 22.04, macOS 15 (Apple Silicon), and Windows Server
2022, then launches each extracted bundle with its native Qt display plugin. This preview
validation does not establish compatibility with every OS version or replace clean-machine
interactive testing. See the release guide for the current platform scope.

On Ubuntu 24.04, if startup reports a missing `libEGL.so.1`, install the Qt graphics dependency:

```sh
sudo apt-get install libegl1
```

## Your first investigation

1. **Select Mainnet or Testnet.** Choose the network containing the account you want to inspect.
2. **Paste a Stellar G-address and select Inspect.** Review its balances and trustlines.
3. **Open Transactions, Operations, or Payments.** Each section starts with 20 records, newest first.
4. **Select Load more.** Fetch older records without losing the rows already displayed.
5. **Open a transaction.** Double-click a row or use **Open selected transaction** to inspect it.
6. **Open Graph.** Review direct counterparties, filter by asset or direction, and inspect the evidence.

You can also paste a **64-character transaction hash** directly into search to open its details.

## Features

### Account overview

Inspect an account's sequence number, home domain, XLM balance, and issued-asset balances.
Trustline information includes the asset issuer, trust limit, and authorization status.

Addresses are checksum-validated before requests are sent. Amounts retain their exact
values, and issued assets remain distinguished by both their code and issuer.

### Account authority and sponsorship

In **Overview**, choose **Authority & sponsorship**. Review low, medium and high threshold
weights, the reported master-key weight, issuer flags and the full signer selection.
Each signer keeps its key, type, weight and available reserve sponsor. Ed25519 public keys,
preauthorized transaction hashes, SHA-256 hash keys and Ed25519 signed-payload keys have
encoding checks. Future types keep their public key text with an unrecognized label.

The same pane shows the account reserve sponsor, reserves sponsored by/for the account,
subentry count and last-modified ledger. **Balances** adds a **Reserve sponsor** column.
The fields follow Horizon's account response. The existing lookup supplies all these details.
See the [Horizon account reference](https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/accounts/object).

Reported zeros and false values stay distinct from **Not reported**. A missing master-key
entry leaves its weight unreported. Invalid optional fields carry warnings while valid
balances remain available. A malformed or ambiguous signer selection is wholly unavailable.
The pane's **Raw reported fields** tab retains the reported configuration, including invalid
values where representable. Limits are 100 signers and 2 MB of raw configuration JSON.

The network, source, original retrieval time and cache label remain visible. This is public
configuration observed at that time. Effective authorization depends on the transaction,
operation requirements and signer type. Reserve sponsorship describes reserve responsibility.

Exports and saved snapshots include available authority and sponsorship. Comparisons match
signers by full type/key, so reordered lists do not create changes. Older saved/cached
accounts show unknown fields until a new observation supplies them. Normal cache expiry and
retrieval times still apply. Turn **Use local cache** off and inspect again for available live fields.

### Recent activity

Transactions, Operations, and Payments each maintain their own pagination position.
A failed page request can be retried without discarding existing rows.

Loading is asynchronous and cancellable. Starting another search or changing networks
invalidates old requests so late responses cannot overwrite the current investigation.

### Transaction inspection

The transaction inspector displays:

- Success or failure, ledger, and creation time.
- Source account, fee payer, and charged fee in XLM and stroops.
- Memo and operations in execution order.
- Each operation's source account and readable explanation where supported.
- Raw Horizon transaction and operation data for closer inspection.

Readable explanations cover common payments, path payments, account creation and merging,
trustline changes, offers, and recognized account-option changes.

Failed instructions are marked as **not applied**. Unsupported operation types retain raw
data, and incomplete operation lists are labeled explicitly.

### Transaction results and operation effects

The transaction inspector decodes available `result_xdr` locally when the matching
`envelope_xdr` and a complete ordered operation list are available. It checks the searched
network's envelope hash, fee, status, transaction source/fee payer, operation types/sources
and Horizon operation-ID ledger/index positions before assigning result codes. Fee-bump
structures also check the inner hash/status. Missing, malformed, partial or mismatched
optional evidence produces a **RESULT LIMITATION** notice while basic transaction data
and raw fields stay readable.

For a successful account merge, a checked result can provide the exact transferred XLM
balance in both stroops and seven-decimal XLM, with matching envelope endpoints. Failed
transactions never expose an applied merge amount, even when an individual operation
result reports success before rollback. These are **Horizon-reported results checked for
structure and identity**, not independent consensus or signature verification. General
transaction-meta decoding and result payload interpretation beyond codes/merge balances
remain outside this slice.

Open **Operation effects**, choose a loaded operation, and click **Load effects / next 20**.
Each click requests one ascending page on the selected network, with its own cursor per
operation and a limit of **five pages / 100 effects per operation**. Opening the tab or
changing selection makes no request. Effects load live, separately from cached transaction
snapshots; the selected public operation ID is sent to that network's fixed Horizon
endpoint. Failed/unloaded transactions cannot load applied effects in this view.

Loaded pages retain operation/network/cursor, source and original retrieval time. Every
record must match the requested operation's compound cursor, padded effect identity and
source operation link; returned links are checked but never followed. Account credits,
debits, creation and removal have readable details and exact known amounts/issuers;
other effect types retain raw data without invented transfer semantics. Loading failures
retain prior pages/cursor for retry. Cancellation/reload/close reject late results; changing
the selected operation during a pending request keeps its original query and stores an
accepted page under its original operation.

For merge comparison, the view requires an exhausted loaded effects selection with exactly
one destination XLM credit and one source-account removal, plus the checked result amount.
Agreement, incomplete/ambiguous evidence and **CONTRADICTION** are labeled separately.
Credits are never summed into a guessed merge balance. End-of-results is not proof of
complete history; a full fifth page keeps comparison incomplete. Both sources remain
available for inspection, regardless of comparison outcome.

Inspector CSV/JSON and **Save transaction** include decoded results, original raw evidence,
all explicitly loaded effects pages and comparison notices. Saved snapshots reopen offline;
resource refresh saves a new base transaction/result snapshot without automatically fetching
effects. Existing graph/timeline snapshots retain unknown merge amounts and their original
scope; inspector enrichment does not rewrite them or enter direct totals/routes.

Cache format keys move to revision 4 for enriched transaction containers. Older cached
snapshots miss/refetch on explicit lookup (including account/activity snapshots sharing
the key revision); cache database schema/TTL and saved historical JSON stay unchanged.
Refused result enrichment is retried live instead of cached as a complete one-day transaction.
Basic transactions with absent optional XDR may still be cached with **Not provided** shown.

See Stellar's [operation effects API](https://developers.stellar.org/docs/data/apis/horizon/api-reference/retrieve-an-operations-effects),
[result XDR definition](https://github.com/stellar/stellar-xdr/blob/main/Stellar-transaction.x)
and [Horizon operation-ID format](https://github.com/stellar/go-stellar-sdk/blob/main/toid/main.go).

### Counterparty analysis and graph

The Graph section derives relationships from the Payments records loaded for the current
account. It groups exact incoming and outgoing totals by counterparty and asset.

Select a counterparty row to see its supporting operations. Double-click an evidence item
to open the corresponding transaction.

| Action | Result |
| --- | --- |
| Filter by asset or direction | Focus the graph and counterparty table |
| Drag a node | Reposition it and its connected arrows |
| Scroll over the graph | Zoom in or out |
| Drag the background | Pan the view |
| Select Fit graph | Bring the displayed graph into view |
| Right-click a node | Copy its full address |
| Double-click a node or counterparty row | Start an investigation of that account |

The graph shows up to **30 filtered counterparties**, ranked by operation count. The table
retains all fetched relationships. Graph and Payments share the same **Load more** state.

### Graph expansion and observed routes

In **Graph**, load Payments and choose **Explore multiple hops**. The expanded window
starts from up to the first five loaded root pages. Select a discovered account and
choose **Expand / load next 20** to fetch one page. Repeated clicks load older records
for that account; other accounts keep their own cursors. There is no automatic crawl.
Double-click a graph node to select it for expansion, drag to reposition nodes, scroll
to zoom, or use **Fit graph**. Failed requests can be retried; Cancel retains loaded data.

Expansion is limited to **three hops**, **ten fetched accounts**, and **five pages
(100 records) per account**. Depth is the shortest undirected discovery distance from
the root; directed routes are a separate query. The canvas shows up to **40 nodes**,
while the tables and exports keep all filtered evidence. The account selector also
includes discovered nodes outside the canvas limit.

Choose an asset (including its issuer), a target, and **From root** or **To root** to
list up to 100 simple directed routes, each at most three edges. Routes never revisit
an account or cross asset identities. Direction affects routes; the edge table shows
all connections for the selected asset. Select an edge for its supporting operations;
double-click evidence to open the transaction inspector.

These are **observed connections**, not proof that the same funds flowed through a
route, that transfers occurred in chronological order, or that accounts share an owner.
Amounts are never summed across hops. Only successful direct payments and account
funding contribute to numeric totals and same-asset routes. Path payments and merges
are separate relationship observations, described below. Overlapping pages are deduplicated by operation ID; conflicting
observations are excluded. No route in loaded evidence does not prove no connection.

The coverage panel records each fetched account's loaded time range, source, retrieval
times, cache labels, and pagination/limit status. Unfetched accounts and excluded
operations are identified in exports. End-of-results is not proof of lifetime coverage.
Normal cache settings apply to expansion requests; more public addresses are sent to
the selected Horizon endpoint only when you choose to expand them.

Export CSV/JSON from the expanded window, or choose **Save expanded graph to selected
investigation**. Saved snapshots include filtered edges, exact evidence, route query,
limits, and per-account provenance. They reopen in the offline evidence viewer and
are not refreshed by the single-resource refresh button. Build a new trace to capture
newer graph evidence. Closing the trace discards its unsaved expansion; changing the
root investigation or network closes it and rejects outstanding results.

### Asset discovery and filtering

In **Assets → Discover assets**, enter an optional exact **asset code**, an optional
checksum-valid **issuer G-address**, or both. Leave both blank to browse Horizon's
issued-asset statistics. Choose **Search / restart** to load the first **20 records**,
then **Load more (20)** for another page. Code filters are case-sensitive and match whole
codes; they are not prefix, name, or free-text searches. Edited filters take effect only
on Search / restart; existing rows and exports retain their submitted query and network.

Each row retains its full code/issuer identity and shows available authorized-account
counts, exact authorized-account balances, asset type and approval flag. Unknown fields
stay unknown. Same-code assets from different issuers are different resources. These
statistics are not circulating supply, prices, market value, asset rankings or endorsements.
Native XLM, liquidity-pool shares and standalone contract tokens are outside this catalog.
An `XLM` code search finds **issued assets named XLM**. Inspect native XLM in **Inspect asset**
with an empty issuer.

Select a row and choose **Inspect selected asset**, or double-click it, to open its exact
code/issuer pair in the existing inspector. Inspection performs a separate lookup; newer
statistics may differ. Return to Discover assets to keep browsing the loaded catalog.
To bookmark a result or save investigation evidence, open it in the inspector first.
Unrelated explorer metadata/save controls are hidden and disabled on the discovery tab.

Discovery is live and is not stored in the optional response cache. Each page carries
its own source/retrieval time; pages are not an atomic ledger snapshot. Failed page loads
retain previous rows/cursor for retry. Cancel retains loaded results, and late responses
cannot overwrite a new query or network. Identical overlaps are deduplicated without
changing original retrieval times; conflicting overlapping statistics require a restart.
Cursor cycles and malformed/mismatched rows are rejected before committing a page.

The limit is **50 pages / at most 1,000 returned records**, with no automatic crawl.
Only an empty page marks the current query end; a short page may still have more results.
Reaching the limit is labeled incomplete. Neither boundary proves a complete lifetime
catalog. Network/search/cache-context changes clear discovery results and exports.

**Export CSV / JSON** on the discovery tab saves loaded rows only, including exact values,
all available parsed statistics/flags, frozen filters, network, ascending query order,
per-page provenance and explicit coverage limits. Export makes no requests. Issuer
metadata/TOML crawling, market data and contract-token discovery remain planned.

### Path payments and account merges

In **Graph → Explore multiple hops**, switch to **Path payments / merges (individual
observations)**. Successful `path_payment_strict_send` and `path_payment_strict_receive`
records show each operation's actual **sent amount/source asset** and **received
amount/destination asset**. Asset identities retain the issuer. These sides are never
combined into a single transfer amount or added to direct-payment totals, even when
the endpoint asset is the same. Selecting either endpoint asset includes the observation;
intermediary assets alone do not match the asset filter.

Select a row to inspect the requested `destination_min` or `source_max` separately from
actual amounts, the ordered intermediary asset path, original time, operation ID and
transaction hash. Double-click evidence to inspect the transaction. Intermediary assets
are **not intermediary accounts**: the view does not infer offers, liquidity providers,
exchange rates, or custody from the asset path. Incomplete/invalid actual amounts,
identities, paths or limits remain excluded with a coverage reason.

Successful `account_merge` records show the removed account and the destination account,
with **unknown XLM balance amount**. Horizon's operation record supplies no merged amount;
it is never displayed as zero or guessed from an account balance. Graph/timeline records retain unknown merge amounts; the transaction inspector can recover
a checked result balance as described above.

Path/merge endpoint relationships use **dashed gold arrows** and may reveal accounts for
manual expansion within the existing limits. They are excluded from the direct totals tab
and same-asset routes. The one-hop counterparty view continues to show direct payment/
funding totals only; use expanded tracing for the broader observations.

CSV/JSON and saved investigations contain separate `record_kind` values:
`direct_transfer_total` rows carry totals and supporting evidence; `operation_link` rows
carry individual source/destination observations, requested limits and intermediary assets.
Merge amounts are JSON `null` (blank CSV cells), never zero. Metadata explains these
semantics alongside filters, per-account coverage and exclusions. Exports remain schema 1
with additive fields; consumers should use `record_kind` before reading an amount.

The normalization follows Stellar's [strict-send reference](https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/operations/object/path-payment-strict-send),
[strict-receive reference](https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/operations/object/path-payment-strict-receive)
and [account-merge reference](https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/operations/object/account-merge).

### Chronological evidence timeline

In **Graph → Explore multiple hops**, select **Timeline** to see individual loaded
payment, funding, path-payment and merge observations ordered by UTC time. Choose
**Oldest first** or **Newest first**, and use **Timeline focus** to show operations
involving a particular discovered account. Account focus matches either endpoint;
selecting it does not fetch that account. The existing applied time/type and asset
filters also apply. Graph route target and direction do not select timeline rows.

Original timestamps remain in supporting evidence; offsets normalize only for comparison.
Operations at the same instant have a **Shared timestamp** label. The count includes all
valid unique supported loaded observations before filters/focus, so hiding a peer does not
erase known timing ambiguity. Equal-time rows use deterministic operation-ID display
order, with the same tie order in both directions. IDs are not decoded into execution
order. Even distinct timestamps do not prove fund continuity, ownership or custody.

**Earlier selected gap (s)** is exact elapsed time from the earlier distinct selected
UTC timestamp. The earliest group has no earlier gap; every row in a shared group has
that group's gap. This meaning stays the same in newest-first order. Gaps are between
selected observations, not proof of inactivity, missing records or complete interval
coverage. No running balance, conversion route or cross-hop monetary total is calculated.

Select a row for original/UTC times, exact amount evidence, timestamp ambiguity and the
source account/page, source endpoint, cache label and original retrieval time of every
loaded copy. Duplicate observations appear once but retain their source-page provenance.
Path sides/limits/intermediary assets remain separate; merge amounts remain unknown.
Double-click a timeline row or its evidence to open the supporting transaction inspector.
Failed, unsupported, self, conflicting, wrong-network and invalid-time observations retain
existing exclusions and never become ordered supported rows.

With **Timeline** visible, **Export CSV / JSON** and **Save timeline to selected
investigation** create a standalone `trace_timeline` snapshot. Each `timeline_operation`
record keeps exact amounts, original evidence, UTC time, timing/gap labels and `observed_in`
page provenance. Metadata records applied filters, focus/order, counts, selected span and
full unfiltered trace coverage/cursors/limits. Graph tabs still export/save `expanded_graph`.
Empty timelines retain metadata. Saved timelines reopen as frozen JSON in the offline
evidence viewer; selection does not refresh or rebuild them. Save a new timeline to
record subsequent loaded observations; older snapshots remain unchanged.

Ordering, focusing, exporting and saving make no additional requests and cannot relax
expansion limits. Newly accepted pages refresh the timeline using current controls;
cancelled/stale responses cannot add evidence. No new dependency or cache/storage schema
is required for this view.

### Advanced tracing filters

In **Graph → Explore multiple hops**, use **From** and **Until** with **Apply time / type**
to select an inclusive time interval over the loaded operations. Blank fields leave that
boundary unbounded. Enter full ISO date-times with seconds and an explicit timezone,
for example `2026-10-01T00:00:00Z` or `2026-10-01T07:00:00+07:00`. Optional fractions support
up to six decimal places. Date-only, naive local times, invalid ranges and excess precision
are refused rather than guessed or truncated. Comparisons and exported boundaries normalize
to UTC; each operation's original timestamp stays in its supporting evidence.

Choose **All supported operations** (the default), **Payments and funding**, **Direct
payments**, **Account funding**, either path-payment type or both, or **Account merges**.
The selected types apply to both direct totals and the separate operation observations.
Failed/self operations and other unsupported records remain excluded. **Clear time / type**
restores all supported types/all times without losing pages.

Edits remain unapplied until **Apply time / type**. Invalid edits retain the previously
applied graph, routes and export state. Filtering is local and makes no requests, including
while expansion is pending. Newly accepted pages are evaluated using the applied filters.
Asset and route-direction controls continue to work alongside time/type selection.

Totals, canvas/table edges, separate observations, routes and transaction evidence reflect only the
matching operations. Evidence now shows operation type as well as original time, exact
amount, operation ID and transaction hash. Double-click evidence to open its transaction.
Time windows constrain observations; routes still do **not** prove chronological movement,
fund continuity or common ownership, and amounts are never added across hops.

Expansion eligibility and discovered account/asset selectors use the **unfiltered valid
loaded graph**. Hiding a link cannot reset cursors, remove expansion choices or relax the
three-hop/ten-account/five-page caps. An account may remain expandable while its links are
hidden by filters. No hidden account is automatically fetched and no interval is guaranteed
complete; load more pages explicitly when older matching evidence may be missing.

Coverage remains for **all fetched records/pages**, independent of the display filters.
It separates unsupported/invalid/conflicting exclusions from time/type-hidden operations,
normalizes known loaded time spans to UTC, and counts unknown record times. Malformed or
naive transfer timestamps never contribute to expanded-trace totals. CSV/JSON exports and
saved investigation traces retain the applied normalized interval/types, matching evidence,
route query, unfiltered page provenance/cursors and unchanged limits. Older saved traces
remain readable offline. The response-cache format revision changed for typed transfer
and operation-link evidence: old snapshots miss the new keys and explicit lookups refetch; cache database
schema/TTL settings and saved investigations are unchanged.

### Optional local cache

Enable **Use local cache** to reuse recently fetched snapshots. Caching starts **off** each session.

| Snapshot | Reuse period |
| --- | --- |
| Account details | 60 seconds |
| Individual activity pages | 60 seconds |
| Complete transaction details | 24 hours |

Cached results retain their original source and retrieval time and display a **Local cache**
label. Expired snapshots are fetched again; incomplete transaction details are not cached.

- **Force live data:** uncheck caching and investigate again.
- **Delete saved snapshots:** select **Clear cache**.
- **Find the database:** hover the cache status to see its location.

Disabling caching does not delete existing snapshots. The cache is stored outside the
repository in the platform's cache directory, is unencrypted, and does not save graph
layouts, annotations, or complete investigations.

### Asset inspection

Open **Assets** to enter a case-sensitive asset code and issuer G-address. From
Overview, select a balance and choose **Inspect selected asset** (or double-click
it). From Payments, select a row and choose **Inspect selected payment asset**.
Path-payment rows open the destination asset. Pool shares are not supported here.

The view keeps **code, issuer, and network** together: matching codes from different
issuers are different assets. Statistics show balances and account counts by
trustline authorization state, plus amounts/counts for claimable balances,
liquidity pools, and contracts when Horizon supplies them. Missing fields are
**unknown**, not zero. These figures are not a circulating-supply estimate or valuation.

Issuer flags show required approval, revocation, immutability, and clawback settings
when available. They do not establish issuer trustworthiness. Choose **Inspect issuer
account and activity** to open the issuer account, then use Transactions, Operations,
or Payments for its account-wide activity; that activity is not filtered to one asset.

For native XLM, enter **XLM** with an empty issuer. Its view explains that it has no
issuer or issuer flags; native supply statistics are not included. XLM with an issuer
is treated as an issued asset, distinct from native XLM. Standalone contract tokens
remain outside this feature's scope.

Asset statistics load live even when local caching is enabled. Cancel, retry, and
network changes discard stale results. CSV and JSON exports retain the asset's exact
statistics, identity, issuer flags, source, retrieval time, and coverage notes. No issuer
website or metadata file is fetched. Field definitions follow the
[Horizon asset reference](https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/assets/object).

### Stellar Asset Contract identity linking

After inspecting an asset, open **Assets → Inspect asset → Stellar Asset Contract**. The app
derives its reserved SAC C-address locally from the exact asset code, issuer and network.
Native XLM and issued XLM remain distinct. Codes are case-sensitive; matching codes from
different issuers/networks do not share identity. The retained asset XDR, network hash and
contract-ID preimage make the calculation reviewable. **Derived only** does not prove deployment.

Choose **Check live SAC identity** to explicitly query the known instance through RPC. The check
verifies the endpoint network, derived contract/key, raw instance/executable, ledger bounds and
live TTL before reporting **Confirmed — live built-in SAC at derived identity**. Missing entries,
unknown/expired TTL and non-SAC executables remain unconfirmed. RPC evidence is provider-reported;
it is not an independent consensus proof, issuer-control claim or endorsement. No deployment,
simulation, contract method call or transaction submission occurs.

Horizon asset statistics/flags retain their own source and retrieval time, separate from RPC
instance evidence. Native XLM's metadata stays a local definition. The app does not query mutable
admin, name or symbol methods, fetch issuer websites, or infer metadata for standalone contract
tokens. Arbitrary C-address-to-asset reverse discovery is not implemented. The underlying
[Stellar Asset Contract documentation](https://developers.stellar.org/docs/tokens/stellar-asset-contract)
describes the reserved identity and built-in executable distinction.

**Inspect derived contract** explicitly opens the accepted C-address in Contracts on the same
network; it remains available for an unconfirmed derived ID. Unsubmitted form edits do not change
this shortcut or exported identity. Failures/cancellation preserve earlier accepted identity
evidence, while network/new-asset changes clear it and reject late responses.

The tab's **Export CSV / JSON** saves `asset_contract_identity`: the complete frozen asset
metadata, derivation and optional raw RPC instance. A derivation-only export has zero records
with explicit metadata. The main asset export carries compact link context. **Save to selected investigation**
stores both artifacts in the investigation; older saved JSON is unchanged. There is no new
cache/schema/dependency or background polling. Existing asset refreshes do not automatically
perform a SAC check; inspect and save a new observation when you need fresh linked evidence.

### Soroban contract inspection and events

Open **Contracts**, enter a checksum-valid **C-address**, and choose **Inspect / refresh**.
You can also paste a contract ID into the main search bar. The current Mainnet/Testnet
selection applies to the entire inspection, and the RPC endpoint's network passphrase
is verified before accepting each lookup or event page.

**Contract details** shows the known persistent contract instance: executable type,
WASM hash when present, modification ledger, live-until ledger when available, and
instance-storage key/value evidence. **Raw instance evidence** retains the original
XDR and provenance. A missing live entry may be absent, archived, or unavailable;
it does not prove the contract never existed. Events can still be queried.

Choose **Load events (oldest first)**, then **Load more events**. By default, the query
covers the most recent 1,000 ledgers within the provider's retained history. To start
elsewhere, enter a start ledger before inspecting; expired or future starts are rejected.
The end ledger is captured at inspection time. Each click loads up to 20 contract events,
with a maximum of 50 pages (1,000 events). The status and exports distinguish unqueried,
completed, and incomplete coverage. A retention window can expire during paging; start
a new inspection if that happens.

Select an event to see topics, values, original RPC fields and XDR. Common scalar values
are decoded; large integers stay exact strings, with **no inferred token decimals**.
Structured or unsupported values retain raw XDR. Events are not automatically interpreted
as transfers or added to graph totals. A valid event transaction hash can be opened in the
existing Horizon inspector, subject to Horizon's own history availability.

CSV/JSON exports include the instance, loaded events, fixed query range, and per-page
source/retrieval/retention metadata. **Save to selected investigation** keeps
that evidence offline. Saved contract snapshots are not refreshed by the library's
single-resource refresh button; inspect again in Contracts and save a new snapshot.

RPC requests use the public Gateway Mainnet endpoint and SDF Testnet endpoint listed in
[Stellar's provider directory](https://developers.stellar.org/docs/data/apis/rpc/providers).
Queries disclose the public contract ID, requested storage key/durability or ledger range to that provider. Contract data
loads live and is not stored in the optional response cache. There are no contract calls,
transaction simulations/submissions, source-code verification, WASM execution or arbitrary
storage enumeration. Declared interfaces load only through the explicit action below. See the official
[getLedgerEntries](https://developers.stellar.org/docs/data/apis/rpc/api-reference/methods/getLedgerEntries)
and [getEvents](https://developers.stellar.org/docs/data/apis/rpc/api-reference/methods/getEvents)
references for the underlying data coverage.

### Declared contract specifications and richer event fields

After inspecting a contract, open **Specification** and choose **Load specification
(read only)**. The initial inspection and event requests do not fetch code automatically.
The optional lookup verifies the RPC network and reads the instance/code together,
refusing an executable change, missing/archived entries, wrong ledger keys or a WASM
content hash that differs from the inspected hash. Refresh the inspection if code changed.
Native Stellar Asset Contracts and absent instances have an explicit unavailable status;
no built-in interface is fabricated for them.

The view shows **author-declared** function signatures, named inputs/outputs and docs,
struct/union/enum/error definitions, and event prefixes, layouts and field locations.
WASM bytes are read to extract `contractspecv0`; they are never compiled or executed.
Declared interfaces/docs are not proof of behavior, exported-function correctness, source
code or ownership. A missing/empty specification is distinct from an invalid or unsupported
one. Unknown future SDK/XDR formats remain unavailable while instance/events stay usable.

Parsing is limited to **2,000,000 WASM bytes**, **256 KiB of specification bytes** and
**256 entries**, with bounded sections and recursion. Event interpretation accepts up to
four topics and 64 KiB per ScVal, with shared work/depth limits. Oversized or malformed
optional metadata cannot replace accepted evidence; Cancel/network changes reject late
responses. No additional dependency, disk cache or automatic crawling is introduced.

When exactly one supported event shape matches, selecting/exporting an event adds
**Candidate match** fields with declared names and topic/data locations. Matching follows
prefix topics (symbols or compatible strings), exact counts and single-value/vector/map
data layouts. Common scalar and supported option/vector/map/tuple/fixed-byte/named-struct/
ordinary-U32-enum, named-union, Result, error and supported address shapes retain exact values. Large integers
remain strings and have **no inferred token decimals**. Generic values remain raw XDR;
unknown address variants/user types, mismatches, malformed data or ambiguous definitions remain
**Raw only**. Failed/unknown call status stays explicit and is not proof of applied changes.

**Muxed account addresses** retain the complete **M-address**, its underlying **G-account**
and exact unsigned **routing ID** in both decoded scalar evidence and matching typed fields.
Routing IDs are decimal strings, including `0` and the maximum uint64 value
`18446744073709551615`; they are never converted to floating point. Different M-addresses
remain distinct even when they contain the same G-account. These details describe encoded
routing information; they do not identify an owner, a real-world person, balances or fund flow.

A declared **MuxedAddress** can match G-, C- or M-address ScVals. Ordinary **Address** only
matches G/C: an M-address no longer gains an ordinary Address label merely because the SDK
recognizes its encoding. When G/C matches both declarations, ambiguity is preserved. Plain
G/C values have no invented routing ID. Strings/bytes containing an M-address are not coerced
into address values. Supported composites, union/Result fields and dynamic topics retain the
same identity. Separate `to` / `to_muxed_id` fields remain separate; the app does not synthesize
an M-address from them or infer a payment.

Select a loaded event in **Contracts** to view these details; matching typed fields require
the existing explicit specification load. CSV/JSON exports and **Save to selected investigation** include full
addresses, routing details, original RPC/XDR evidence and network/spec provenance. Earlier saved
JSON is unchanged. Pagination conflicts still compare complete evidence, including routing IDs.
No underlying account is fetched automatically, no graph relationship is added, and the main
account search/watchlists retain their existing supported identifier rules.

This slice supports muxed **accounts** with the locked SDK 16.1.0. Other/future address variants,
including muxed-contract formats outside that SDK, retain raw XDR rather than being coerced.
Address payloads with trailing/noncanonical encoding cannot gain decoded identity fields.
Dependencies and parse/work/depth bounds are unchanged; no additional RPC calls are made.

**Named unions** show the declared case and its positional tuple values. Their encoding is
a vector whose first element is a symbol identifying the case; empty cases have no remaining
values. Unknown tags, string tags, wrong payload types and missing/extra values remain raw.
Unions and Results can nest within supported fields and topic/data layouts, subject to limits.

**Result** fields show **Ok** for a matching non-error payload, or **Err** for a matching
ScError. There is no extra `Ok`/`Err` vector wrapper. The declared error arm must be a generic
Error or a uniquely resolved declared error enum. Named error enums require a **contract**
ScError with a known case code; ordinary enums require U32. Generic errors show their
contract/host category and exact code, with SDK-known host code names where available.
Unknown named error codes and host errors cannot be relabeled as a declared contract error.

**Payload branches are separate from call/transaction outcomes.** An event's `Err` payload
does not mean its call failed; `Ok` does not prove the call or transaction succeeded. The
original successful/failed/unknown call flag remains visible. Error names are author-declared,
and neither they nor variant names establish applied changes or financial meaning.

Duplicate named types, union cases, enum names/codes and overlapping event definitions remain
ambiguous. Unsupported potentially matching types cannot be discarded to pick another event.
Interpretation shares a 4096-step budget across candidates, fields and named-type/case scans,
with depth 16. Reaching either limit makes the whole event raw; a partial earlier match is
never accepted. XDR parsing, value/topic sizes and the other bounds above still apply.

Version 0.0.21 corrects earlier error-enum handling: U32 values no longer receive declared
error-enum labels. Existing saved investigation JSON is not rewritten; its software version
and stored annotations remain frozen. New live interpretations/exports use the corrected
mapping and include union/Result/error fields without extra network requests.

Interpretations are bound to this contract and the loaded WASM/specification digests.
They describe compatibility with the **inspected executable's declarations**, not proof
that the same version emitted an older event. Event history may span upgrades, and matching
shapes do not establish historical ABI compatibility or financial meaning. Original RPC
fields, topics/value XDR and pagination/conflict checks remain unchanged. No events enter
payment totals, routes or balances through this interpretation.

The specification tab has its own **Export CSV / JSON** artifact, `contract_specification`,
containing readable declarations and each entry's exact XDR. Contract-event exports carry
only a compact specification summary plus per-event interpretations, avoiding repetition
of every declaration in every CSV event row. **Save to selected investigation** keeps the contract/event
snapshot and one separate full specification document in the selected investigation.
They reopen offline as frozen JSON. WASM binaries are not saved in these artifacts;
previous saved snapshots remain unchanged. Cache/SQLite schemas, TTL and dependencies
are unchanged. Native build/upload status is maintained in [release documentation](docs/RELEASES.md).

The format follows Stellar's [contract interface specification (SEP-48)](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0048.md).

### Explicit contract storage-key inspection

After inspecting a contract, open **Contracts → Storage key**. Select **Symbol** for a
simple key such as `COUNTER`, or **ScVal XDR** for a base64-encoded ScVal containing the
exact key (including composite keys). This is a **ScVal**, not a full LedgerKey. Choose
**Persistent** or **Temporary**, then **Read key / refresh**. These durabilities form
separate key spaces; the app never tries the other one automatically. Each click reads
exactly one supplied key from the **inspected contract**, even if the address field has
since been edited. Inspect again to change the contract.

The RPC network passphrase is checked before reading. Outer LedgerKey and inner
contract/key/durability must all match the request. Results show the accepted key,
contract, network, endpoint, retrieval time, RPC latest ledger, last modification ledger,
and live-until ledger when provided. **Returned; live at reported ledger**, **TTL expired**,
**TTL unknown**, and **No entry returned** remain distinct. Missing data may be absent,
expired, archived or unavailable; it does not prove a key never existed. Returned values
and TTL are RPC-reported evidence, not an independent consensus proof.

This is a fresh **current-state** read, separate from the earlier instance and captured
event window. It is not a historical state query or proof of state when an event occurred.
Common scalar values retain exact strings for large integers, with no inferred units,
token decimals or application semantics. Complex values and original RPC entries retain
raw XDR. There is no automatic key discovery/enumeration, code-driven storage inference,
archive restoration, TTL extension, contract invocation or transaction submission.

Symbol entry accepts 1–32 ASCII letters, digits or underscores. XDR keys are limited to
**4096 decoded bytes**, depth 16 and 512 value nodes; reserved instance/nonce values and
duplicate map keys are refused. Entry payloads are limited to **256 KiB**, with bounded
XDR decoding and canonical/full-input checks. Muxed account addresses are rejected in storage
keys, including inside containers; their routing IDs are never removed to query a G-account
alias. Returned storage **values** may retain M-address details. This follows the key restriction
in [CAP-67](https://github.com/stellar/stellar-protocol/blob/master/core/cap-0067.md).
Malformed or mismatched reads fail without
replacing the last accepted lookup. Cancel and context changes reject stale responses.

The tab's **Export CSV / JSON** captures the **last accepted lookup**, including its
original key/entry XDR and provenance. Editing inputs does not relabel that evidence.
A missing entry exports zero records with explicit request/status metadata. Only one
accepted storage lookup is held at a time; save/export it before reading a different key
if you need both observations. **Save to selected investigation** stores one
separate `contract_storage` document alongside the contract/events and any loaded
specification. It reopens offline as frozen JSON, including missing-entry observations.
Main contract/event exports include storage request context; the separate storage export
contains the value. Previous saved snapshots are unchanged.

Storage reads bypass the optional cache and transmit the supplied key to the selected
public RPC provider. They are not automatically saved to disk: use export or save resource.
Dependencies, cache/SQLite schemas and retention settings are unchanged. Native bundles
and uploads run only through the manual native workflow. The underlying method is documented in Stellar's
[getLedgerEntries reference](https://developers.stellar.org/docs/data/apis/rpc/api-reference/methods/getLedgerEntries).

### Saved investigations, notes, and labels

Open **Investigations**, enter a name, and choose **Create new**. Select that
investigation, inspect an account, asset, or contract, and choose **Save to selected investigation**. Transaction inspectors have their own **Save to selected investigation**
button. An account save captures its balances and any already-loaded activity and graph
evidence; it does not fetch additional pages. Each resource retains its network.

Reopen an investigation from the local list and select an evidence entry to read its
saved JSON, including exact values, coverage, and original retrieval times, offline.
This snapshot viewer does not reconstruct the interactive graph layout. Multiple saves
retain separate evidence entries. Add notes and comma-separated labels, then choose
**Save name / notes / labels**; these are local interpretations, separate from network facts.

**Refresh selected resource from network** bypasses the response cache and appends
new evidence while keeping the original. An account refresh retrieves its current
account snapshot only; return to the explorer to fetch and save newer activity or graph
evidence. A failed refresh keeps saved evidence intact. Switching networks in the explorer
does not change the network stored with a saved resource.

CSV/JSON exports omit investigation names, notes, and labels by default. Select
**Include saved name, notes, and labels in export** to include committed annotations.
Unsaved edits are not exported. **Delete investigation** requires confirmation.

Investigations use a separate, unencrypted SQLite file in the operating system's
application-data folder; hover over the library notice to see its location. Clearing the
response cache does not delete investigations, and deleting an investigation does not
remove previously exported files. Schema version 1 refuses unknown future versions.
Each investigation is limited to 20 MB. Encrypted storage remains planned.

### Find saved investigations

In **Investigations**, enter part of a case name, label, or saved resource identifier and
choose **Apply filters** or press Enter in a text field. Resource search includes saved
addresses, transaction hashes, and asset codes and issuers. Use **Exact label** to match
one complete comma-separated label. Text matching ignores case and outer whitespace.

Choose **Mainnet** or **Testnet** to require saved evidence on that network. When a search
matches a resource identifier, that resource must also be saved on the chosen network.
Name and label matches can appear whenever the case has evidence on that network.
**All networks** includes cases that have yet to collect evidence.

The count shows how many cases match. **Clear filters** restores the full library.
Filters use committed case metadata and resource identities. Notes and evidence contents
stay outside search. The selected case, draft annotations, and open evidence stay in place
when the case still matches. When a filter would hide a case with unsaved edits, you can
keep editing by declining the change. A newly created or renamed case stays visible after
save, and the library clears filters if needed to show it.

Filtering runs offline and changes which cases appear in the list. Opening a match still
shows the full case and all its saved evidence, and exports follow the selected case's
usual annotation setting.

### Compare saved investigation snapshots

1. Save two observations into the same investigation. Choose the same resource, transaction,
   expanded graph or timeline type.
2. Open **Investigations**, select the entry to use as your baseline, then choose
   **Compare selected snapshot (offline)**.
3. Choose another numbered entry under **Compare with**. Only entries for the same
   resource and network appear. Asset identity includes the exact case-sensitive code
   and issuer. Your baseline choice sets the direction of the comparison.

**Field changes** shows before and after values for account details, balances and trustlines,
asset statistics and issuer flags, or known contract instance fields and exact storage XDR.
Amounts retain their saved decimal text, and equivalent decimal formatting does not create
a change. An unreported value, an explicit null, and a reported zero are distinct.

**Coverage and sources** shows each side's saved document time, original source and retrieval
time, and supplemental evidence counts. It also shows the saved event window for contracts.
Activity pages, graphs, contract events, explicit storage-key reads, specifications and
Stellar Asset Contract identity artifacts stay available in the original entries. Field comparison covers
only the supported resource fields, so matching values say nothing about unexamined
history or whether the two saves loaded the same evidence.

**Export CSV** and **Export JSON** save the displayed field changes and context. Comparison
exports always omit investigation names, notes, and labels. Both original entries remain
available for inspection and full investigation export. Comparison is local and read-only.
Unrecognized, ambiguous, or oversized evidence produces a **Not comparable** report.
The comparison limit is 2,000 fields across the two observations.

### Compare saved transaction evidence

Select a transaction entry in **Investigations**, then use **Compare selected snapshot
(offline)** to choose another save of that hash and network. Save transactions from the
transaction inspector. Its **Load effects** controls can add evidence before saving again.

**Field changes** compares the transaction summary, exact charged fee, available
envelope/result/result-meta XDR, reported operation fields and explicitly loaded effects.
Operations are matched by their full ID, and effects by operation ID and canonical cursor.
Raw decimal strings retain their exact spelling. Navigation links, JSON object field order,
effect ID padding and readable decoder explanations do not create field changes.

**Coverage and sources** shows saved result interpretations and warnings, loaded versus
reported operation counts, each effect page's original source/time and cursors, and whether
the loaded selection reached the page limit or the end of available results. Older saves
without effects are supported. Results read **Evidence differs** or **No differences in
compared evidence**. A different loaded selection can introduce newly reported or unreported
fields. Compare both sides' coverage when interpreting the report.

The report describes saved observations. Differences for the same hash do not establish
a change to the finalized transaction or independently verify consensus. Missing effects
are unknown, and end-of-results does not prove complete history. Incompatible identities,
conflicting summaries, invalid pagination or oversized evidence produce **Not comparable**.
Limits are 2 MB per raw JSON object, 2,000 projected fields and 4 MB of projected values
per observation, with at most 2,000 fields across the pair.

Comparison CSV/JSON exports include the displayed changes and source/coverage context.
Investigation names, notes and labels are omitted from comparison exports. Both original
observations remain available in the library and whole-case export.

### Compare saved expanded graphs and timelines

Open **Graph**, choose **Explore multiple hops**, and save the active expanded graph or timeline
to a selected investigation. Save another observation after changing filters or loading
more evidence. In **Investigations**, select one and choose **Compare selected snapshot
(offline)**. Candidates share its saved type, root account and network.

The report compares directional relationship totals and their supporting operation IDs,
plus individual observations with full asset/issuer identities and exact amounts. Path
payments retain separate sent/received amounts, and merge amounts remain unknown. Equivalent
decimal spellings, evidence order and timeline display order do not create field differences.

**Coverage and sources** shows each side's filters, route/account-focus selection, limits,
exclusions, unfetched accounts and original page source/retrieval/cache/cursors. Timeline
source references, shared-timestamp counts and gaps stay with the saved observation.
Different selections or expansion can add or hide evidence. An unreported relationship or
operation stays unknown. Matching compared records does not establish complete history.

Comparison CSV/JSON exports contain the displayed records, source context and coverage,
with investigation names, notes and labels excluded. Original saves remain available.
Unsupported, inconsistent or oversized evidence yields **Not comparable**. Bounds are
1,000 saved rows, 2,000 projected/union operation and relationship records, and 4 MB each
for projected values and scope per observation.

### Watchlists

Open **Watchlists** in the sidebar. Enter a name and choose **Create** to make a local
list. Add an **Account** G-address, **Asset** code and issuer, or **Contract** C-address
using **Add to list (offline)**. New entries use the network selected at the top of the
window. Identifiers are checksum-validated locally; asset codes remain case-sensitive.
For native XLM, enter `XLM` and leave the issuer empty. An issued asset named XLM with
an issuer remains a separate resource.

From a loaded Overview/activity/Graph, Assets, or Contracts page, choose **Add to selected watchlist** to bookmark its identity without another request.
Select a list in Watchlists first. This saves a bookmark, not the currently displayed
snapshot. Adding the same kind/identity/network twice returns to the existing entry
without replacing its label, notes, or saved snapshot. Different networks and different
asset issuers always remain distinct. Entries may belong to more than one named list.

| Action | Result |
| --- | --- |
| Select a list or entry | Read annotations and the retained snapshot pair offline |
| Save label / notes | Commit your local interpretation separately from network facts |
| Rename / Delete list | Organize lists; deleting a list requires confirmation |
| Remove entry | Delete that bookmark, notes, and snapshot pair after confirmation |
| Open in explorer / double-click entry | Switch to the entry's saved network and perform an explicit explorer lookup |
| Refresh saved snapshot | Fetch a fresh resource on its saved network, bypassing the optional response cache |
| Refresh visible entries | Sequentially refresh the frozen visible scope, up to 50 entries |
| Cancel refresh | Keep the previous saved snapshot and reject late results |

Explorer opening follows normal cache settings and does not change the watchlist's saved
snapshot. Successful refresh retains **current and previous successful snapshots**, keeping
labels and notes. This is a two-observation convenience pair; save/export separate observations
or use **Investigations** for longer history. Failed
refreshes retain old data, including its original source and retrieval time. Unsaved
annotation edits are protected when changing selections or closing the window, and a
refresh does not erase notes being typed. Saved snapshots are explicitly labeled as
past data; there is no automatic monitoring, polling or change alert.

Account refresh retrieves account details/balances only. Issued-asset refresh retrieves
Horizon asset statistics. Native XLM uses a local definition without an API request.
Contract refresh retrieves the available RPC instance only; contract events are not
loaded or saved by watchlist refresh. Reopen Contracts to explore events explicitly.
Existing provider availability, retention, and accuracy limits still apply.

Watchlists use separate unencrypted `watchlists.sqlite3` storage in the operating
system's application-data folder; hover over the library notice for its location.
Limits are **100 lists**, **500 entries per list**, and **10 MB per list**; list names
allow 100 characters, labels 200, and notes 10,000. Unknown future database schemas are
refused. Clear cache and investigation deletion do not remove watchlists. Labels and
notes stay local; explicit lookups send only public identifiers to Horizon/Stellar RPC.
Automatic alerts and encrypted storage remain planned.

### Watchlist batch refresh and change comparison

Choose **Refresh visible entries (live; maximum 50)** after setting the list's offline filters.
The queue captures exactly those visible saved identities; hidden/new entries are not added.
More than 50 visible entries is refused without making requests or silently truncating the
scope. Each row uses its own saved network/issuer and refreshes sequentially, bypassing the
optional cache. Account reads load details/balances; asset reads load Horizon statistics (or
native XLM's local definition); contracts load only the known instance. No activities, events,
effects, storage-key discovery, specification or SAC-identity checks are triggered.

The progress report shows each entry as pending, refreshing, refreshed or failed, with an
isolated error and comparison status where available. Completed observations save independently;
one failure cannot erase another entry's success. **Cancel refresh**, list/network/filter
changes, or resource removal cancel unfinished work and reject late results. Completed entries
remain saved; unfinished/failed entries keep their prior pair. Selecting another entry offline
does not change the frozen batch. Unsaved annotation protection still applies. The last batch
report stays in memory for that list/session; persisted snapshot pairs remain after restart.

Open **Current snapshot**, **Previous snapshot**, or **Change comparison** for a selected entry.
First success is **Baseline only**; subsequent compatible observations show **Changed** or
**No observed changes** in compared fields. Unsupported/ambiguous/oversized evidence shows
**Not comparable**, with no partial no-change claim. The 2000-field comparison bound does not
discard the full stored snapshots. Pair storage still shares the existing 10 MB list limit;
a failed write rolls back both snapshots. A concurrent refresh in another window is refused
rather than overwriting a changed baseline; intervening notes are preserved.

Compared fields are account sequence/home domain and balances keyed by full asset/issuer or
pool identity (amount, trust limit, authorization); asset type/statistics/issuer flags; and
contract availability, executable/WASM hash, modification/TTL and known instance-storage values
keyed by exact XDR. Storage decoding descriptions, retrieval/export times and moving RPC
retention/latest-ledger counters are ignored as state changes. Original source, retrieval,
cache labels and available ledger context remain alongside both observations. Amounts are
compared as exact finite decimals without arithmetic; formatting-only trailing zeros do not
create a change. Missing/null fields stay unknown, never zero. Differences do not establish
transfers, fund continuity, ownership, supply, cause, or atomic simultaneous network state.

The comparison tab's **Export CSV / JSON** freezes displayed changes/provenance without
repeating full snapshots in every CSV row. **Export full snapshot pair JSON** separately retains
both original documents; annotations are excluded. Existing **Export list JSON** remains
bookmark-only, excluding snapshots, pair metadata and reports. No new dependency, cache change
or SQLite migration is introduced: schema-1 JSON gains optional pair metadata on success.
If an older app replaces a current snapshot without updating its pair, comparison reports
an unverified pair. Refresh again to establish a new pair; old values are never fabricated.

### Watchlist filters and portable JSON

In **Watchlists**, combine the **text search**, **network**, and **type** filters to
narrow the selected list. Text search is a case-insensitive substring match against
committed identifiers, asset codes/issuers, labels, and notes. It does not alter the
case-sensitive stored asset identity. The network filter is independent of the explorer's
network selector. The visible count shows how many entries match; hidden entries stay
saved. Filters never contact Horizon/RPC. If a filter would hide unsaved notes, you can
keep those edits and restore the previous filters. New lists, imports and new bookmark
additions clear filters so their entries are visible.

Choose **Export list JSON** for a portable schema-1 bookmark file:

- By default, export the **whole selected list**, even if filters are active.
- Check **Export visible entries only** for a filtered subset. The file records that
  scope, but omits the search text itself.
- List names, labels, and notes are **omitted by default**. Check **Include saved list
  name, labels and notes** to include committed annotations; unsaved edits stay local.
- Snapshots, network evidence, database IDs, creation history and private file paths
  are **never included**. This is bookmark portability, not an investigation backup.
- Sharing preferences reset when changing lists. Files retain every resource's exact
  network, kind, identifier, and asset code/issuer, including native versus issued XLM.

Choose **Import list JSON** to create a **separate new list**, with fresh local entry IDs
and no snapshots. Existing lists/notes/evidence are never merged or replaced, even if
names or resources overlap. Without exported annotations, the new list is named
**Imported watchlist**; rename it locally if desired. Imported annotations remain user
interpretations, not verified facts. Imports do not fetch or refresh network data.

Files must be UTF-8 JSON (an optional UTF-8 BOM is accepted), at most **10 MB** and
**500 entries**, with the supported portable format/schema. Invalid checksums, networks,
asset identities, duplicate identities/JSON fields, unknown fields/schemas, snapshots,
foreign database IDs, invalid annotation types/lengths and nonstandard JSON constants
are rejected before storage writes. A valid import commits as one transaction; quota
or write failures leave existing lists intact. Existing 100-list/10-MB storage limits
still apply. Exports validate their own format/byte size and replace the chosen file
atomically. File-dialog cancellation makes no library changes. JSON is the supported
portable format; CSV import, merging, encrypted files and snapshot import into watchlists remain planned.

### CSV and JSON export

Choose **Export CSV** or **Export JSON** in Overview, Transactions, Operations,
Payments, Graph, Assets, Contracts, or an open transaction inspector. Choose a destination in the save
dialog. Exports use the data already loaded and make no additional network requests.
Use **Load more** first when you need older records.

| View | Export contents |
| --- | --- |
| Assets | Inspector statistics/flags, or loaded discovery rows with frozen filters and page provenance |
| Overview | Balances, trust limits, authorization, and account metadata |
| Activity lists | All loaded rows, stable identifiers, and individual page provenance |
| Graph | All filtered table relationships, exact totals, and supporting transfers |
| Transaction inspector | Metadata, ordered available operations, explanations, raw Horizon evidence, and partial-data warnings |

Graph exports respect asset/direction filters and include the full table beyond the
canvas's 30-counterparty limit. Exclusion counts cover all loaded Payments records.
Files retain network, source, original retrieval times, cache labels, export time,
software version, and coverage limitations. Activity exports include the loaded time
range and pagination boundary; the end of available results is not proof of complete
lifetime history.

JSON uses schema version 1 and represents monetary values as strings. CSV repeats
metadata columns on every row, with nested page provenance and evidence encoded as
JSON cells. Empty results retain a metadata row. Import amounts and identifiers as
**text** in spreadsheets to avoid automatic rounding or conversion. CSV prefixes
formula-like cells with an apostrophe; JSON preserves original text. Both use UTF-8.

Exports are unencrypted local files and may contain addresses, memos, and investigation
evidence. Saving is explicit and independent of caching. Clearing the cache does not
delete exports. Files are replaced only after a complete write; errors are reported.

## Understanding the results

### History and coverage

Results reflect **loaded records within Horizon's available history**. Reaching the end
of available results does not guarantee that you have the account's complete ledger history.
Counterparty totals are not lifetime totals or current balances.

### What contributes to counterparty totals

Only **successful direct payments and account-creation funding** contribute to totals.
Path payments, account merges, failed transactions, self-transfers, unsupported identifiers,
and unrelated records are excluded and accounted for in the coverage information.

Path payments can appear in the Payments list, where the displayed amount is the destination
amount. Their routing is not reconstructed into direct-flow totals.

### Interpretation and privacy

A relationship shows observed activity between addresses; it does not establish common
ownership or identify a real-world entity.

Live requests disclose the searched public identifier to the selected Horizon endpoint.
With caching enabled, fetched ledger snapshots are also retained on your computer.
System backups may retain prior copies independently of the application's clear-cache action.

## Architecture

PolarStellar separates acquisition, interpretation, analysis, persistence, and presentation
so the desktop interface does not call remote APIs directly.

| Component | Responsibility |
| --- | --- |
| Python | Application and analysis logic |
| PySide6 / Qt Widgets | Desktop interface, tables, and graph rendering |
| qasync | Asynchronous work integrated with the Qt event loop |
| httpx | HTTP access to Horizon |
| Stellar Python SDK | Stellar identifier validation |
| NetworkX | Directed counterparty relationship model |
| SQLite | Optional, expiring local snapshot cache |
| uv | Dependency management and reproducible environments |

**Horizon** provides accounts, activity, transactions, and issued-asset statistics.
**Stellar RPC** provides contract instances and retained contract events. Hubble for
deeper historical analysis remains optional future work.

### Repository layout

```text
src/polarstellar/
  app/        Application startup and main window
  stellar/    Provider interfaces, Horizon access, models, and decoding
  analysis/   Counterparty aggregation and relationship modeling
  storage/    SQLite snapshots, serialization, and caching provider
  ui/         Activity tables, transaction inspector, graph, and cache controls
  resources/  Package reserved for visual resources

tests/        Automated tests for data handling and desktop behavior
```

`__init__.py` files are intentional Python package source. Generated bytecode, environments,
SQLite files, credentials, and local working files are excluded by `.gitignore`.

## Roadmap

Portable native packaging is implemented. Further planned areas include:

- V0.1 interactive candidate acceptance on clean Linux, macOS and Windows desktops.
- Broader asset metadata and additional contract-token discovery.
- Additional result/effect payload interpretation.
- Further SDK/address compatibility as supported formats evolve.
- Optional historical analytics through Hubble.
- Signed/notarized distributions and system installers.

The project specification tracks planned capabilities, release boundaries, and acceptance criteria.

The original V0.1 roadmap's 16 functional workflow areas have implementations, with documented
data and decoding limits. Account authority details are implemented in 0.0.29, and 0.0.30
adds acceptance fixes for export preparation, incomplete payment rows and stale local
investigation saves. Version 0.0.31 adds completed automated native/fresh-runner checks and
bounded live provider observations on both networks. The polished cross-platform interface
requirement still needs interactive acceptance: OS approval prompts, native file dialogs,
graph gestures and accessibility must be reviewed on the remaining target desktops.
Version 0.0.33 records actual Mac keyboard, populated-graph, live specification/storage and
export-permission review. Fresh 0.0.33 native candidates are uploaded for all three targets;
the Mac Testnet Horizon timeout remains an incomplete live gate. Clean-machine launch,
OS approval, display scaling, assistive readers and Linux/Windows interactive gates remain
pending, along with any resulting fixes.
The wider vision includes later trades/offers, monitoring, historical indexing and Hubble.
See the V0.1 readiness review in the specification for the distinction between implemented
capabilities and release qualification.

## Documentation and checks

- [Full project specification](PolarStellar_Project_Spec.md) — vision, architecture, scope, and roadmap.
- [Changelog](CHANGELOG.md) — versioned features, fixes, limitations, and validation notes.
- [Acceptance and release gates](docs/ACCEPTANCE.md) — completed source checks and remaining V0.1 qualification.
- [Interactive acceptance template](docs/MANUAL_ACCEPTANCE.md) — record checks on clean target machines.
- [Interactive review results](docs/INTERACTIVE_ACCEPTANCE.md) — macOS observations, desktop access fixes and pending platform checks.
- [GitHub Actions](https://github.com/damianpitt/polarstellar/actions) — automated platform checks.

To explicitly check current public Mainnet/Testnet providers, run
`uv run polarstellar --live-check --live-report dist/qualification/live.json`.
This sends public sample identifiers to the fixed Horizon/RPC endpoints and writes a local
JSON report without opening personal libraries. It does not sign or submit transactions.
An empty history, unobserved WASM specification or unqueried storage key is recorded as
limited coverage. Live availability is checked separately from the offline test suite.

Run the offline local checks:

```sh
uv run ruff check .
uv run pytest
uv build
```

## License

[MIT License](LICENSE) © 2026 Damiano Pittau.
