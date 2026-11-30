# Changelog

User-visible features, fixes, and software versions are recorded here.
Versions remain pre-alpha until the V0.1 scope is complete. These entries describe
source updates; they do not imply a packaged installer release.

## [Unreleased]

Add upcoming changes here as they are implemented. For each version update, move the
completed entries into a dated section and keep `pyproject.toml`, the package version,
and the uv lockfile in sync. The application header and `--version` show the package version.

## [0.0.33] - 2026-11-29

### Fixed — keyboard traversal through native controls

- Native macOS review exposed a text/list-only Tab policy: Shift+Tab from a contract storage
  key skipped the format selector, and ordinary Tab could skip buttons and other selectors.
  Set Qt's all-controls traversal when PolarStellar starts, before creating windows/dialogs.
  Tab and Shift+Tab can reach enabled controls with normal Qt focus policies, including
  storage key format/durability, navigation and export actions. Disabled widgets remain
  skipped; text-editing behavior and existing application shortcuts are unchanged.
- The choice applies only to this running Qt application. It does not change macOS keyboard
  navigation preferences, OS accessibility settings or other applications. Native file
  panels and operating-system prompts retain their own platform behavior.
- Add two regression cases: start from a restricted text/list policy, traverse the real
  contract form and select ScVal XDR without network requests; then check button reachability,
  disabled-control skipping, forward traversal and reverse traversal. Preserve the original
  test process's policy after each scenario. Native startup validation also requires this
  policy at the real entry point. Prior 0.0.32 validation remains historical.

### Acceptance progress and scope

- On the existing macOS host, inspect the published Mainnet Soroswap router, load its
  hash-pinned WASM specification and export 27 declarations through the native save panel.
  Confirm replacement of a deliberately created local review file. The resulting JSON
  preserves contract/network/source, code hash, declaration hash and original retrieval time.
  Author documentation remains untrusted; no function is executed and no source-code identity
  is inferred from the protocol's published address.
- Read one explicitly chosen symbol key from the published factory through the desktop.
  A no-entry response retains exact key, durability, network, ledger and uncertainty rather
  than claiming nonexistence. In the corrected 0.0.33 native app, use keyboard traversal to
  select ScVal XDR, read one supplied persistent `PairWasmHash` key and export it. The returned
  matching entry retains exact bytes, RPC ledger 65,738,595, modification and live-until
  evidence. JSON and CSV parse with that same identity/ledger; no storage enumeration,
  restoration or contract execution is performed.
- Check a native CSV save to a deliberately read-only review directory. The application
  reports a useful error and retains accepted evidence; the original file stays unchanged
  and no destination/temporary file remains. Restore test permissions and retry to a writable
  folder: the save succeeds with original lookup evidence, without a refetch. This does not
  test disk-full, TCC/sandbox denial or every filesystem's behavior.
- Review a populated Mainnet direct graph through native pointer/keyboard input: move a node
  with its arrow, zoom with the wheel, pan scrollable canvas, fit using **0**, and select
  supporting transaction evidence. Native JSON export retains seven relationships and
  20 supporting records; the selected six-operation outgoing total remains 4,333.4595140 XLM.
  Coverage and cursor remain explicit. This is one bounded sample, not lifetime flow, physical
  touchpad/momentum certification or expanded-graph acceptance on all platforms.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/46298620753) passed all
  **672 tests on each platform**, Ruff, locked version/dependency checks and source archive/
  wheel builds. Local tests and lint/format pass. A local macOS arm64 archive from clean
  source `af4ca5c` passes checksum/signature/provenance review and eleven frozen-app checks,
  then the native keyboard, storage, export and graph checks above. Exact archive hash and
  observation limits are in the acceptance record. No new portable binaries were uploaded
  with the November 29 source update; the November 30 requalification is recorded below.
- Keep Linux/Windows interactive checks, clean-consumer-machine approval, OS display scaling
  and assistive-reader review open where those environments are unavailable. Automated tests
  and local Mac observations do not complete three-platform V0.1 acceptance.
- Align package metadata, lockfile, README and scope at 0.0.33. Runtime dependencies, network
  endpoints, database schemas and export formats are unchanged. Local captures/exports and
  native review archives remain excluded from Git. At the November 29 source update,
  uploaded native candidates remained 0.0.31; no stable release was published.

### Native uploads and requalification — 2026-11-30

- Build and upload portable **0.0.33** archives for Linux x86_64, macOS Apple Silicon and
  Windows x86_64 from clean source `d70b243c1595b1473ff5a980855eb303d2488b00`. These replace
  0.0.31 as the latest downloadable test candidates and include the Navigate/View menus,
  text sizing, graph keyboard/scroll improvements and corrected Tab/Shift+Tab traversal.
  Keep version 0.0.33 because application code, dependencies, schemas and formats are unchanged.
- Provide direct archive/checksum, build-report and qualification links in
  [release documentation](docs/RELEASES.md#0033-native-candidates), with exact SHA-256 values,
  source identity, native prerequisites and signing limits. Artifact sizes are 89.3 MB Linux,
  51.4 MB Mac and 64.6 MB Windows, including archive/checksum wrappers. GitHub retains them
  for 30 days; binaries remain outside source Git. Mac Intel stays excluded. macOS remains
  ad-hoc signed without notarization; Windows remains unsigned.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/46299784744) passes
  672 tests on each platform plus lint, locked dependency/version and package checks. Each
  native package job also passes 672 tests, then builds/extracts its deliverable and passes
  eleven offline checks. Review the three downloaded manifests, reports and startup images.
  All archives identify the expected version, native architecture and clean source commit.
- On separate fresh hosted runners, verify downloaded checksums, source manifests and absent
  project/Qt/SDK launcher packages. All three frozen apps pass eleven offline desktop checks
  with their native Qt plugins. Linux/Windows pass bounded Mainnet/Testnet Horizon/RPC checks
  on attempt 2. Mac passes Mainnet and both RPC checks but sampled Testnet payment requests
  time out in all three attempts. Keep its live qualification incomplete and the overall
  [native run](https://github.com/damianpitt/polarstellar/actions/runs/46326579187) failed;
  do not present provider timeouts as passed checks. Preserve earlier failure reports and
  reuse unchanged archives when retrying only failed jobs. Root cause remains unestablished.
- Record exact request counts, retrieval intervals, retained ledger ranges and coverage.
  Linux/Windows sample Mainnet failed transactions and available second activity pages;
  their short Testnet histories do not supply second pages or failed transactions. Two
  event pages per network stay within bounded 50-ledger discovery windows. All selected
  contracts are built-in SACs, so WASM specifications are not sampled and storage keys are
  not queried. No personal database is opened, contract executed or transaction submitted.
- Keep local `Software GUI` images/exports, private guidance and databases excluded from Git
  and distributed archives. Earlier native Mac UI observations identify a distinct local
  archive and do not transfer sign-off to the new hosted bundle. Remaining work includes
  the Mac Testnet timeout/live recheck, clean-machine OS approval, native dialogs, physical
  gestures, display scaling, assistive readers and Linux/Windows interactive acceptance.
  Uploaded pre-alpha candidates do not constitute a V0.1 tag or stable release.

## [0.0.32] - 2026-11-25

### Desktop access and acceptance findings

- Add a native **Navigate** menu for all nine explorer pages and **Focus investigation
  search**. Use Ctrl+1 through Ctrl+9 on Linux/Windows or Command+1 through Command+9 on
  macOS; the standard Find shortcut selects existing search text without issuing a request.
  Embedded pages without storage remain disabled in both the sidebar and menu.
- Add **View → Text size** with 100%, 125%, 150% and 200% options. Enlarge interface text,
  the title and sidebar for the current session, preserving search, network and evidence.
  Existing scrolling reaches controls in compact windows. This is separate from Qt's
  native display-density scaling; it does not change OS settings or persist preferences.
- Name the explorer sidebar, graph direction selector, relationship table and evidence
  list for accessibility clients. Add a visible focus border to major input, table, graph
  and button controls. These improvements do not constitute screen-reader certification.
- Direct and expanded graph canvases accept **+ / =**, **−** and **0** while focused for
  bounded zoom and fit. Arrow keys retain the graphics view's ordinary panning. Modified
  application shortcuts and Tab are passed through; these keys do not request network data.
- Fix a trackpad bug: horizontal-only gestures and zero-delta scroll boundaries previously
  zoomed out. They now retain normal scrolling without changing zoom. Vertical pixel-delta
  gestures zoom in the correct direction, with the same 0.1–5 scale limits as the keyboard.
  Node dragging continues to update arrows without changing the underlying evidence.

### Validation and release limits

- Inspect the downloaded 0.0.31 macOS arm64 archive's SHA-256, clean source manifest and
  ad-hoc signature before launching it on macOS 27.2.1. Perform a live public account lookup,
  open/cancel the native save panel, save JSON and CSV, and observe recoverable save-error
  feedback. Native overwrite confirmation can be declined without changing the existing
  review export. Parsed outputs retain network, provider, retrieval time and exact amounts.
- Add nine offline regression cases for menu/keyboard navigation, disabled destinations,
  accessibility naming, three larger text sizes/reset, horizontal/zero/pixel wheel events,
  keyboard zoom limits/fit and synthetic node dragging with retained arrow evidence.
  The local full suite passes **670 tests**, with Ruff lint/format.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/45714463842) passed all
  **670 tests per platform** on Linux, macOS and Windows, plus Ruff, locked dependency/version
  checks and source archive/wheel builds for source `4d1357d`. These are offline Qt/source
  checks, not native dialog or screen-reader acceptance on all three operating systems.
- Build a local macOS arm64 0.0.32 archive from clean source `4d1357d`, verify checksum and
  ad-hoc signature, and pass eleven frozen-app checks with Cocoa and temporary storage.
  Recheck native Graph/Overview menu navigation, 150%/200% text, scrolling and return to 100%
  with retained account/evidence. Native accessibility exposes the named sidebar. A new
  native JSON export saves and parses with version 0.0.32 and the exact expected amount.
  The sampled graph page had only excluded operation types; populated physical graph
  interactions remain pending. This local archive is not uploaded or a published release.
- Distinguish actual native dialog observations from synthetic Qt gesture/key tests.
  The available Mac is a development machine, not a clean consumer machine. Its connector
  download has no quarantine flag, so Gatekeeper approval is **not tested**. Linux/Windows
  interactive desktops, physical graph gestures, VoiceOver/Narrator/Orca, OS scaling and
  permission-denied destinations remain pending. V0.1 is not declared complete.
- Add a platform/check matrix and reproducible review steps in
  [interactive acceptance](docs/INTERACTIVE_ACCEPTANCE.md). Keep local exports, screenshots
  and build products outside Git; retain 0.0.31 as the latest uploaded native candidate.
  No new three-platform binary uploads are required for this source acceptance update.
- Package metadata, lockfile, README and specification advance to 0.0.32. Runtime dependencies,
  database schemas, provider endpoints, network separation and export formats are unchanged.

## [0.0.31] - 2026-11-24

### Added — opt-in live release qualification

- Run `polarstellar --live-check --live-report <path.json>` to check Mainnet and Testnet
  through the application's production Horizon/RPC parsers without opening the desktop.
  Normal startup performs no qualification requests. The report path is required, including
  for windowed native applications that have no console. Offline smoke checks remain separate.
- Verify Horizon's network passphrase before accepting recent public samples. Check account
  balances, transactions/operations/payments and available second pages, one successful
  transaction's ordered/result evidence and one operation's effects, and issued-asset discovery
  with an exact issuer-bound lookup. A failed transaction is sampled only when present in
  the single recent transaction page; its absence is recorded without inventing coverage.
- Verify RPC network identity and reported health/retention. Discover at most 20 events in
  the last 50 available ledgers, inspect one selected contract instance, exercise up to two
  contract-filtered event pages, and check the network's derived native-XLM SAC identity.
  Fetch a pinned specification only if the selected contract has a WASM executable. Mark
  unobserved WASM interfaces explicitly. Storage-key reads remain unqueried without an
  explicitly supplied key; this check does not enumerate contract storage.
- Reports include exact public sample identifiers, endpoints, UTC times, cursors, available
  ledger ranges, request outcomes and independent failed checks. A failed workflow gives a
  failed overall result and nonzero exit code. Empty/partial history stays labelled. Reports
  are provider observations, not proof of ownership or independently verified consensus.
- Enforce a 64-request limit and 150-second deadline per network, fixed HTTPS origins,
  GET-only Horizon access and the existing four read-only RPC methods. Refuse transaction
  submission and foreign/redirect origins before transport access. Bound discovery JSON
  replies to 5 MB. No cache, watchlist or investigation database is opened by the live check.

### Native runtime and desktop acceptance automation

- Extend offline native/source checks with actual Qt widget clicks through all nine pages
  at 800 × 520, readable account authority, saving/reopening notes and labels without lost
  evidence, and invalid-search recovery. Eleven named startup/desktop checks now run using
  temporary fixture data. This does not automate system file dialogs or OS download prompts.
- Add separate fresh-runner qualification jobs after native packaging. Download each exact
  Linux x86_64, macOS Apple Silicon or Windows x86_64 artifact, verify SHA-256, expected
  version/source commit/platform/architecture/clean manifest, and macOS bundle signatures.
  Extract and run from a disposable directory with host Python/Qt path overrides removed.
- The new jobs do not install PolarStellar, PySide6, HTTPX, NetworkX or stellar-sdk. An
  isolated standard-library Python launcher verifies the frozen program's native Qt plugin,
  required desktop workflows and independent live checks on both networks. Small
  `qualification-<target>` artifacts retain JSON results, logs and a fixture desktop image.
  Binary archives remain workflow artifacts outside Git; Mac Intel remains excluded.
- Bundles include the public scope and acceptance documents under their repository-relative
  paths, keeping the README's documentation links usable after extraction. Copies remain
  an explicit allowlist; local project guidance, captures and databases are excluded.
- Reviewing the first Windows native screenshot exposed pale tab text on light native tab
  faces. Give normal, selected, hover and disabled tabs explicit dark backgrounds and readable
  foregrounds, with a consistent pane border across platforms. This is a visual fix; the
  available tabs, loaded evidence and selection behavior are unchanged.
- Pin the artifact-download action to verified v8.0.2. Runtime application dependencies and
  local database schemas are unchanged. The packaged runtime includes Qt's widget-testing
  support for automated desktop clicks. Normal user navigation is unchanged.

### Documentation and validation

- Add a manual acceptance record template and explain the difference between automated
  fresh-runner qualification and interactive clean consumer-machine acceptance. V0.1 remains
  pending the latter; this version does not publish a stable release or claim OS signing,
  notarization or installers. Align package metadata, lockfile, README and scope at 0.0.31.
- Live samples selected built-in SACs, so WASM specifications were not sampled. Explicit
  storage-key reads were not queried. The acceptance record distinguishes offline fixture
  coverage from targeted live checks still needed during interactive review.
- Regression tests cover successful provider workflows, network mismatch, pagination errors,
  RPC rate limits, timeout reporting, prohibited writes/origins, request budgets, altered
  checksums, wrong native identity/plugin/coverage, incomplete live reports and CLI opt-in.
- Local validation passes all **661 tests**, Ruff lint/format, version/lockfile checks,
  source archive/wheel builds and all eleven offline checks with macOS Cocoa rendering.
  Final local live checks passed both networks with 29 public read requests each, including
  failed-transaction samples; WASM and explicitly supplied storage-key coverage remain limited
  as described above.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/45315580984) passed all
  **661 tests on each platform**, Ruff, locked dependency/version checks and source archive/
  wheel builds. [Native qualification](https://github.com/damianpitt/polarstellar/actions/runs/45315599985)
  built and uploaded Linux x86_64, macOS arm64 and Windows x86_64 archives from clean commit
  `6fd97686a644cc9eb252080e20462209d631e5ba`. Each package job also passed 661 tests and eleven
  native offline checks. Reviewed final manifests and screenshots identify `xcb`, `cocoa`
  and `windows` Qt plugins, with readable Windows tab labels.
- Separate fresh-runner checks verified SHA-256 and source/version/architecture, absent
  project/Qt/SDK launcher packages, macOS signatures, eleven frozen-app offline checks and
  live Mainnet/Testnet workflows. Windows passed on attempt 1, Linux on attempt 2 and macOS
  on attempt 3. Only failed qualification jobs were rerun, reusing unchanged archives.
  No provider checks were skipped or failures converted to passes.
- Preserve the initial Testnet payment-history timeouts: Linux/macOS attempt 1 failed on
  the same sampled account, and macOS attempt 2 failed on another account. Later sampled
  accounts passed without code changes. Reports do not establish the cause or reliable
  availability for every account. Manual timeout/retry review remains pending. Successful
  native runs used 25–29 read requests per network. Testnet failed transactions were sampled;
  Mainnet failed transactions were not sampled in those final native observations. Available
  second activity pages and two contract-event pages were checked; effects can be empty.
- Record direct downloads, artifact sizes, success and failure evidence, UTC times and RPC
  ledger ranges in release/acceptance documentation. Bundles total about 205 MB across three
  targets; small evidence reports download separately. All are 30-day workflow artifacts,
  stored outside source Git. Documentation-only result commits do not change bundle provenance.
- Interactive OS approval prompts, native file dialogs, graph gestures, scaling/accessibility,
  realistic interrupted workflows and targeted WASM/storage review remain the next planned
  acceptance slice. V0.1 is not declared complete and no stable release is published.
- The local `Software GUI` collection stays ignored and outside all source/native packages.

## [0.0.30] - 2026-11-23

### Fixed — acceptance and local evidence safeguards

- CSV/JSON export now contains failures that occur while preparing the selected snapshot,
  before opening the destination picker. An unavailable selection shows **Export unavailable**
  with instructions to select or reload evidence. Existing destination files are untouched;
  the existing atomic writer and destination-permission error handling remain in use.
- Saving investigation annotations now updates only the fields edited in that view. A view
  opened before another save no longer replaces newer evidence or unchanged annotations.
  Saving resource evidence and completing an explicit network refresh append to the latest
  committed investigation under a SQLite write lock, avoiding a read/write gap between views.
- A stale view cannot recreate an investigation deleted elsewhere. Saving reports that the
  case no longer exists and keeps the draft available to copy. Failed or oversized targeted
  updates roll back completely. The existing 20 MB per-investigation limit still applies.
  Concurrent edits to the same annotation field use the last successful save; this is local
  persistence protection, not a collaborative merge/history feature.
- Selecting a short, incomplete cached Payments row keeps asset navigation disabled instead
  of indexing a missing identity column. The available row data can still be read/exported.
  No asset code, issuer or network is guessed from incomplete evidence.
- Opening an existing investigation or watchlist database no longer writes its schema
  version again. Read-only library queries avoid an unnecessary disk transaction and can
  read committed state while another connection has an uncommitted edit. Initialize schema
  1 only for unversioned storage; unknown versions still fail without being overwritten.

### Documentation, compatibility and local review

- Add [V0.1 acceptance and release gates](docs/ACCEPTANCE.md): reproducible workflow coverage,
  the concrete issues fixed in this slice, and outstanding live and clean-machine checks.
  Update the README, specification, package metadata and lockfile to 0.0.30.
- Review populated macOS Qt views using synthetic account, activity, transaction/result,
  effects, graph/timeline, asset/SAC, contract/specification/storage, investigation and
  watchlist examples. These are local fixture checks, not live network or clean-machine
  acceptance. Layouts with long evidence remain scrollable; large tables retain tooltips
  and full exported identities. Interactive accessibility and platform review remain open.
- Explicitly exclude the local `Software GUI` screenshot folder from Git. The source archive
  allowlist and wheel package selection also exclude that folder and its local capture helper.
  No sample images, private application databases or screenshot tooling are shipped.
- Preserve the investigation database schema, existing saved evidence, network separation,
  source/retrieval metadata and default-off cache behavior. No dependency or endpoint change.
  This is a source update; latest validated native bundles remain 0.0.27.

### Validation

- Seven new regression cases cover export preparation errors, incomplete payment selection,
  stale annotation/evidence saves, deleted cases, concurrent appends and quota rollback.
  Focused investigation/watchlist/export checks pass (78 tests), and the full local suite passes
  **639 tests**. Ruff lint/format, aligned versions, offline lockfile check, all eight offline
  source startup checks and source archive/wheel builds pass. Archive inspection confirms
  local screenshots, capture helper and application databases are absent.
- [Source run 45098254242](https://github.com/damianpitt/polarstellar/actions/runs/45098254242)
  passed all **639 tests per platform**, Ruff, locked dependency setup, version checks and
  source archive/wheel builds on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows
  (`windows-latest`) for source commit `fb75b0c`. Fresh live endpoint and clean-machine
  checks remain release qualification work, not completed V0.1 acceptance.

## [0.0.29] - 2026-11-22

### Added — account authority and reserve sponsorship

- In **Overview**, open **Authority & sponsorship** for low/medium/high threshold weights,
  the reported master-key weight, issuer authorization/revocation/immutability/clawback
  flags, signer keys/types/weights, and available signer/account reserve sponsors.
  Account reserve counters, subentry count and last-modified ledger retain their exact
  integer values. The original network, source, retrieval time and cache label stay visible.
- **Balances** adds a **Reserve sponsor** column for reported trustline/pool sponsorship.
  The authority pane's **Raw reported fields** tab preserves the selected Horizon fields,
  including balance sponsor identity and row position. These details come from the
  existing account response, with no additional provider request.
- Recognize Ed25519 public keys, preauthorized transaction hashes, SHA-256 hash keys and
  Ed25519 signed-payload keys. Validate known encodings with the SDK and canonical payload
  round-trip checks. Keep complete keys without converting signer types into account
  ownership. Unknown future types retain bounded key text and an explicit unrecognized label.
- Preserve reported zero weights/thresholds and false flags. Missing or unavailable values
  read **Not reported**. Master weight is shown only when the matching account G-key occurs
  in the reported Ed25519 signer selection. Public configuration is an observation at retrieval
  time; effective transaction authorization is outside this inspection.

### Parsing, evidence and compatibility

- Validate uint8 weights/thresholds, uint32 counts/ledger values, boolean flags and sponsor
  G-address checksums. Contain invalid optional fields as unavailable with warnings while
  preserving valid balances and other fields. A malformed, duplicate or oversized signer
  selection becomes wholly unavailable, so a partial list cannot imply complete authority.
  Bound signer lists to 100 records and retained raw authority JSON to 2 MB.
- Account CSV/JSON exports, saved investigations and watchlist snapshots retain available
  authority, warnings, raw fields and balance sponsors alongside the original provenance.
  Offline comparisons match signers by exact type/key and compare reported weights, flags,
  thresholds, sponsors and counters. Signer order, raw formatting and warning text stay
  outside state differences. An old unreported field is unknown until a new observation.
- Extend the existing codec with validated authority/signer containers. Read old Account
  and Balance cache shapes by filling only the known new optional fields as unknown.
  Preserve original retrieval times, revision-4 cache keys and normal expiry. All other
  unexpected/missing cache fields remain errors and use the existing live fallback.
  Older readers use that fallback for newer cache payloads. SQLite schema and dependencies
  require no changes.
- The authority view clears with the account on new search, cancellation or network change.
  Existing generation checks prevent late responses from repainting another network's view.
- Size the explorer from its active page and allow vertical scrolling on compact displays.
  Hidden forms no longer reserve the account pane's height, and the authority reader keeps
  a usable minimum size. Navigation returns the explorer to the top of the selected page.
- Shorten the explorer's watchlist/investigation action labels and retain full descriptions
  in tooltips, keeping Windows button widths within the compact explorer pane.

### Documentation and validation

- Align package metadata, lockfile, README and project scope at 0.0.29. Record completion of
  the account-detail workstream from the V0.1 readiness review and move the next planned
  stage to acceptance/UI hardening, followed by live endpoint and clean-machine qualification.
- Source startup checks cover reported zero weights/thresholds, balance sponsorship and
  readable authority alongside saved account/watchlist persistence.
- This is a source update. Latest validated native bundles are 0.0.27.
- Local validation passes all 632 tests, including 22 new cases for signer encodings,
  malformed optional fields, unknown/duplicate types, exact zero/false values, sponsorship,
  legacy codec/cache expiry, snapshot comparisons, normal lookup/save flows, compact
  readability and late network responses. Ruff, version/lockfile, offline source startup
  and Python source archive/wheel checks pass. Reviewed the authority view at 1180 × 760
  and 800 × 520.
- [Source run 45047855750](https://github.com/damianpitt/polarstellar/actions/runs/45047855750)
  passed all 632 tests on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows
  (`windows-latest`), including the compact account view. Ruff, locked dependency/version
  checks and source archive/wheel builds passed on each platform.

## [0.0.28] - 2026-11-21

### Added — saved expanded graph and timeline comparison

- In **Investigations**, select a saved expanded graph or timeline and choose **Compare
  selected snapshot (offline)**. The picker offers the same saved type, root G-address
  and network. Save these observations from the expanded Graph/Timeline dialog.
- Compare directional relationships by sender, recipient and exact asset/issuer identity,
  including exact direct-transfer totals and supporting operation IDs. Match observations
  by operation ID while retaining their transaction, network, endpoints, asset, exact amounts,
  timestamp, instruction type and separate path-payment or merge details.
- Compare graph/timeline records independently of list order, evidence array order and
  equivalent decimal formatting. Timeline display order, shared-timestamp counts and gaps
  stay visible as context. Original amounts and timestamps remain available. Account merges
  retain unknown amounts and path payments retain separate sent/received amounts.

### Evidence scope, validation and exports

- **Coverage and sources** preserves each observation's applied asset/time/type filters,
  account focus, route query, paths/limits, exclusions, expansion status and unfetched peers.
  Keep the original per-account page source, retrieval/cache context and continuation,
  plus timeline rows' original source references and timing annotations.
- Results describe **Evidence differs** or **No differences in compared evidence**. Newly
  reported or unreported operations can reflect filters, pagination or further expansion.
  Missing evidence remains unknown. Per-asset loaded totals do not establish ownership,
  cross-hop amounts, running balances, fund continuity or complete history.
- Validate entry/document root and network, page identities, endpoint and asset identities,
  operation/transaction identifiers, exact direct totals and supporting observations.
  Reuse the path/merge model safeguards and check timeline displayed fields/source references
  against its saved evidence. Ambiguous, incompatible or oversized observations return
  **Not comparable** with no partial diff.
- Compare up to 1,000 saved rows and 2,000 operation/relationship records across the pair.
  Bound projected values and scope to 4 MB each per observation. The full 1,000-operation
  trace timeline limit is supported. Older graph rows without record-kind/type metadata
  retain their unknown type while remaining comparable when evidence is valid.
- CSV/JSON exports freeze the displayed comparison with original scope and source context.
  Investigation names, notes and labels are excluded. Original observations and draft notes
  stay available. Storage schema, dependencies and cache settings require no changes.
- Display nested comparison values on separate lines with wrapping so complete amounts,
  addresses and supporting operation lists remain readable in the comparison dialog.

### Documentation and validation

- Review progress against the original 17-area V0.1 roadmap and the broader specification.
  Record implemented functional areas and separate remaining account-detail, UI/acceptance
  and release-qualification work from later trades/offers, monitoring and historical analytics.
- Extend offline startup checks to save/reopen differently filtered graph and timeline
  observations and confirm that unreported evidence keeps its original coverage.
- This is a source update. Latest validated native bundles are 0.0.27.
- Local validation passes all 610 tests, including 23 new cases for expansion, legacy
  graph formats, exact totals, issuer/direction identity, selection/order differences,
  merge semantics, malformed evidence, limits, 1,000-operation graph/timeline observations,
  the normal library entry point and export privacy. Ruff, version/lockfile checks and
  source archive/wheel builds pass. Comparison and coverage screens were reviewed.
- [Source run 44924310241](https://github.com/damianpitt/polarstellar/actions/runs/44924310241)
  passed all 610 tests on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows
  (`windows-latest`), plus Ruff, locked dependency/version checks and Python source
  archive/wheel builds. The locally inspected source archive contains 94 public project
  files plus package metadata.

## [0.0.27] - 2026-11-21

### Added — saved transaction evidence comparison

- In **Investigations**, select a saved transaction and choose **Compare selected snapshot
  (offline)**. Choose another save of the same transaction hash on the same network.
  Compare transaction status, ledger, creation time, source and fee accounts, exact charged
  fee in stroops, memo, reported operation count, and available envelope/result/result-meta XDR.
- Compare reported operation fields by operation ID and explicitly loaded effect fields by
  operation ID and canonical effect cursor. Preserve raw decimal strings, full addresses
  and issuers, JSON value types and array order. Object field order, navigation links,
  padded effect IDs, source retrieval times and readable explanations stay outside field
  differences. Raw formatting differences in decimal text remain observable.
- Use **Evidence differs** or **No differences in compared evidence** to describe the selected
  observations. Newly reported or unreported fields can reflect loading a different selection.
  A difference does not establish a change to the finalized transaction or independently
  verify consensus. An unreported instruction/effect stays unknown.

### Coverage, provenance and compatibility

- **Coverage and sources** shows each side's source/retrieval/cache context, document time,
  reported/loaded operation counts, partial-selection status and saved result interpretations.
  Each operation retains its saved result evidence and original effect-page source, retrieval
  time, requested/next cursor and record count. End-of-available-results and the five-page
  bound remain explicit. End of results does not prove complete history.
- Reuse the existing transaction/effect parsers offline to check raw identities, summaries,
  ordering, page continuations and normalized effect fields. Refuse conflicting metadata,
  foreign networks or operations, duplicate JSON members, incompatible pages and applied
  effects attached to failed transactions. Existing saves without effect-page metadata stay
  comparable and show that their effects were not saved.
- Bound each raw JSON object to 2 MB, each projection to 2,000 fields and 4 MB of values,
  and the union to 2,000 fields. Unsupported/ambiguous/oversized evidence produces **Not
  comparable** with no partial diff. Original entries remain available for inspection.
- Comparison CSV/JSON exports freeze the displayed fields, scope and provenance and omit
  investigation names, notes and labels. Comparison preserves original saves and drafts.
  Reuse the bounded field-diff logic shared by watchlist comparisons. No storage schema,
  dependency or cache changes are required.

### Native packaging and validation

- Native builds and workflow uploads completed for Linux x86_64, Windows x86_64 and
  macOS Apple Silicon. Mac Intel remains excluded.
- Extend source/frozen startup validation to reopen saved transaction observations with
  local effect evidence, compare the exact amount through the dialog and export its report.
  Fixtures use disposable storage and no live provider requests.
- Local validation passes all 587 tests, including 25 new cases covering older saves,
  fee-bump and failed transactions, partial operations/effects, exact values, identity and
  pagination failures, comparison limits, the library dialog, and private exports.
  Ruff, locked dependencies/version, offline source startup and source archive/wheel builds
  pass. Reviewed the transaction comparison and coverage screens with local fixtures.
- [Source run 44838801828](https://github.com/damianpitt/polarstellar/actions/runs/44838801828)
  passed all 587 tests on Linux, macOS and Windows, plus Ruff, locked dependencies/version
  and Python source archive/wheel builds.
- [Native run 44838820941](https://github.com/damianpitt/polarstellar/actions/runs/44838820941)
  passed all 587 source tests per target, then built and launched each extracted native app
  from clean commit `f307a1ed67c42e2f763f1d50b8768f4dd3f8900d`. All eight offline checks
  passed on each target with the native Qt display plugin. Downloaded and reviewed each
  build manifest, validation report and rendered startup screenshot.
- Uploaded native artifacts are 88.9 MB for Linux, 51.0 MB for Apple Silicon and 64.3 MB
  for Windows, including archive/checksum packaging. Small reports are uploaded separately.
  Binaries remain outside Git. Downloads and exact sizes are in the release documentation,
  with 30-day retention and GitHub access required. Linux/Windows are unsigned and macOS
  is ad-hoc signed. Signing/notarization and interactive clean-machine qualification remain
  planned. The README links to the validated 0.0.27 bundles.

## [0.0.26] - 2026-11-06

### Added — offline investigation library search and filters

- In **Investigations**, search saved names, labels, or resource identifiers by substring.
  Account and contract addresses, trace roots, transaction hashes, and asset codes and full
  issuers are searchable. **Exact label** matches one whole comma-separated label. Text
  search ignores case and outer whitespace while stored identifiers retain their exact form.
- Combine the search and label with **All networks**, **Mainnet**, or **Testnet**. Resource
  matches under a network filter must come from evidence on that same network. Case name
  and label matches require any saved evidence on the selected network. Empty cases remain
  discoverable under **All networks**.
- Choose **Apply filters** or press Enter in either text field to apply the controls
  together. The library displays matching and total counts, with **Clear filters** to
  restore all cases. Search reads committed metadata and resource identities in memory.
  Notes, drafts and raw evidence contents are excluded from matching. The library
  scrolls in smaller windows so editors and evidence remain readable.

### Selection, annotations and compatibility

- Track the selected case by its saved ID as filters move visible rows. Keeping a case
  visible preserves its evidence selection, drafts, and export option. If a new filter
  would hide an edited case, declining the confirmation restores the active controls and
  leaves the editor intact. Approving the change closes that editor without selecting a
  different case automatically.
- Keep a created or explicitly saved case open if it stops matching. Clear incompatible
  filters and explain the change in the count line. Background refreshes retain applicable
  filters and preserve only edited annotation fields, while showing newer saved values
  elsewhere. If creating a case would discard draft notes or labels, ask first.
- Filter the library, with full evidence and the existing annotation opt-in available when
  exporting a selected case. Search settings stay in the session. No provider calls,
  storage migration, cache changes, or new dependencies are required for filtering.

### Packaging and validation

- Source-only update. The latest validated native bundles are 0.0.23.
- The offline startup check now finds a disposable saved investigation by exact resource
  and network and verifies that the case stays selected.
- Local validation passes all 562 tests, including 15 new cases for combined filters,
  mixed-network evidence, stable selection, draft retention, refresh and whole-case exports.
  Ruff, lockfile and version checks, offline startup, and Python source archive and wheel
  builds pass. The archive contains only public project files and package metadata.
  Reviewed the library at 1180 × 760 and 800 × 520.
- [Source CI run 42152240958](https://github.com/damianpitt/polarstellar/actions/runs/42152240958)
  passed all 562 tests on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows
  (`windows-latest`). Ruff, locked dependency and version checks, and Python source
  archive and wheel builds passed on each platform.

## [0.0.25] - 2026-11-06

### Added — offline comparison of saved investigation snapshots

- In **Investigations**, select a numbered account, asset, or contract entry and choose
  **Compare selected snapshot (offline)**. The picker lists other saves for the same resource
  in that investigation, with their saved document timestamps. The selected baseline sets
  the direction. Source retrieval times can differ from the order in which evidence was saved.
- Verify both entries and their core documents against the saved network and full resource
  identity. Keep case-sensitive asset codes, issuers, and native XLM separate. Support older
  native XLM row labels and the two existing asset statistics layouts used by explorer saves
  and explicit investigation refreshes.
- Show exact before and after values for account sequence, home domain, balances and trustline
  fields by issuer or pool, asset type/statistics/flags, and known contract instance availability,
  executable, WASM hash, modification ledger, TTL and storage key/value XDR. Equivalent decimal
  formatting does not create a difference. Unreported values and explicit nulls remain distinct
  from reported zero. Ambiguous, incompatible, or oversized core evidence returns **Not
  comparable** without partial results. Comparisons are bounded to 2,000 projected/union fields.

### Evidence, privacy and compatibility

- **Coverage and sources** shows original source/retrieval/cache or ledger context for each
  observation, plus document creation times, supplemental evidence counts and saved contract
  event windows. Activity, counterparties, events, specifications, SAC identity checks, and
  explicit storage-key evidence stay in the original entries. Transaction and trace entries
  remain readable offline. A comparison covers only supported resource fields and cannot
  establish intervening history, transfers, ownership, supply or causation.
- **Export CSV** and **Export JSON** save the displayed changes, chosen entry numbers,
  status, scope and provenance. Comparison exports omit investigation names, notes and labels,
  including unsaved drafts. Full investigation export still offers the original snapshots
  and its existing explicit opt-in for saved annotations.
- Opening, comparing and exporting the report require no provider requests. The dialog keeps
  its chosen evidence when the library reloads, and neither comparison nor its export edits
  the saved observations or annotations. Existing database schema, size limit, dependencies
  and cache settings stay in place. Update the README, project specification and release notes.

### Packaging and validation

- Source-only update. The latest validated native bundles remain 0.0.23.
- Limit the Python source archive to explicit public project paths. A build from the local
  checkout verified that it contains the 89 tracked project files and package metadata.
  Local working files and generated native outputs stay outside the source archive.
- Source startup validation uses disposable local storage to check an exact amount change
  across two reopened investigation observations.
- Local validation passes all 547 tests, including 13 new cases for identity, older saved
  formats, exact values, differing coverage, limits, selection, pinned evidence and export
  privacy. Ruff, locked dependency verification, version inspection and the offline source
  startup check pass. Reviewed the comparison dialog using local fixture evidence.
- [Source CI run 42150896260](https://github.com/damianpitt/polarstellar/actions/runs/42150896260)
  passed all 547 tests on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows
  (`windows-latest`). Each job passed Ruff, locked dependency and version checks,
  and built the Python source archive and wheel.

## [0.0.24] - 2026-10-28

### Added — manual visible-scope watchlist batch refresh

- In **Watchlists**, set offline filters then choose **Refresh visible entries (live; maximum
  50)**. Freeze exactly those visible stable IDs and saved networks/full issuer identities.
  Refuse larger scopes without requests or silent truncation. New/hidden entries do not enter
  a running queue. Reads run sequentially and bypass the optional response cache.
- Show per-resource pending/refreshing/refreshed/failed status, isolated errors and comparison
  results. Successes save independently; failed/unfinished entries retain their previous pair.
  Cancel, list/network/filter changes and removals invalidate unfinished requests, including
  cancellation-resistant late responses. Completed work remains committed.
- Selecting another row stays offline without changing the queue; existing unsaved-note
  safeguards remain. Progress reports stay in memory for the current list/session; snapshot
  pairs persist. Account reads load details/balances, assets load Horizon statistics or local
  native-XLM definitions, contracts load their known instance. No extra activity/events,
  specifications, effects, arbitrary storage or SAC checks are performed.

### Added — retained successful snapshot pairs and exact field comparison

- Both single and batch refresh retain current/previous successful observations atomically.
  Re-read committed baselines before I/O and check identity/current snapshot under the write
  lock before rotation. Concurrent refreshes are refused rather than overwritten; deletions
  are never resurrected, intervening stored notes and selected unsaved drafts are preserved.
- Open **Current snapshot**, **Previous snapshot**, or **Change comparison**. First success is
  Baseline only; compatible pairs show Changed or No observed changes in supported fields.
  Unsupported/ambiguous/oversized evidence is Not comparable, without partial changes/no-change
  claims. Comparisons are bounded to 2000 projected/union fields; full stored evidence remains.
- Compare account sequence/home domain and balances by full asset/issuer/pool identity, including
  exact amount, limit and authorization; asset type/statistics/issuer flags; contract availability,
  executable/WASM hash, modification/TTL and known instance storage keyed by exact XDR. Decoder
  presentation, moving retention/latest-ledger counters and export/retrieval times do not create
  state changes. Preserve each source/retrieval/cache/ledger context separately.
- Compare finite decimal values exactly, without arithmetic or ambient precision rounding;
  formatting-only trailing zeros are equivalent. Missing/null fields remain unknown, never zero.
  A before/after difference does not prove a transfer, fund continuity, ownership, supply, cause,
  intervening activity or simultaneous network state.

### Export, storage and compatibility safeguards

- Export displayed comparison CSV/JSON with changed fields and provenance; export full snapshot
  pair JSON separately to retain original documents without repeating them in every CSV row.
  Draft/local annotations are excluded. Portable list JSON remains bookmark-only and excludes
  snapshots, pair metadata and batch reports.
- Existing schema-1 JSON gains optional previous snapshot/current-digest metadata on successful
  writes, without SQLite migration or changing dependencies/cache revision/TTL. Pair binding
  detects older app versions replacing only the current snapshot and reports unverified pairing;
  a new explicit refresh establishes a pair. Old discarded history is not reconstructed.
- The existing 10 MB list cap now covers both retained snapshots; a quota failure rolls back
  the complete write. Labels, notes, investigations, caches and historical export files remain
  independent. Source startup smoke checks pair persistence and exact before/after values offline.
- Align package/header, pyproject, lockfile, README, project scope and release docs at 0.0.24.
  Add plain-English documentation for queue, comparison and concurrency safeguards.

### Packaging and validation

- No native builds or uploads are run for this slice. Latest validated native artifacts remain
  0.0.23; they do not contain these new features. Mac Intel remains excluded; packaging stays
  occasional and explicitly requested.
- Local validation passes all 534 tests, including 25 new cases for exact fields/identity,
  unknown/unsupported evidence, limits, pair rotation/rollback, older writers, exports/privacy,
  filtered mixed batches, errors, cancellation, selection, deletion and concurrent refresh.
  Ruff formatting/lint, locked dependency validation and source archive/wheel builds pass.
  Batch/comparison screens were reviewed at 1180 × 760, with changes before long provenance
  notes and live counts on the batch button. Source startup smoke checks persisted pairs offline.
- [Source CI run 40646716271](https://github.com/damianpitt/polarstellar/actions/runs/40646716271)
  passed on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`):
  all 534 tests on each platform, Ruff, locked dependency/version checks and source archive/wheel
  builds. These are source validation results only; no native builds or uploads were triggered.

## [0.0.23] - 2026-10-25

### Added — Stellar Asset Contract identity linking

- In **Assets → Inspect asset → Stellar Asset Contract**, derive the reserved SAC C-address
  locally from the displayed code, issuer and network. Keep native XLM separate from issued XLM,
  retain case-sensitive codes and distinguish issuers/networks. Preserve exact asset XDR,
  network hash and contract-ID preimage. **Derived only** explicitly leaves deployment unchecked.
- **Check live SAC identity** performs the existing read-only RPC instance inspection with
  network/passphrase, outer/inner instance identity, raw executable, ledger and live-TTL checks.
  Only a live built-in Stellar Asset executable at the derived ID is confirmed. Missing instances,
  unknown/expired TTL and non-SAC executables remain unconfirmed with available evidence retained.
- **Inspect derived contract** opens the accepted identity in Contracts on the same network,
  including a derivation-only ID. Form edits cannot redirect that shortcut or relabel exports.
  Optional check failures/cancellation retain accepted asset/link evidence; context generations
  reject late results from transports that ignore cancellation.
- Keep Horizon statistics/issuer flags and native local definitions separately sourced/timed
  from RPC instance retrieval and ledger/TTL. No mutable admin/name/symbol lookup, issuer website,
  arbitrary contract-token metadata, endorsement or current issuer-control claim is inferred.
  No deployment, simulation, contract invocation or transaction submission is added.

### Exports, offline evidence and compatibility

- The SAC tab exports CSV/JSON `asset_contract_identity` with the complete frozen asset metadata,
  derivation and optional raw RPC instance; derivation-only exports retain request/status metadata
  with zero records. Main asset exports include compact link context. **Save resource** stores
  the asset plus separate identity artifact; both reopen offline without rewriting old snapshots.
- Automatic account/asset refresh paths do not trigger SAC checks; perform an explicit check/save
  for a new linked observation. Dependencies, cache revision/TTL and SQLite/export schemas remain
  unchanged. Standalone contract tokens and arbitrary C-address reverse discovery stay outside scope.
- Align package/header, pyproject, lockfile, README, scope and release docs at 0.0.23, with
  plain-English code documentation. Extend source/frozen startup smoke to check network-separated
  native SAC derivation and built-in instance confirmation entirely from local fixtures.

### Native packaging and uploads

- Resume the explicitly requested native workflow for Linux x86_64, Windows x86_64 and macOS
  Apple Silicon arm64. Mac Intel remains excluded. Archives/checksums, build manifests, frozen
  validation reports and screenshots upload only through the manual native workflow; generated
  binaries remain outside Git. Public release publication is a separate manual action.
- [Native run 40120185412](https://github.com/damianpitt/polarstellar/actions/runs/40120185412)
  succeeded on all three targets from clean build commit `779357b343c2b4929ae14a3762ed054eb0e74d3e`.
  Each job passed 509 tests/lint, built and extracted the archive, then passed all eight frozen
  offline checks on xcb (Linux), Cocoa (macOS) or Windows Qt. Manifests/reports and startup
  screenshots were downloaded and reviewed; all versions/platforms/architectures match.
- Archive/checksum artifact uploads succeeded: Linux 88,864,570 bytes (88.9 MB), macOS arm64
  50,985,485 bytes (51.0 MB), Windows 64,248,521 bytes (64.2 MB). Matching small report artifacts
  are 79,880 / 70,191 / 33,592 bytes respectively. Retention is 30 days. No quota/upload failure
  occurred. Download links are in docs/RELEASES.md; binaries are not added to Git or published
  as a GitHub release. Unsigned/ad-hoc signing and clean-machine validation limits still apply.
- Separate small `native-validation-<target>` manifests/reports/screenshots from the larger
  `PolarStellar-<target>` archive/checksum artifacts so validation can be reviewed independently.

### Validation

- All 509 local tests pass, including 32 new cases covering exact derivation/provenance,
  native/issued/network/issuer distinctions, malformed and foreign raw evidence, executable/TTL
  checks, export/save/navigation, cancellation and stale-result protection. Ruff checks and
  offline startup validation pass. The SAC tab was reviewed at 1180 × 760 with local fixtures;
  locked dependency validation and local source archive/wheel builds pass.
- [Source CI run 40120172443](https://github.com/damianpitt/polarstellar/actions/runs/40120172443)
  passed all 509 tests, Ruff, locked dependency/version checks and source archive/wheel builds
  on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`).

## [0.0.22] - 2026-10-22

### Added — full muxed account identity in contract events

- Selecting an event in **Contracts** now shows supported scalar address kind and full value.
  M-addresses retain their underlying G-account plus exact unsigned routing ID. This structural
  evidence does not require loading author metadata; typed event names/fields still require
  **Specification → Load specification (read only)** and a uniquely matching pinned definition.
- Add declared **MuxedAddress** support for G/C/M ScAddress values, including supported nested
  composites, named structs/unions, Result branches and topic/data layouts. Keep ordinary
  **Address** limited to G/C. Plain values have no invented routing ID, and G/C events matching
  both ordinary/muxed definitions remain ambiguous rather than preferring one declaration.
- Preserve routing IDs as decimal strings, including `0`, values beyond JavaScript's exact
  number range and uint64 maximum `18446744073709551615`. Full M-addresses round-trip through
  SDK/XDR and remain distinct for different routing IDs, even with the same underlying account.
- Explain that addresses/routing IDs provide structural routing information only. They are not
  proof of ownership, person identity, balances, successful payments or fund continuity. Call
  status and historical executable uncertainty remain separate; events do not add graph edges.

### Fixed — address type validation and storage-key boundaries

- Correct the former generic SDK path that could label an M-address as an ordinary Address.
  M-addresses require a compatible declared MuxedAddress (or remain raw/generic evidence).
  Strings/bytes containing encoded addresses are never coerced into ScAddress values.
- Address payloads with trailing/noncanonical encoding cannot gain decoded identity fields.
  Unsupported address variants stay raw, including SDK-recognized claimable-balance/pool address
  kinds that do not satisfy the contract G/C/M rule. Newer muxed-contract formats are outside
  locked SDK 16.1.0 support and are not fabricated or silently converted.
- Refuse supplied muxed-account storage keys locally, including nested map keys/values and
  vector elements, in accordance with the host key restriction. Do not remove routing IDs or
  query an underlying-account alias. Returned storage **values** can retain M-address details.
  Existing storage byte/node/depth limits remain unchanged.

### Evidence, compatibility and documentation

- Existing CSV/JSON exports and saved investigation snapshots retain full M/G/routing details,
  original RPC/value/topic XDR and network/ledger/WASM/spec context. Existing saved JSON and its
  software version are unchanged. Pagination conflicts compare full evidence; changing only
  the routing ID for a repeated event ID cannot merge or replace accepted rows.
- Leave separate account/`to_muxed_id` fields separate rather than synthesizing an M-address or
  payment. Do not fetch underlying accounts automatically or change account-search/watchlist
  identifier rules. Mainnet and Testnet remain distinct throughout live reads, exports and saves.
- No new RPC methods/requests, dependencies, cache revision/TTL, export or SQLite schema changes.
  Align package/header, pyproject, lockfile, README, project scope and release docs at 0.0.22.
  Add plain-English helper documentation and comments explaining identity/precision safeguards.
- Extend offline startup smoke with zero/maximum routing IDs, complete address round trips and
  ordinary-vs-muxed type separation. Native builds/uploads remain paused; Mac Intel excluded.

### Validation

- All 477 local tests pass, including 46 new cases covering zero/large/maximum routing IDs,
  distinct full identities, allowed address kinds, ambiguity, malformed/unknown encodings,
  nesting/layouts, independent call status, prohibited storage keys, returned storage values,
  Mainnet/Testnet exports/saves and pagination conflicts.
- Ruff formatting/lint, locked dependency validation and source archive/wheel builds pass.
  The muxed-event display was reviewed at 1180 × 760 with local fixtures; source startup smoke
  passes without network access.
- [Source CI run 39754763649](https://github.com/damianpitt/polarstellar/actions/runs/39754763649)
  passed on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`):
  all 477 tests on each platform, Ruff, locked dependency/version checks and source archive/wheel
  builds. These are source validation results; no native 0.0.22 artifacts were built/uploaded.

## [0.0.21] - 2026-10-21

### Added — named union and Result event fields

- After **Contracts → Specification → Load specification (read only)**, selecting events can
  show supported named-union case names and ordered tuple values. Require a symbol-first
  vector, a known case, exact arity and matching payload types. Empty variants have no payload;
  string tags, missing/extra fields, unknown cases and mismatched types remain **Raw only**.
- Support Result fields with **Ok** for matching non-error values and **Err** for matching
  ScErrors. These values are unwrapped; an invented Ok/Err vector is not accepted. Error arms
  must be generic Error or a uniquely resolved declared error enum, including on Ok payloads.
- Nested unions/Results work through supported composites, named structs and topic/data layouts.
  Positional variant fields keep their order; large integers remain exact strings, without
  inferred token decimals, financial units, balances or application-specific meaning.
- Decode generic ScErrors with distinct contract/host categories, exact numeric codes and
  SDK-known host code names. Named contract errors show declared case names only for known
  contract codes. Unknown named codes and host errors cannot be assigned a contract error name.
- Call/transaction outcomes remain separate from Result payloads. An Err payload can accompany
  a successful call; Ok cannot prove success or applied changes. Event details and exported
  annotations explain this distinction and retain the original call status.

### Fixed — error enum identity and conservative ambiguity handling

- Correct prior declared error-enum decoding: error enums require a contract ScError rather
  than U32. Ordinary enums still require U32. New live readings that previously labeled U32 as
  a named error now stay raw; valid contract-error payloads can receive a declared case label.
  Older saved JSON and its software-version/annotation evidence are never rewritten.
- Reject ambiguous named types, duplicate union case names, and duplicate enum names/codes.
  Unsupported potentially matching definitions cannot be discarded to manufacture uniqueness;
  overlapping supported definitions remain ambiguous instead of preferring a richer type.
- Share a 4096-step budget across candidates, decoded fields and named-type/case scans. Depth
  stays limited to 16; reaching a work/depth limit now makes the entire event raw, even if a
  different candidate matched earlier. Existing bounded XDR/spec/value/topic limits remain.

### Evidence, compatibility and documentation

- Existing event detail, CSV/JSON export and saved investigation flows retain nested type/case/
  branch/error annotations alongside original RPC fields/XDR. Contract/WASM/specification
  identity, historical-executable uncertainty, raw fallback and retained event-window coverage
  remain unchanged. No independent verification, financial meaning or fund continuity is claimed.
- No added RPC methods, automatic lookups, dependencies, cache revision/TTL, SQLite or export
  schema changes. Interpretation runs locally after the existing explicit specification read.
  Startup smoke checks actual local union/Result specification XDR and exact success/error
  payloads without network requests or WASM execution. Native builds/uploads remain paused;
  Mac Intel remains excluded.
- Align package/header, pyproject, lockfile, README, scope and release documentation at 0.0.21.
  Document supported encodings, limitations and the error-enum correction in plain English.

### Validation

- All 431 local tests pass, including 51 new cases covering exact union/Result/error encodings,
  all SDK-known error categories, nesting/layouts, malformed payloads, ambiguous types/cases/
  codes, depth/shared work limits, independent call status, original RPC evidence, CSV/JSON
  exports and offline saves. The earlier error-enum fixture now uses real contract-error XDR.
- Ruff formatting/lint, locked dependency checks and source archive/wheel builds pass. The
  nested union/Result event display was reviewed at 1180 × 760; local startup smoke passes
  without network access.
- [Source CI run 39466077596](https://github.com/damianpitt/polarstellar/actions/runs/39466077596)
  passed on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`):
  all 431 tests on each platform, Ruff, locked dependency/version checks and source archive/wheel
  builds. These are source validation results; no native 0.0.21 artifacts were built/uploaded.

## [0.0.20] - 2026-10-20

### Added — explicitly supplied contract storage keys

- In **Contracts → Storage key**, inspect a contract, enter a **Symbol** or base64 **ScVal XDR**
  key, choose **Persistent** or **Temporary**, then **Read key / refresh**. Each action reads
  exactly one key for the inspected contract. Composite keys can be supplied as XDR; a full
  LedgerKey is not accepted in that field. Editing the address requires another inspection
  to change contract context. No storage enumeration or alternative-durability probing occurs.
- Verify the selected RPC network passphrase on every read. Match the returned outer LedgerKey
  and inner entry type, contract, exact ScVal and durability before accepting evidence. Reject
  duplicates, malformed payloads and inconsistent ledger metadata; errors leave accepted
  storage, instance, specification and event state intact.
- Show accepted key/contract/network/durability, fixed endpoint and retrieval time, RPC latest
  ledger, entry modification ledger and optional live-until ledger. Distinguish live at the
  reported ledger, expired TTL, unknown TTL and **No entry returned**. Missing data may be absent,
  expired, archived or unavailable; it is not proof of nonexistence. No consensus proof is claimed.
- Preserve exact common scalar values, large integer strings, original LedgerEntryData XDR
  and original RPC entry fields. No token units, decimals or application meaning are inferred.
  Reads describe current RPC state, independently of the previously captured event window and
  instance snapshot; they are not historical state or evidence of state at an event's ledger.
- Bound keys to 4096 decoded bytes / depth 16 / 512 nodes, entries to 256 KiB with bounded XDR
  parsing, and use canonical base64 plus full/canonical XDR round trips. Symbol input requires
  1–32 ASCII letters/digits/underscores. Reserved instance/nonce values, duplicate map keys,
  malformed/trailing/oversized input and non-uint32 ledger metadata are refused before acceptance.

### Export, offline investigations and UI behavior

- The storage tab's separate **Export CSV / JSON** freezes the last accepted lookup as
  `contract_storage`. Missing entries produce zero records with explicit request/status metadata.
  Editing key/durability inputs does not change export identities. A successful new lookup
  replaces the previous in-memory observation; save/export first when retaining several keys.
- **Save resource to selected investigation** includes storage as one separate full artifact,
  alongside contract/events and any loaded specification. Evidence reopens offline as frozen
  JSON; old saved artifacts remain unchanged. Main contract/event exports include compact
  storage request context, while storage value/raw evidence belongs to the separate artifact.
- The storage tab uses the available details pane without discarding event state. Reads share
  explicit Cancel behavior with other contract requests. Network/reset generations reject late
  cancellation-resistant responses; optional read failures retain previous exportable evidence.

### Privacy, compatibility and documentation

- Supplied keys are sent to the selected public RPC endpoint. Storage reads stay live outside
  the optional cache; they are not automatically persisted to disk. Export/save remain explicit.
  No restoration, TTL extension, contract calls, simulation or transaction submission is added.
- Package, lockfile, header, README, scope and release documentation align at **0.0.20**.
  Dependencies, SQLite schemas, cache revision/TTL and prior snapshots remain unchanged.
  Added plain-English function documentation and comments explaining request/evidence boundaries.
- Startup smoke validates a local key/entry identity and an exact large integer without RPC.
  Native builds/uploads remain paused, and Mac Intel stays excluded from development targets.

### Validation

- All 380 local tests pass, including 42 new storage cases covering symbols/composite XDR,
  malformed and reserved keys, key/entry bounds, network routing and passphrase verification,
  inner/outer identity mismatches, ledger/TTL limits, exact integers, missing-entry export,
  saved evidence, input edits, failed/foreign results, cancellation and network/context reset.
- Ruff formatting/lint, locked dependency validation and source archive/wheel builds pass.
  The storage screen was reviewed at 1180 × 760 with local fixtures; decoded value and ledger/TTL
  details precede long raw evidence. Source startup smoke passes without network access.
- [Source CI run 39455775365](https://github.com/damianpitt/polarstellar/actions/runs/39455775365)
  passed on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`):
  all 380 tests on each platform, Ruff, locked dependency/version checks and source archive/wheel
  builds. These are source validation results; no native 0.0.20 artifacts were built/uploaded.

## [0.0.19] - 2026-10-20

### Added — explicit declared contract interface inspection

- In **Contracts → Specification**, choose **Load specification (read only)** after inspecting
  an instance. Initial inspection/event reads remain unchanged; optional code loading is an
  explicit action. Verify network/passphrase, fresh instance/code keys and WASM content hash
  against the inspected executable. Changed, archived/missing or mismatched code is refused;
  refresh the inspection after an upgrade. Native/absent instances get an unavailable status,
  without fabricated built-in interfaces.
- Read one `contractspecv0` custom section without compiling/executing WASM. Show author-declared
  function signatures, named inputs/outputs and documentation, structs/unions/enums/error cases,
  plus event prefixes, data layout and topic/data field locations. Each declaration retains
  exact original XDR for export. Declarations/docs are untrusted descriptions, not proof of
  behavior, export correctness, source code or ownership.
- Distinguish absent/empty specs from malformed/unsupported ones. Bound WASM to 2,000,000 bytes,
  specification data to 256 KiB / 256 entries, sections to 4096 and parsing/type recursion.
  Future unsupported SDK/XDR metadata remains unavailable while base instance/events stay usable.

### Added — conservative candidate event fields

- Selecting/exporting events can show **Candidate match** names, declared field types and topic/
  data locations under the loaded executable's specification. Match contract identity, static
  symbol/compatible-string prefixes, exact counts and single-value/vector/map payload layouts.
- Put readable candidate fields before original event/interpretation JSON in the event details.
  Selecting **Specification** gives the interface the available pane; returning to the other
  tabs restores the event list and evidence without discarding their contents.
- Support common scalars and option/vector/map/tuple/fixed-byte/named-struct/U32-enum encodings
  without monetary inference. Exact integers remain strings; generic values remain raw XDR.
  Unsupported result/union/muxed-address shapes, missing/ambiguous user types, duplicate keys/
  fields, malformed data and multiple matching declarations remain **Raw only**. Unsupported
  potential matches cannot be dropped to manufacture a unique candidate.
- Bind annotations to contract/WASM/specification digests and preserve failed/unknown call status.
  A shape match does not prove which historical executable emitted an event, author claims,
  token decimals, ownership, applied financial changes or fund continuity. Original RPC event
  dictionaries, XDR, cursor/conflict checks and retained-window limits remain unchanged; no new
  totals, balances or routes are inferred.
- Limit event interpretation to four topics, 64 KiB per decoded ScVal, bounded recursion and a
  shared 4096-step budget across candidates/fields. Exceeding limits retains raw evidence rather
  than accepting a partially checked interpretation.

### Export, storage and compatibility

- Specification has separate CSV/JSON export as `contract_specification`, with full declarations,
  original entry XDR, source/retrieval/code-ledger metadata and digests. Main contract exports
  contain compact specification context and per-event annotations, rather than repeating every
  declaration in every CSV event row. WASM binaries are not stored in these artifacts.
- **Save resource** stores contract/events plus one separate full specification document in the
  selected investigation. They reopen offline as frozen JSON; historical snapshots are unchanged.
  Optional metadata failures retain earlier accepted spec/events/cursors; Cancel and context/reset
  generations reject late results. Rendering is validated before replacing accepted metadata.
- Updated package/header/lock versions, README, specification and release documentation to 0.0.19
  with plain-English code explanations. Dependencies, cache key revision, SQLite schemas and TTL
  remain unchanged. No contract execution, simulation, signing or submission methods were added.
  Native builds/uploads remain paused; Mac Intel stays excluded.

### Validation

- Local validation: all 338 tests pass, including 28 new cases covering interface extraction,
  exact event fields, ambiguity, malformed/bounded inputs, pinned RPC code identity, optional
  failures, stale results, exports and saved evidence. Ruff formatting/lint and locked dependency
  checks pass; source archive and wheel builds succeed. Contract/specification and event screens
  were reviewed at 1180 × 760 with local fixtures.
- Source startup smoke now extracts a local declared event interface and checks an exact
  candidate integer without network access or WASM execution.
- [Source CI run 39300757427](https://github.com/damianpitt/polarstellar/actions/runs/39300757427)
  passed on Linux (`ubuntu-24.04`), macOS (`macos-latest`) and Windows (`windows-latest`):
  all 338 tests on each platform, Ruff checks, locked dependency/version checks and source
  archive/wheel builds. These are source validation results; no native 0.0.19 artifacts
  are built/uploaded.

## [0.0.18] - 2026-10-14

### Added — checked transaction-result enrichment

- The transaction inspector decodes available `result_xdr` locally against `envelope_xdr`
  and a complete ordered Horizon operation list. It requires strict bounded base64 and
  exact XDR round trips, searched-network envelope hash, matching fee/status/source/fee payer,
  operation counts/types/sources and Horizon TOID ledger/transaction/index alignment before
  associating result codes. Fee-bump structures additionally check inner hash/status.
- Successful account merges can show exact transferred XLM and stroops from the result's
  `sourceAccountBalance`, with matching envelope endpoints. Integer-to-decimal conversion
  preserves seven-decimal ledger precision even under a reduced global Decimal context.
  Failed transactions never expose an applied balance, including earlier individually
  successful operations rolled back with the transaction.
- Missing optional XDR remains **Not provided**; malformed, incomplete, incompatible or
  mismatched evidence produces **RESULT LIMITATION** without hiding basic transaction/raw
  fields. Result statuses/amounts are Horizon-reported evidence checked for structure and
  identity, not independent consensus or signature verification. Broader result/meta payload
  interpretation is not claimed; result codes and successful merge balances are this slice.

### Added — explicitly paginated live operation effects

- In the inspector's **Operation effects** tab, select a loaded successful operation and
  choose **Load effects / next 20**. Each click requests one ascending page from the fixed
  network Horizon endpoint; each operation retains its own cursor and up to five pages /
  100 effects. Opening/changing selection makes no request. Effects stay live and separate
  from optional transaction caches; the chosen public operation ID is sent to that endpoint.
- Bind each effect's compound cursor, padded identity and operation link to the requested
  operation/source; reject nonadvancing, oversized and mismatched pages before accepting
  them. Returned URLs are compared but never followed. Credits/debits preserve exact ledger
  amounts and issuer identity; creation/removal have readable details. Unknown types retain
  raw evidence without inventing transfer amounts or unsupported semantics.
- Merge comparison requires an exhausted loaded selection with exactly one destination XLM
  credit and one source removal plus the checked result amount. Agreement, partial/ambiguous
  evidence and **CONTRADICTION** are labeled separately, retaining both sources. Credits
  are not summed or substituted for missing result balances. A full fifth page remains
  incomplete; end of available effects is not proof of complete historical coverage.
- Loading failures retain prior rows/cursor for retry. Selection during a pending request
  preserves its captured transaction/network/operation/cursor and stores accepted evidence
  under that original operation. Dedicated effects cancellation keeps the transaction and
  accepted pages; reload/close and effects generations reject cancellation-resistant late
  responses. Failed/unloaded transactions cannot load applied effects in this view.

### Export, storage and compatibility

- Inspector CSV/JSON and **Save transaction** now include checked result codes/merge balances,
  original raw evidence, all explicitly loaded effect pages with network/source/retrieval/
  cursor provenance, and comparison notices. The actual save action uses the inspector's
  enriched snapshot rather than dropping effects. Offline saved JSON remains readable;
  explicit transaction refresh keeps old snapshots and does not automatically fetch effects.
- Graph/timeline merge amounts remain unknown and their scopes/limits unchanged. Inspector
  enrichment does not rewrite old snapshots or enter direct totals, conversion routes,
  running balances or cross-hop sums.
- Added ResultEvidence containers and transaction/result fields with cache key revision 4.
  Older cached snapshots refetch on explicit lookup; account/activity keys also change with
  the shared revision. Refused optional results are not cached as complete one-day snapshots
  and can retry live. Basic transactions without optional XDR can still cache **Not provided**.
  Corrupt cached amount/stroop combinations fail closed. SQLite schemas/TTL, dependencies
  and previously saved JSON are unchanged.
- Updated package/header/lock metadata, README, specification and release documentation to
  0.0.18, with plain-English explanations in changed/new code. Native builds and release
  uploads remain paused; Mac Intel stays excluded.

### Validation

- Local validation: all 310 tests and Ruff passed, including 35 new cases for normal/fee-bump
  result binding, exact/rolled-back merge balances, XDR/fee/network/source/endpoint/count/
  status/position mismatches, bad inner hashes, negative/corrupt amounts, strict effect IDs/
  cursors/links/assets, raw unknown types, complete/partial/contradictory merge comparison,
  live routing, failed preflight, pagination caps, retry/cancellation, enriched offline saving
  and cache retry/serialization compatibility. Source startup smoke now decodes a local
  checked merge result without additional HTTP requests.
- Source/wheel builds and lock checks passed with unchanged dependencies. Reviewed result
  and effects inspector tabs at 900 × 700 with an exact merge balance, comparison and
  original raw evidence.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/38499862745)
  passed on Linux, macOS and Windows: all 310 tests, Ruff, locked dependency installation,
  version checks and source/wheel builds succeeded on each platform. No native 0.0.18
  artifacts have been built or uploaded; earlier packaging results remain separate.

## [0.0.17] - 2026-10-13

### Added — chronological evidence tools

- In **Graph → Explore multiple hops**, added **Timeline** alongside direct totals and
  path/merge observations. It displays individual supported successful loaded operations
  by UTC, with **Oldest first**/**Newest first** and local **Timeline focus** for either
  endpoint of a discovered account. Applied time/type and endpoint-asset filters carry
  over; graph route target/direction do not select timeline rows.
- Timeline uses the canvas space for rows and disables graph-only fit/route controls;
  graph tabs restore the loaded canvas. Timing/ambiguity columns appear before amounts
  so chronology limitations remain easy to find alongside the visible explanation.
- Preserved original timestamp strings and exact amounts. Equal instants across offsets
  show **Shared timestamp** counts against all valid unique supported loaded observations
  before filters/focus. Hidden peers cannot erase known ambiguity. Operation IDs provide
  stable display ties in both order directions, without decoding ledger/execution order.
- Added **Earlier selected gap (s)**: exact elapsed time from the earlier distinct selected
  UTC timestamp, using integer microseconds without float/decimal-context rounding.
  The earliest timestamp group has no earlier gap; tied rows share a gap. Newest-first
  keeps the same meaning. Observed gaps do not prove inactivity, missing records or
  continuous coverage; no running balances, fund continuity or cross-hop sums are inferred.
- Selecting a timeline row exposes original/UTC times, exact direct or separate path sides,
  requested path limits/intermediary assets, unknown merge balances and transaction hash.
  Every loaded copy retains its account/page/source/cache/retrieval/cursor provenance while
  the operation appears once. Double-click a row or its evidence to inspect its transaction.

### Export, saved evidence and safeguards

- Export/save follows the visible tab: **Timeline** creates standalone `trace_timeline`
  CSV/JSON or saved investigation evidence; graph tabs keep `expanded_graph`. New flat
  `timeline_operation` records include timing/gaps, original typed evidence, exact endpoint
  amounts and all `observed_in` page entries. Metadata records focus/order, counts/span,
  ambiguity/gap interpretation, applied filters and complete unfiltered trace coverage.
- Empty timelines retain an auditable metadata-only CSV row/JSON envelope. Saving a timeline
  stores a frozen snapshot in the existing offline investigation library; it is not
  automatically rebuilt or refreshable as an account resource. Older saved evidence remains
  unchanged. Separate timeline snapshots avoid embedding/repeating every timeline operation
  in each graph CSV row. Export schema remains 1 with a new kind and additive record fields.
- Reused deduplication/conflict/network/party/type/time validation before chronological
  selection. Failed, unsupported, self, conflicting and invalid-time observations remain
  excluded and counted. Account focus and type/time/asset filters cannot alter discovery,
  pagination or resource limits. Qt header sorting is disabled so display rows cannot detach
  from their transaction evidence; explicit order controls sort the frozen row data instead.
- Timeline control/tab changes are local; they make no requests and preserve pending account/
  network/cursor queries. Accepted pages use current selection/order, while existing cancellation/
  stale-context protections prevent late responses from adding evidence. Timestamp order and
  deterministic ties do not establish execution order, custody, ownership or financial continuity.
- Updated package/header/lock versions, README, specification and release documentation to
  0.0.17 with plain-English code explanations. Dependencies, cache key revision, SQLite schemas
  and TTL settings are unchanged. Native builds/uploads remain paused; Mac Intel stays excluded.

### Validation

- Local validation: all 275 tests and Ruff passed, including 14 new cases for UTC/offset
  ordering, deterministic ties in both directions, microsecond gaps under a reduced decimal
  context, hidden-peer ambiguity, exact direct/path amounts and unknown merges, issuer/
  account/type/time selection, duplicate page provenance, structural exclusions, empty and
  mixed exports, offline saving, visible-tab scope, pending queries and stale cancellation.
- Verified that the timeline retains all 1,000 operations permitted by the ten-account /
  five-page fetch limits. Reviewed Timeline at 1120 × 850 with timing columns, evidence
  and coverage. Locked dependency checks and source/wheel builds passed; dependencies
  remain unchanged. Source startup smoke also exercises local timeline selection/order and
  hidden-peer ambiguity with unknown merge amounts, without additional HTTP requests.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/38372519284)
  passed on Linux, macOS and Windows: all 275 tests, Ruff, locked dependency installation,
  version checks and source/wheel builds succeeded on each platform. No native 0.0.17
  artifacts are built/uploaded; earlier native packaging results remain separate.

## [0.0.16] - 2026-10-12

### Added — broader tracing operation coverage

- In **Graph → Explore multiple hops**, added a **Path payments / merges (individual
  observations)** tab beside **Direct payment / funding totals**. Successful strict-send
  and strict-receive path payments show actual sent/source and received/destination sides
  with exact decimals and full issuer identities. They remain per-operation observations,
  not aggregated direct transfers, even when both endpoint assets are identical.
- Selecting an observation reveals original time/type, operation ID, transaction hash,
  ordered intermediary assets and the requested `destination_min`/`source_max` separately
  from actual amounts. Double-click evidence opens the transaction inspector. Asset paths
  do not identify intermediary accounts, liquidity providers, ownership or exchange rates.
- Successful account merges show the removed `account` and receiving `into` account.
  Both XLM amount fields remain unknown (JSON null / blank CSV), never zero or a guessed
  balance. Unexpected provider amount fields cannot override this rule. Effects/result
  decoding for merge amounts is not implemented.
- Dashed gold arrows identify path/merge endpoint relationships. These endpoints can be
  selected for manual expansion within the existing depth/account/page bounds. The
  one-hop counterparty graph retains direct-payment/funding-only totals. Same-asset routes
  also remain direct-payment/funding-only: conversions and merges never enter route queries.

### Filters, coverage and accuracy

- Added **All supported operations** as the default type selection, plus payments/funding,
  individual payment/funding types, either path-payment type/both, and merges. Clear time/
  type restores all five supported types and all times without discarding pages/cursors.
  Existing inclusive timezone-aware intervals apply to the new observations; unsubmitted
  or invalid edits retain prior applied results and exports.
- Endpoint asset filtering matches either source or destination with exact issuer identity.
  Intermediary assets alone do not match. New pages honor the currently applied selection;
  local filtering/tab changes make no requests and do not cancel pending expansion.
- Unique operation IDs are deduplicated across accounts before selection. Conflicting
  representations, mismatched networks/parties/operation IDs, ambiguous transfer/link
  records, failed/self operations and invalid times remain excluded. Missing/invalid
  path actuals/assets/paths/limits do not become graph links; displayable rows and full
  loaded coverage remain available with explicit exclusion reasons.
- Strict path quantities retain at most seven decimal places and the signed 64-bit
  ledger amount bound. Negative, nonfinite, exponent-form, excess-precision amounts and
  contradictory requested limits are refused; a zero destination minimum is accepted.
  Corrupt typed cache links also fail semantic validation before reaching the UI.
- Discovery uses unfiltered valid endpoints, including the new observation kinds, with
  unchanged three-hop, ten-account, five-page, 100-route and 40-node canvas limits. Asset
  path entries cannot consume or bypass account hops. Filters do not relax caps, reset
  cursors, trigger crawling, or guarantee complete history or fund continuity.

### Export, storage and compatibility

- Expanded CSV/JSON and saved investigation snapshots distinguish `direct_transfer_total`
  records from `operation_link` records. Only direct-total rows have a total; observation
  rows carry actual endpoint amounts/assets, original operation evidence, path and limits.
  Additive schema-1 metadata explains observation/route scope and counts, alongside full
  page provenance, applied filters, coverage and exclusions. Consumers should inspect
  `record_kind` before interpreting amounts. Activity exports also retain normalized links.
- Added an immutable, validated OperationLink model and optional ActivityRecord link.
  Cache format keys move from revision 2 to 3 so old activity is refetched on explicit
  lookup instead of guessing new fields. SQLite schema/TTL and saved historical JSON
  remain unchanged; old investigations still reopen offline. Dependencies are unchanged.
- Updated package/header/lock metadata, README, specification and release documentation
  to 0.0.16 with human-readable code explanations. Native builds/uploads stay paused;
  Mac Intel remains excluded.

### Validation

- Local validation: all 261 tests and Ruff passed, including 28 new cases for both path
  types, actual-versus-requested quantities, ledger precision/range, issuer identity,
  invalid/incomplete details, unknown merge balances, same-asset path separation,
  deduplication/conflicts, discovery depth, time/type/asset filters, mixed CSV/JSON,
  offline investigation storage, incompatible/corrupt cache data and stale responses.
- Locked dependency checks and source/wheel builds passed with unchanged dependencies.
  Reviewed the expanded window at 1120 × 931 with both observation rows and transaction
  evidence. Source startup smoke now exercises local path/merge parsing, distinct amount
  semantics and type filters without additional HTTP requests.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/38196376473)
  passed on Linux, macOS and Windows: all 261 tests, Ruff, locked dependency installation,
  version checks and source/wheel builds succeeded on each platform. No native 0.0.16
  artifacts have been built or uploaded; earlier native validation remains historical.

## [0.0.15] - 2026-10-11

### Added — local time and operation-type tracing controls

- In **Graph → Explore multiple hops**, added **From**, **Until**, **Apply time / type**,
  **Clear time / type**, and supported-operation selection. Time intervals are inclusive;
  blank bounds are unbounded. Full ISO timestamps require seconds and an explicit zone,
  normalize to UTC, and support up to six fractional digits. Naive/date-only values,
  invalid ranges and excess precision are refused rather than guessed or truncated.
- Select **Payments and funding**, **Direct payments**, or **Account funding**. Choices
  filter successful `payment`/`create_account` evidence already supported by tracing;
  unsupported path payments, merges, failed/self transfers and other excluded operations
  remain outside totals. No additional transfer semantics were introduced.
- Applied filters consistently affect exact edge totals, graph/table rows, directed
  same-asset routes, CSV/JSON exports and saved investigation snapshots. Transfer evidence
  now shows original operation type/time, exact amount, operation ID and transaction hash;
  double-click continues to open the supporting transaction inspector.
- Unsubmitted edits do not change applied results. Invalid input retains prior filters,
  graph and export state. Clear restores all times/types without discarding loaded data.
  Changes during expansion use the new filters on accepted pages without changing or
  cancelling the pending account/network/cursor request. All filtering is local.

### Coverage, accuracy and compatibility

- Expansion choices/distances/eligibility continue to use the unfiltered valid loaded
  graph. Hidden links cannot relax three-hop, ten-account, five-page or route/canvas
  bounds, and cannot reset cursors or cause automatic fetching. Asset/direction filters
  continue alongside local time/type selection.
- Coverage stays attached to every fetched page/record, including filtered-out history.
  Exports separate time/type-hidden counts from unsupported/invalid/conflicting exclusions,
  record applied UTC bounds/types, and retain per-account source/cache/retrieval/cursor
  details. Known loaded spans compare normalized instants; unknown timestamps are counted.
  Invalid/naive transfer times do not contribute to expanded-trace totals.
- Conflicts are rejected before filtering and overlapping operation IDs are deduplicated.
  Monetary precision/issuer/network separation remain intact. Time windows select
  observations; they do not prove chronological movement, fund continuity, ownership
  or complete interval coverage. No cross-hop total is calculated.
- Added original operation_type to normalized Transfer evidence; Horizon explicitly sets
  funding/payment types. Cache format-key revision moves from 1 to 2 so old serialized
  activity misses/refetches rather than guessing a type. SQLite schema, cache TTL, saved
  historical JSON and dependencies are unchanged. Old saved traces remain readable offline.
- Updated version metadata/header/lockfile, README and specification to 0.0.15. Native
  builds remain manual, release uploads stay paused, and Mac Intel stays excluded.

### Validation

- Local validation: all 233 tests and Ruff passed, including 23 new filter cases for
  strict timestamps/precision, offsets/inclusive endpoints, exact sums, typed funding,
  unknown/malformed evidence, filtered routes, issuer identity, conflict deduplication,
  full coverage, unchanged expansion bounds, unapplied/invalid UI edits, pending fetches
  and cache serialization compatibility.
- Source/wheel builds and lock checks passed; dependencies are unchanged. Reviewed the
  expanded-trace UI at 1120 × 864 with active funding/time filters and transaction
  evidence. Startup smoke checks now also apply local trace filters without fetching.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/38126590524)
  passed on Linux, macOS and Windows: all 233 tests, Ruff, locked dependency installation,
  version checks and source/wheel builds succeeded on each platform. No native 0.0.15
  artifacts have been built or uploaded; historical packaging results remain separate.

## [0.0.14] - 2026-10-08

### Added — combined offline watchlist filters

- Added text, network and resource-type filters in **Watchlists**, with a visible/total
  entry count. Search is a case-insensitive substring match across committed identifiers,
  codes, issuers, labels and notes; saved identities remain case-sensitive and unchanged.
  Network/type filters combine with text and do not change the explorer network.
- Hidden entries stay saved. Visible positions map to stable entry IDs for edit, remove,
  refresh and opening actions. Filters that would hide unsaved notes require a choice;
  refusing restores the old filters/selection. Retained selections preserve typed drafts.
  The watchlist panel scrolls when needed so controls remain reachable on shorter windows.
  New lists/imports/bookmark additions clear filters so their entries are not hidden.
- Fixed a refresh/filter race: a concurrent saved annotation edit can stop matching the
  current search. Reload clears those filters while preserving the selected unsaved draft,
  instead of losing typed notes when the entry disappears from the filtered rows.

### Added — portable bookmark JSON with explicit sharing scope

- Added **Export list JSON** and **Import list JSON**. Portable schema 1 preserves every
  account/contract ID, saved network, and exact asset code/issuer identity. Native XLM
  remains distinct from issued assets named XLM; same-code issuers/networks stay separate.
- Export defaults to the whole selected list. **Export visible entries only** creates a
  filtered subset, recording that scope without storing the search text. The exporter
  re-reads committed state before the file dialog; unsaved edits are not exported.
- Local list names, labels and notes are omitted by default. **Include saved list name,
  labels and notes** opts into committed annotations. Sharing preferences reset on list
  changes. Snapshots/network evidence, database IDs, creation history and private paths
  are always excluded, even with annotation sharing enabled.
- Import creates a separate list with fresh IDs and no snapshots. It never merges or
  replaces existing lists, including lists with the same name or resources. Files without
  annotations receive the local name **Imported watchlist**. Imports/filtering/exporting
  make no network requests; imported annotations remain interpretations, not verified facts.

### Validation, storage and compatibility safeguards

- Bound UTF-8 JSON input reads to 10 MB; accept an optional UTF-8 BOM. Validate all entries
  before storage opens, requiring the supported format/schema, at most 500 entries, known
  resource kinds/networks, canonical checksum-valid IDs and consistent full asset identities.
- Reject duplicate JSON fields/identities, unknown fields/schema versions, foreign IDs,
  snapshots, invalid annotation types/lengths, malformed text/depth and NaN/Infinity.
  Portable schema 1 is independent of SQLite schema 1; no database migration is required.
- Commit valid imports as one transaction. Existing 100-list/10-MB-per-list limits apply;
  quota/write failures roll back the whole new list and preserve existing data. Export
  validates its own schema and formatted byte size, and atomically replaces the selected
  file. Cancellation leaves the library/destination untouched.
- Updated version metadata/header/lockfile, README and specification to 0.0.14. Dependencies
  are unchanged. CSV import, merging, snapshot transfer, encryption and batch refresh remain
  planned. Native builds/uploads stay paused; Mac Intel stays outside development targets.

### Validation results

- Local checks: all 210 tests and Ruff passed. Added 39 transfer/filter cases covering
  issuer/network/native-XLM round-trips, annotation privacy, saved-only export, filtered
  selection/removal, sharing resets, failed write rollback, quotas, duplicate fields/IDs,
  malformed UTF-8/depth/constants, future schemas, canonical identities and byte limits.
  The refresh/filter draft race and file-dialog cancellation paths are covered.
- Source/wheel builds and lock checks passed; startup validation now also performs a
  disposable bookmark JSON export/import. The UI was rendered at the normal 1180 × 760
  size; empty evidence panels are hidden to give bookmark rows room.
- Initial Linux/macOS CI passed. Windows exposed a pytest parameter-name issue: the
  10 MB boundary payload generated an environment variable above Windows' limit. Added
  short explicit test IDs while retaining the complete size/depth checks.
- The corrected [source CI](https://github.com/damianpitt/polarstellar/actions/runs/37726313197)
  passed on Linux, macOS and Windows: all 210 tests on each platform, Ruff, version checks
  and source/wheel builds. Reviewed the scrollable production layout with cache controls
  visible at 1180 × 760; bookmark rows and transfer controls remain reachable.
- No native 0.0.14 bundles have been built or uploaded; historical native results
  remain separate and release uploads stay paused.

## [0.0.13] - 2026-10-07

### Added — issued-asset discovery and exact filters

- Added **Assets → Discover assets**, alongside the existing **Inspect asset** tab.
  Browse Horizon issued-asset statistics with optional exact code, issuer, or combined
  filters; leave both blank to browse. Codes are case-sensitive whole-code matches,
  and issuer checksums are validated before network requests.
- **Search / restart** loads the first 20 rows; **Load more (20)** fetches one additional
  page with submitted filters/network frozen independently of later form edits. There
  is no automatic crawl. Queries use ascending order and stop at 50 pages / at most
  1,000 returned records, explicitly labeled incomplete when capped.
- Rows display full code-and-issuer identities, asset type, available authorized-account
  counts, exact authorized-account balances and approval flags. Missing values remain
  unknown. Same-code issuers stay distinct. Native XLM, pool shares and standalone
  contract tokens are excluded; an XLM filter finds issued assets named XLM.
- Select **Inspect selected asset** or double-click a row for a separate exact-pair lookup.
  Returning to discovery preserves its loaded results. Resource save/bookmark controls
  require the inspector tab, avoiding accidental use of an older inspector snapshot.
  Unrelated explorer metadata/actions are hidden on discovery to give results room.
- Added discovery CSV/JSON exports for loaded rows, all parsed statistics/flags, frozen
  filters, network, query order, page timestamps/source/cursors, and explicit limits.
  Export is local and makes no requests; exact amounts remain decimal strings.

### Pagination, accuracy and privacy safeguards

- Validated Horizon's nonnumeric code_issuer_type asset tokens and reconstructed requests
  only against fixed /assets endpoints. Provider next-page URLs are ignored. Invalid
  rows, asset identities, type/cursor mismatches and query/network mismatches are refused
  before committing a page. Cursor cycles cannot lead to endless paging.
- Failed pages retain existing rows/cursors for retry. Cancel retains evidence and
  generation checks reject late responses after restart/network changes, including
  clients that suppress cancellation. Identical overlapping observations are deduplicated
  with original timestamps retained; conflicting statistics require an explicit restart.
- Discovery bypasses the response cache. Each page is a live observation at its own time;
  the catalog is not an atomic ledger snapshot. Only an empty page confirms the current
  query end. Short pages can continue, and end/limit boundaries do not imply lifetime
  coverage. Statistics are not circulating supply, prices, market value or endorsements.
- Only explicit discovery/inspection actions contact Horizon. No issuer website/TOML
  requests, contract calls, polling or automatic monitoring were added. Existing local
  watchlists/investigations and dependency versions are unchanged. Native builds remain
  manual-only, Mac Intel remains excluded, and native/release uploads stay paused.
- Updated README/specification, version header/package metadata and uv lockfile to 0.0.13.

### Validation

- Local validation: all 171 tests and Ruff passed, including 31 new discovery cases
  covering optional filters, network routing, local validation before requests, malformed
  pages, exact issuer/amount handling, failed-page retry, frozen queries, CSV/JSON
  provenance, overlap/cursor conflicts, late cancellation, page caps, uncached lookup
  and inspector navigation. Startup checks also navigate the discovery tab without
  fetching. The new view was rendered at the normal 1180 × 760 window size.
- Source/wheel builds and dependency-lock checks passed; dependencies are unchanged.
  [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/37588570260) passed
  on Linux, macOS and Windows: all 171 tests on each platform, Ruff, version inspection
  and source/wheel builds.
- Live read-only Horizon checks validated 20 Mainnet catalog records, 20 Testnet records
  and a second 20-record Testnet page using its returned asset cursor. These small checks
  confirm current response/pagination compatibility, not exhaustive asset coverage.
- No native 0.0.13 bundles have been built or uploaded; historical native validation
  remains separate, and release uploads stay paused.

## [0.0.12] - 2026-10-03

### Added — local account, asset and contract watchlists

- Added **Watchlists** in the sidebar: create, rename and delete named lists; add
  checksum-valid account/contract IDs or exact, case-sensitive asset codes and issuers;
  select resources offline; and save local labels/notes. Native XLM has no issuer and
  remains distinct from issued assets named XLM. New entries use the selected network;
  each row retains and displays its own Mainnet/Testnet identity.
- Added **Add displayed resource to selected watchlist** on explorer pages. It bookmarks
  the loaded account, asset or contract without making another request or silently
  saving its current evidence. Repeated additions return to the existing bookmark
  without erasing annotations or a saved snapshot. Resources can appear in multiple lists.
- Added **Open in explorer (network lookup)** and entry double-click shortcuts. They
  switch to the entry's saved network before lookup, open the existing account/asset/
  contract inspector, and follow ordinary cache settings. Offline list selection and
  explorer opening do not modify a watchlist's saved snapshot.
- Added **Refresh saved snapshot (live)** and **Cancel refresh**. Manual refresh bypasses
  the optional cache, retrieves one resource, and replaces only the latest saved snapshot.
  Account refresh includes details/balances; issued assets include Horizon statistics;
  contracts include available Stellar RPC instance details without event requests.
  Native XLM is a local definition and needs no API access.

### Accuracy, privacy and failure safeguards

- Saved snapshots retain exact amounts, source, retrieval time and existing coverage
  limits. Past snapshots are clearly labeled; watchlists are convenience bookmarks,
  not historical evidence collections. Use Investigations to preserve snapshot history.
  No background polling, automatic monitoring, alerts or batch refresh is implemented.
- Failed or mismatched-provider refreshes keep old snapshots. Cancellation and generation
  checks reject late results after selection/network changes. Atomic re-reading preserves
  annotations saved during network I/O; refreshing never recreates a deleted bookmark.
  Draft notes survive a completed refresh. Selection changes and window closure protect
  unsaved edits; deletion of entries or whole lists requires confirmation.
- Added separate unencrypted schema-1 `watchlists.sqlite3` storage in application data.
  It is lazy-created, independent of response caches/investigations, and excluded from
  Git. Unsupported future schemas are refused. Limits: 100 lists, 500 entries and 10 MB
  per list, 100-character names, 200-character labels and 10,000-character notes.
- Labels and notes remain local interpretations and are not sent to providers. Only
  explicitly requested explorer/refresh actions send public identifiers to the entry's
  saved network. Watchlist export/import, filtering, encrypted storage and alerts remain
  planned. Runtime/build dependencies are unchanged.
- Local library pages hide unrelated explorer save/bookmark controls to give list,
  annotation and saved-evidence widgets room. Existing exploration and investigation
  features retain their behavior. Updated README/specification and aligned package/lock
  metadata; software version and startup header now show 0.0.12.

### Changed — development packaging scope

- Removed Mac Intel from future native builds and distributions. Current targets are
  Linux x86_64, Windows x86_64, and macOS Apple Silicon/arm64. Local macOS packaging
  also refuses Intel before producing an archive. Initial Intel validation remains
  recorded below as historical results.
- Made native packaging manual-only: routine development pushes and pull requests
  continue source CI without building/uploading large standalone app archives. Native
  builds can be requested explicitly from GitHub Actions when downloads are needed.
  Release uploads remain paused; no release-write staging workflow has been published.

### Validation

- Local validation: all 140 tests and Ruff passed; source distribution, wheel and
  locked dependency checks succeeded. The Watchlists layout was rendered and reviewed
  at the normal 1180 × 760 window size. Startup smoke validation now includes disposable
  watchlist persistence/reopening and the new sidebar page.
- Added 26 watchlist checks covering network/issuer isolation, invalid identifiers,
  offline restart, duplicate preservation, database/annotation bounds, unknown schema
  refusal, cache bypass, exact balances/statistics, native XLM without API access,
  contract refresh without events, provider mismatch, saved/unsaved note preservation,
  failed/cancelled refresh, deletion during I/O, explorer shortcuts and protected closure.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/37070491358) passed
  on Linux, macOS and Windows, including all 140 tests on each platform, Ruff, version
  inspection and source/wheel builds. No new native bundles have been built or uploaded
  for this slice; 0.0.11 packaging results remain historical and do not qualify a native
  0.0.12 release.

## [0.0.11] - 2026-10-02

### Added — portable native builds

- Added a build-only, locked PyInstaller 6.22.3 dependency group and a documented build
  script. Linux and Windows use complete portable onedir bundles; macOS uses `.app`
  bundles. Runtime users do not need to install Python or uv separately.
- Added a Native builds workflow for Ubuntu 22.04 x86_64, Windows Server 2022 x86_64,
  macOS 15 Apple Silicon, and macOS 15 Intel. Each target is built on its own operating
  system; architecture checks prevent accidentally labeling an incompatible runner.
- Added versioned archives, SHA-256 checksum files, source/version/platform build
  metadata, project licensing, and a third-party build-environment license inventory.
  Shared Qt libraries remain separate files. Build inputs copy only explicitly named
  public documents and analyzed source/dependencies, excluding private investigation data.
- Added Windows executable version resources and macOS bundle versions. macOS embedded
  binaries use PyInstaller's ad-hoc signing and extracted signatures are verified.
  Windows builds are unsigned; Apple notarization, publisher signing, system installers,
  DMG, AppImage, Flatpak and automatic updates remain future packaging work.

### Added — validation of the actual downloadable bundle

- The build unpacks its deliverable archive into a fresh directory and launches the
  frozen executable without development Python/Qt path overrides. JSON report/version/
  architecture checks and a rendered startup screenshot are required for success.
- Added offline smoke-test options that use disposable storage and fixture HTTP data.
  Checks cover Qt startup/navigation, async-loop responsiveness, exact account balances,
  SDK checksum/XDR support, NetworkX, saved investigation reopening, CSV/JSON output,
  and TLS certificate/SSL availability. Existing user data is never opened by this mode.
- Linux validation uses Xvfb with native X11 Qt; Windows and macOS validate their native
  Qt plugins. Reports/screenshots accompany successful workflow artifacts; failed builds
  preserve diagnostic logs. Public workflow permissions are read-only.
- Documented download/extraction, native dependencies, architecture choices, approval
  prompts, local builds, artifact retention and a draft-release review procedure. These
  are pre-alpha startup/integration checks, not full interactive clean-machine validation.
  Cache/investigation locations and normal live lookup behavior remain unchanged.

### Fixed — native display readability

- Reviewing the packaged startup screenshots exposed light Windows table headers with
  pale text and dark selected navigation text on native Windows/macOS styles. Explicit
  dark header backgrounds and light header/selection text preserve readable labels
  across native platforms. Table contents, precision and investigation data are unchanged.

### Validation

- Local source validation: all 114 tests and Ruff checks passed; source distribution,
  wheel, and dependency lockfile checks succeeded. The extracted Apple Silicon app
  passed all seven frozen integration checks, including ad-hoc signature verification.
- Fixed a frozen-startup failure by explicitly bundling the dynamically loaded CFFI
  backend used by the Stellar SDK/PyNaCl. This was found by testing the deliverable app.
- The first GitHub run passed all three source-platform jobs and both macOS/Windows
  bundles. Native Linux validation identified a missing `libxcb-shape0` system library;
  added it to the runner and documented Linux requirements. Startup loader logs are now
  retained on failure, and old reports/screenshots are removed before repeat validation.
  The corrected [native workflow](https://github.com/damianpitt/polarstellar/actions/runs/37007888180)
  passed all four targets: Linux x86_64, Windows x86_64, macOS arm64, and macOS x86_64.
  Each extracted bundle passed all seven checks with its native Qt display plugin.
- [Source CI](https://github.com/damianpitt/polarstellar/actions/runs/37007888166) passed
  on Linux, macOS and Windows, including all 114 tests on each platform, Ruff, version
  inspection, and source/wheel builds. Download checksums and build manifests are reviewed
  before staging the draft pre-release. Interactive clean-machine checks, developer
  signing and notarization remain pending; this version is still pre-alpha.

## [0.0.10] - 2026-09-30

### Added — read-only Soroban contract inspection

- Enabled Contracts navigation and C-address search from the main search bar. IDs
  are checksum-validated before requests; 64-character transaction hashes retain
  their existing routing. Contract inspection follows the selected network.
- Added a dedicated Stellar RPC provider using public Gateway Mainnet and SDF Testnet
  endpoints, with getNetwork passphrase verification for each lookup/event page. Its
  method allowlist contains only getNetwork, getHealth, getLedgerEntries and getEvents.
- Added readable instance details and a raw-evidence tab: executable type, WASM hash
  when available, last-modified/live-until ledgers, known instance storage, source and
  retrieval time. Instance identity is checked against the requested ledger key.
  An absent live instance remains explicitly uncertain, including possible archival.

### Added — retained contract-event exploration

- Added explicit event loading in ascending order, 20 records per page, capped at
  50 pages. The default query covers the latest 1,000 retained ledgers; users may enter
  another start ledger before inspection. Invalid/expired starts are rejected visibly.
- Captured a fixed end ledger and followed opaque RPC cursors without illegal ledger
  parameters on continuation requests. Newer events beyond the captured end are excluded.
  Deduplicated event IDs and rejected conflicting duplicates, cursor cycles, foreign
  contract events, and backwards ledger order. Failed loads retain rows for retry.
- Added selected-event evidence showing decoded scalar topics/values plus original RPC
  fields and XDR. Large integers remain exact strings; no token decimal scale, transfer
  semantics, or graph flow is inferred. Complex/unsupported values retain raw evidence.
- Added valid transaction-hash navigation to the existing Horizon inspector; its own
  historical availability still applies. Missing success flags are labeled Unknown.

### Exports, persistence, privacy, and scope

- Added CSV/JSON contract exports and saved investigations with instance, events,
  fixed query range, page provenance, retention bounds, and completion/page-limit state.
  Unqueried event history is distinguished from an empty completed query.
- Saved contract evidence is offline and excluded from single-resource library refresh;
  inspect and save again to capture newer evidence. Contract lookups bypass the response
  cache. Network/search changes and cancellation invalidate late requests.
- Public RPC providers receive contract IDs and query parameters. No private keys,
  credentials, contract execution, simulation, or transaction submission are used.
  No WASM/source downloads, function discovery, or arbitrary storage enumeration were added.
- Updated README and specification with endpoint choices, retention/precision caveats,
  supported features, and the remaining advanced-contract scope. No new dependencies.

### Validation

- Added deterministic RPC tests for valid/invalid IDs, network verification, WASM/native
  executable decoding, exact instance storage, absent/wrong entries, cursor parameters,
  ledger boundaries, event identity/status/precision, duplicate/cursor failure, stale
  responses, rate limits, RPC errors, retention validation, exports and saved snapshots.
- Local validation: all 112 tests and Ruff checks passed; source distribution and wheel
  builds, lockfile validation, and CLI version checks succeeded. A headless Qt preview
  was inspected, and readable details were separated from raw instance evidence.
- Read-only live checks on 2026-09-30 verified Testnet network/health and Mainnet's
  public documentation example contract instance plus two 20-event pages with an
  advancing cursor. This does not guarantee continuing provider availability or full history.
- GitHub's Linux/macOS/Windows checks remain pending at the time of this source update.

## [0.0.9] - 2026-09-29

### Added — bounded graph expansion and observed routes

- Added Explore multiple hops to Graph after root payments load. A separate window
  preserves the root investigation while discovered accounts can be selected for
  expansion, including by double-clicking a canvas node. Each click fetches one page
  of up to 20 records; accounts keep independent cursors and no automatic crawl occurs.
- Added explicit limits of three discovery hops, ten fetched accounts, and five pages
  per account. Root seeding uses at most five loaded pages and reports truncation.
  The canvas shows at most forty nodes; selectors, the edge table, and exports retain
  the broader discovered/filtered data. Added node dragging, zoom, pan, and Fit graph.
- Added directed per-asset edge tables with exact totals and operation-level evidence.
  Select an edge to see its transfers; double-click evidence to inspect its transaction.
  Repeated operations fetched from different accounts are counted once. Conflicting
  observations and unsupported, failed, self, or mismatched transfers are excluded.
- Added asset-specific directed routes from the root or to the root through a selected
  target, bounded to three edges and one hundred simple routes without repeated nodes.
  Asset identity includes issuer. Direction filters route queries, not the edge table.
  Paths represent observed connections, not same-fund continuity, chronological flow,
  ownership, or complete history. No amounts are summed across hops.

### Evidence, coverage, and persistence

- Added per-account source, retrieval/cache status, loaded time range, pagination and
  limit status, plus unique-operation exclusions and unfetched-account export metadata.
  End-of-available-results does not establish complete lifetime coverage. Existing cache
  settings apply; expanding an account sends that public address to the selected Horizon.
- Added expanded-graph CSV/JSON export using the existing export envelope with a new
  expanded_graph kind. Snapshots include filtered connections and evidence, route query,
  discovered unfetched accounts, page provenance, and explicit bounds/truncation flags.
- Added Save expanded graph to selected investigation. Saved graph evidence reopens
  offline and cannot be refreshed through the single-resource refresh action; build and
  save a new trace for newer evidence. Interactive graph layout restoration is not added.
- Closing the expansion window discards unsaved exploration. It is seeded independently
  of subsequent root pagination. Network/account reset closes it and rejects stale results.

### Reliability and validation

- Expansion failures retain prior evidence and cursors for retry. Cancellation uses a
  generation guard in addition to cancelling network work; retired windows remain alive
  until cancellation-resistant tasks settle. No new runtime dependencies.
- Added tests for deduplication/precision, cycles and asset isolation, depth/page/account
  bounds, invalid page identity/cursors, conflicts/exclusions, provenance exports, retry,
  per-account pagination, transaction evidence navigation, stale results after network
  changes, asset filters, seed truncation, and saved offline expanded graphs.
- Local validation: all 97 tests and Ruff checks passed; source distribution and wheel
  builds, lockfile validation, and CLI version checks succeeded. A rendered headless Qt
  preview was inspected and initial graph fitting corrected. Remote platform checks
  remain pending at the time of this source update.

## [0.0.8] - 2026-09-27

### Added — saved investigations with local notes and labels

- Added Investigations navigation with named local workspaces, reopening, renaming,
  explicitly saved notes and comma-separated labels, and confirmed deletion.
- Added Save resource to selected investigation for accounts and assets, plus a save
  action inside transaction inspectors. Account snapshots include already-loaded
  activity and graph evidence without fetching additional records. Every saved resource
  retains its network, identity, exact values, source, retrieval time, and coverage.
- Added an offline, read-only JSON evidence viewer. Multiple saves retain separate
  snapshots; this version does not restore interactive graph layouts or explorer state.
- Added explicit live refresh bypassing the optional cache. New evidence is appended,
  preserving original snapshots. Account refresh fetches the current account only;
  newer activity/graph evidence must be loaded and saved from the explorer separately.
- Added CSV/JSON investigation exports. Names, notes, and labels are excluded by default
  and included only when the annotation checkbox is selected. Only saved annotations
  are exported, clearly separated from network evidence.

### Storage, privacy, and reliability

- Added independent SQLite investigation storage under the system application-data
  directory, with schema version 1, atomic writes, a 20 MB per-investigation limit,
  and refusal to overwrite unknown future schema versions. Storage is unencrypted.
- Clearing cache does not remove investigations; deleting investigations does not remove
  exported files. The library notice tooltip exposes the local database location.
- Refresh keeps its original investigation identity even if users select another case.
  It preserves intervening saved annotations, never recreates deleted investigations,
  and retains existing evidence when network or storage operations fail.
- Unsaved annotations are protected when switching investigations or closing the app;
  adding evidence or refreshing does not erase unfinished annotation edits.
- No new runtime dependencies. Updated README and scope documentation with workflow,
  offline-viewer limitations, refresh coverage, and privacy/export behavior.

### Validation

- Added storage restart, future-schema refusal, deletion, offline reopening, annotation
  export, explorer capture, refresh failure, deletion-race, and cross-investigation
  refresh tests, plus asset/transaction capture and refresh coverage.
- Local validation: all 87 tests and Ruff checks passed; source distribution and wheel
  builds, lockfile validation, and CLI version checks succeeded. GitHub platform checks
  remain pending at the time of this source update.

## [0.0.7] - 2026-09-24

### Added — asset and issuer inspection

- Enabled Assets navigation with direct code/issuer search. Overview offers Inspect
  selected asset and balance double-click navigation. Payments offers Inspect selected
  payment asset while preserving transaction double-click behavior; path payments use
  the destination asset recorded in the payment row.
- Issued assets retain case-sensitive code, full checksum-valid issuer, and network.
  Assets sharing a code remain distinct. Invalid identifiers are rejected before I/O;
  mismatched identities, ambiguous responses, and malformed statistics are rejected.
- Displayed Horizon account counts and exact balances by authorization state, plus
  claimable-balance, liquidity-pool, and contract counts/amounts where available.
  Missing fields remain unknown; no circulating-supply estimate or valuation is inferred.
- Displayed issuer approval, revocation, immutable authorization, and clawback flags
  with plain-English labels. Flags are not an endorsement or proof of issuer trust.
- Added Inspect issuer account and activity, opening the existing account explorer.
  Transactions, Operations, and Payments then show the issuer's account-wide activity,
  not a feed filtered to the selected asset.
- Added native XLM inspection with no issuer and no network request. Native supply
  statistics are not included; an issued asset named XLM remains distinct. Liquidity
  pool shares and standalone contract tokens are outside this view's scope.
- Added CSV/JSON asset export through schema version 1, preserving exact statistics,
  unknown fields, flags, identity, retrieval time, source, and coverage. Native exports
  retain their definition/provenance metadata even without statistic rows.

### Reliability, privacy, and compatibility

- Added cancellable asset loading, retry through Inspect asset, stale-response rejection,
  and reset on network/account/cache-context changes. Exports and issuer navigation
  remain disabled until a successful response. Navigation uses the displayed snapshot,
  not unsubmitted edits to the issuer field.
- Issued asset lookups use the selected network's Horizon /assets endpoint and send the
  code and public issuer. Asset statistics load live even with caching enabled; existing
  cache formats and account/activity behavior are unchanged. Issuer websites and TOML
  files are not fetched. No new runtime dependencies.
- Updated README and specification with usage, field limitations, export behavior,
  and implemented status. Existing platform support and pre-alpha limitations apply.

### Validation

- Added tests for same-code/different-issuer identity, precise amounts, unknown values,
  malformed data, validation before requests, network routing, cache bypass, native XLM,
  stale responses, errors/retry, issuer/balance/payment navigation, and asset exports.
- Local validation: all 81 tests and Ruff checks passed; source distribution and wheel
  builds succeeded; dependency lockfile and CLI version checks passed. GitHub platform
  checks remain pending at the time of this source update.

## [0.0.6] - 2026-09-15

### Added — local CSV and JSON exports

- Added Export CSV and Export JSON controls to Overview, Transactions, Operations,
  Payments, Graph, and transaction inspectors. Controls become available after a
  successful load, including empty responses, and clear when the investigation resets.
- Overview exports balances and trustline details with account metadata. Activity
  exports include all loaded rows and stable identifiers. Exporting makes no new
  network requests; use Load more first to extend the saved coverage.
- Graph exports honor the current asset and direction filters and include every
  matching table relationship, exact totals, and supporting transfer evidence. The
  canvas's 30-counterparty limit does not restrict export. Exclusion counts describe
  all loaded payment records, including those outside the selected filters.
- Transaction exports retain metadata, exact fees, ordered available operations,
  readable explanations, raw Horizon evidence, and warnings about incomplete data.
- Introduced export schema version 1 with software version, export timestamp, network,
  data source, original retrieval times, cache labels, and coverage descriptions.
  Activity exports preserve individual page provenance when cached and live results
  are mixed, plus the loaded time range, next cursor, and end-of-available-results flag.
  These are snapshots of loaded Horizon data, not claims of complete lifetime history.

### Accuracy, privacy, and file handling

- JSON stores monetary amounts as exact strings. CSV repeats metadata columns and
  stores nested provenance/evidence as JSON cells; empty results keep a metadata row.
  Both formats are UTF-8. Import amounts and identifiers as text in spreadsheets to
  avoid automatic rounding or conversion.
- CSV prefixes formula-like cells with an apostrophe. JSON retains original text.
  CSV quoting preserves commas, quotes, line breaks, and non-ASCII content.
- Save dialogs support cancellation and destination selection. Writes use temporary
  files beside the destination and atomic replacement, preserving existing contents
  when replacement fails and cleaning temporary files. Save failures are reported.
- Exports are unencrypted local files, created only on request, independently of
  optional caching. Clearing the cache does not remove exported investigations.
- No new runtime dependencies. Updated README and specification to distinguish
  implemented exports from the remaining roadmap.

### Validation

- Added automated export checks for precision, Unicode/CSV quoting, spreadsheet
  formula protection, empty results, mixed page provenance, graph filters/evidence,
  network reset, partial transactions, cancellation, successful saves, and failed writes.
- Local validation: all 65 tests and Ruff checks passed; source distribution and wheel
  builds succeeded; the lockfile check and CLI version check passed. Cross-platform
  GitHub checks remain pending at the time of this source update.

### Documentation — 2026-09-15

- Reorganized the README into clearly separated sections with shorter paragraphs,
  descriptive headings, navigation links, and comparison tables to improve GitHub readability.
- Added project background, a current-feature overview, requirements, installation steps,
  a first-investigation walkthrough, graph controls, and cache usage instructions.
- Separated implemented behavior from the future roadmap and explained history coverage,
  counterparty exclusions, privacy, architecture, and platform-check limitations.
- Corrected outdated repository descriptions that still labeled implemented analysis,
  provider, and storage modules as future work.
- Documentation-only update; application version remains 0.0.5.

## [0.0.5] - 2026-09-13

### Added — optional local SQLite cache

- Added **Use local cache** above the investigation workspace. It starts off each time
  the application opens, so normal searches do not create a database until enabled.
- Enabled caching stores fetched account snapshots, individually keyed activity pages,
  and complete transaction details in a platform-specific Qt cache directory outside
  the repository. Hover the cache status to see the database path.
- Accounts and activity pages expire after 60 seconds. Complete transaction details
  expire after 24 hours. Expired records are fetched remotely; they are not silently
  returned as an offline fallback. Partial transaction details and failed requests are
  not cached, allowing subsequent requests to retry missing operations.
- Cache keys include provider identity, representation revision, resource type, network,
  identifier, activity kind, and pagination cursor. Identical addresses on Mainnet and
  Testnet cannot reuse each other's snapshots.
- Cached results display **Local cache** and retain their original source and retrieval
  timestamp. Live results and storage failures are labeled separately. Money is serialized
  as exact decimal text rather than floating-point numbers; structured transfer evidence
  and transaction-operation ordering are preserved across a restart.

### User controls and behavior

- Uncheck **Use local cache** and investigate again to force live requests. Changing this
  control clears the displayed investigation and invalidates requests from the previous mode.
  Disabling caching leaves existing disk snapshots intact until they expire or are cleared.
- **Clear cache** deletes stored rows, compacts the SQLite database, and clears the current
  investigation. It remains available while caching is off. Failures are reported rather
  than claiming data was removed. Clearing an unused cache does not create a database.
- Disk operations run outside the Qt event loop. Cancellation and deletion are coordinated
  so a pending request or an already-started write cannot refill a just-cleared cache.
- Corrupt, unavailable, or incompatible cache storage falls back to live fetching. Unknown
  schema versions are preserved rather than overwritten. Resource and network identities
  are checked before cached snapshots are used or newly fetched snapshots are stored.

### Storage scope and privacy

- Schema version 1 stores JSON snapshots only; it does not deserialize executable Python
  objects. Cache decoding accepts only known domain containers and validates field types.
- Retention is bounded to 250 snapshots and at most 2 MB per payload. Old entries are pruned
  during writes; expired entries are removed when read. This is a disposable response cache,
  not a complete historical index, saved-investigation system, or automatic watchlist.
- Local snapshots contain searched public ledger data and are not encrypted. System backups
  or filesystem snapshots may retain prior copies independently of the application.
- The existing ignore rules exclude SQLite files and sidecars. No database or local project
  instruction file is included in the public repository.

### Documentation and validation

- Added plain-English docstrings and comments explaining persistence, expiry, exact-value
  serialization, cancellation, clearing, and the affected UI lifecycle code.
- Added isolated tests for disabled-cache behavior, restart reuse, expiry, network/cursor
  separation, transaction completeness, corrupt storage, schema protection, bounded retention,
  typed serialization, late writes during deletion, and the visible cache controls.
- Updated the README, project specification, package metadata, and lockfile to 0.0.5.

## [0.0.4] - 2026-09-11

### Added

- Graph section with one-hop counterparty analysis from the Payments list's fetched records.
- Exact incoming/outgoing totals grouped by counterparty and full asset identity, with
  operation counts and transaction evidence. Different issuers are never combined.
- Successful direct payments and account-creation funding included; failed transactions,
  self-transfers, path payments, merges, unsupported identifiers, and unrelated records
  excluded explicitly. Repeated operation IDs do not double-count.
- NetworkX directed relationship model and native Qt graph rendering, with arrows,
  draggable nodes, zoom, pan, fit, hover summaries, and right-click address copying.
- Asset/direction filters and a counterparty table ranked by operation count. The graph
  shows up to 30 filtered counterparties; the table retains all fetched relationships.
- Double-click a node or counterparty row to investigate that account. Select a table row
  to see supporting operations; double-click evidence to open its transaction.
- Graph and Payments share pagination, loading/retry states, source and retrieval metadata.
  Switching accounts/networks clears analysis and rejects stale requests.

### Scope

- Totals cover loaded records only and are not lifetime balances. End of available results
  means the end of Horizon's available history, not a guarantee of complete ledger history.
- This is a one-hop graph. Branch expansion, path-payment routing reconstruction, persistent
  investigations, labels, and saved graphs remain planned.

## [0.0.3] - 2026-09-09

### Added

- Transaction inspection from selected rows in Transactions, Operations, or Payments,
  with a button or double-click. Activity lists retain their loaded pages.
- Direct transaction-hash search with hexadecimal validation and Mainnet/Testnet separation.
- Non-modal transaction inspector showing status, ledger, time, memo, source account,
  fee payer, exact charged fees in XLM and stroops, and ordered operations.
- Readable explanations for payments, path payments, account creation/merge, trustline
  changes, sell/buy/passive offers, and recognized account-option changes.
- Operation-specific source accounts, raw Horizon transaction/operation data, and explicit
  unsupported/malformed-operation explanations.
- Failed-transaction instructions marked as not applied; incomplete operations explicitly
  labeled while keeping available transaction metadata visible.
- Reload, cancellation when closing the inspector, and stale-response protection when
  changing the account/network or searching again.
- Tests for ordered multi-page operations, failed transactions, partial data, wrong
  transaction identities, decimal precision, decoder fallback, and dialog lifecycle.

### Validation and scope

- Confirmed the previous Windows failure was the already-fixed UTF-8 changelog test;
  the subsequent 0.0.2 checks passed on all three operating systems.
- Decoding uses Horizon's parsed fields. General XDR decoding, Soroban execution decoding,
  complete historical coverage, and tracing remain planned.

## [0.0.2] - 2026-09-09

### Added

- Transactions, Operations, and Payments navigation for the inspected account.
- Asynchronous Horizon activity fetching, newest first, with 20 records per page.
- Independent “Load more” pagination for each list, with end-of-results and empty states.
- Transaction hashes, status, source accounts, operation counts, and fees in stroops.
- Operation types, transaction references, and payment parties, exact amount strings,
  and asset codes with issuers. Path-payment amounts represent destination amounts;
  account-merge amounts unavailable from this endpoint are shown as unavailable.
- Source, retrieval time, network, and available-history coverage notices.
- Retry for failed pages without discarding existing rows or advancing the cursor.
- Stale-page rejection after account/network changes, duplicate-row suppression, and
  protection against repeated loading while a page is in progress.
- Application version in the window title and header; version consistency test.
- This changelog, included in the repository allowlist.

### Fixed

- Explicit UTF-8 reading in version/changelog verification for Windows compatibility.

### Scope

- Activity lists use Horizon's available history and request failed records too.
- Complete historical coverage, detailed transaction decoding, live streaming, graphs,
  local persistence, and exports remain planned.

## [0.0.1] - 2026-09-08

### Added

- Python/Qt desktop skeleton with uv packaging and dependency lockfile.
- Checksum-valid Stellar G-address lookup through a provider/service abstraction.
- Mainnet and Testnet Horizon account details, balances, and trustlines.
- Exact decimal balances, asset issuer identities, trust limits, and authorization states.
- Asynchronous loading, cancellation, errors, and stale-result protection.
- Automated checks on Linux, macOS, and Windows; account explorer tests.
- Project specification, README, MIT license, and independent-project notice.
- Repository ignore rules for local configuration, credentials, generated artifacts,
  private investigation data, and caches.

The initial repository was created on 2026-09-07; account lookup followed under the same
0.0.1 version. This entry consolidates that initial development history.
