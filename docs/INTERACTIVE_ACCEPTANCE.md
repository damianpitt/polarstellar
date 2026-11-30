# Interactive candidate review — 2026-11-25 and 2026-11-29

PolarStellar is an open-source project, not affiliated with the Stellar Development Foundation.

This is a partial acceptance record, not a completed V0.1 sign-off. Keep observed native UI
results separate from synthetic widget tests and unavailable clean-machine environments.
Use [the manual template](MANUAL_ACCEPTANCE.md) to complete the remaining target reviews.

## Latest status — 2026-11-30

Current source and uploaded three-platform bundles: **0.0.33**. The native UI observations
below identify the exact local Mac candidates reviewed on November 25 and 29. The November 30
uploads have separate archive identities; automated results do not transfer manual sign-off.

| Check | macOS available host | Linux / Windows interactive review |
| --- | --- | --- |
| Keyboard traversal through selectors, buttons and export | Passed on local 0.0.33 | Not run; source regressions pass on both |
| Accepted/declined overwrite, permission error and successful retry | Passed across the dated 0.0.32/0.0.33 reviews | Not run |
| Populated direct graph: node drag, wheel zoom, pan, keyboard fit, evidence selection | Passed on local 0.0.33 with one bounded live sample | Not run |
| Targeted live WASM specification and explicit persistent storage key | Passed on Mainnet through native controls; exact limits below | Not run interactively |
| Clean consumer-machine launch, approval prompts, OS display scaling and assistive readers | Not run | Not run |

All **672 source tests pass per platform**. These results do not close the interactive
Linux/Windows gate or establish compatibility with every desktop/OS version.

## Candidate and environment — 2026-11-25

- Downloaded native candidate: **0.0.31**, macOS arm64, from
  [native run 45315599985](https://github.com/damianpitt/polarstellar/actions/runs/45315599985).
- Source commit: `6fd97686a644cc9eb252080e20462209d631e5ba`; manifest records a clean build.
- Archive SHA-256: `72eec0f08a44aa559761056bd6a51f3bb921ddae9f3c21c353bcfa2bd45d650c`.
  Matching checksum and deep/strict ad-hoc signature verification passed before launch.
- Review host: macOS **27.2.1**, build **26B131**, Apple Silicon/arm64; existing development
  machine. Python/Qt are installed on this host. It is not a fresh consumer machine.
- The download/extraction has no `com.apple.quarantine` attribute. Normal native launch
  succeeds, but this path does **not** exercise downloaded-app Gatekeeper approval.
- Source corrections in this review: **0.0.32**, clean source
  `4d1357d39be84ddc876172b7bedbf46bd60a2ccf`. The local macOS archive passes eleven extracted-app
  checks with the native Cocoa plugin. Uploaded three-platform archives remain 0.0.31.
- Local rebuilt archive: `PolarStellar-0.0.32-macos-arm64.zip`, 51,008,117 bytes, SHA-256
  `ad2697647725289cb9b526e28665e67b7ae9bcd26e19d773139d6802bf0a9760`.
  Checksum, clean manifest and deep/strict ad-hoc signature verification passed. This archive
  was extracted for the native recheck and remains local, without a binary upload.

## Observations and pending checks — 2026-11-25

| Check | macOS available host | Linux x86_64 | Windows x86_64 |
| --- | --- | --- | --- |
| Verified archive/signature and normal launch | Passed for downloaded 0.0.31 | Automated 0.0.31 only | Automated 0.0.31 only |
| OS approval prompts / clean consumer-machine launch | Not run; no quarantine, development host | Not run | Not run |
| Public account lookup and native control feedback | Passed, Mainnet public sample | Not run interactively | Not run interactively |
| Native export dialog open/cancel | Passed | Not run | Not run |
| JSON and CSV save / inspect exact metadata | Passed | Not run interactively | Not run interactively |
| Decline native overwrite confirmation | Passed; existing export preserved | Not run | Not run |
| Save-error feedback and return to explorer | Observed; permission-denied destination not isolated | Not run | Not run |
| Pointer drag / pan / wheel gestures | Synthetic Qt checks passed; physical gestures pending | Synthetic source checks passed | Synthetic source checks passed |
| Native menu navigation / enlarged text | Passed for rebuilt 0.0.32; Graph/Overview, 150%/200%/100%, scrolling | Source checks passed; native interactive review pending | Source checks passed; native interactive review pending |
| Display scaling / assistive screen readers | Not run | Not run | Not run |
| Full manual workflow and clean-machine acceptance | Pending | Pending | Pending |

The account lookup used a public Mainnet sample and the real Horizon endpoint on
2026-11-25. CSV/JSON exports were saved through the Cocoa save panel and parsed locally.
They identify the selected account, Mainnet, `https://horizon.stellar.org`, original UTC
retrieval time, authority data and an exact native XLM amount. This is a single observation,
not continuous provider availability or lifetime balance history. No signing or transaction
submission was involved. Local review exports/screenshots are ignored and not published.

The overwrite panel explicitly offered Cancel and Replace for the existing review export.
Cancel returned to the save panel; cancelling that panel returned to the explorer. Compare
the file hash before/after to verify preservation; this review confirmed identical SHA-256
before/after for the existing JSON export. Successful replacement and filesystem
permission errors still need isolated destination checks on the target desktops.

The rebuilt 0.0.32 app exposed Navigate and View in the native menu, and the named Explorer
pages list in the accessibility tree. Graph and Overview navigation retained the account,
network and loaded evidence. Text enlarged to 150% and 200%; scrolling reached lower graph/
table content, with horizontal scrolling also needed at 200%. Restoring 100% retained the
same account and graph coverage. The sampled page contained 20 unsupported direct-graph
records, correctly reported as excluded with zero direct counterparties. This is not a
manual review of populated relationship gestures. A second native JSON save in 0.0.32
completed and parsed with the expected software version, network and exact XLM amount.
Graph node labels and native system dialogs retain their own sizing. Physical gestures,
hardware keyboard workflow and assistive screen-reader acceptance remain pending.

## Corrections in 0.0.32

1. The graph wheel handler treated every nonpositive vertical delta as zoom-out. Horizontal
   scrolling and zero-delta boundaries therefore changed scale unexpectedly. Handle vertical
   angle/pixel deltas explicitly; delegate horizontal/boundary events to ordinary scrolling.
2. Graph zoom/fit had pointer-only controls. Add focused-canvas plus/minus/zero keys and keep
   ordinary arrow-key panning. Direct and expanded graphs share the implementation. Synthetic
   checks cover bounds, fit, modified keys and dragging with retained transaction tooltips.
3. Add native Navigate menu actions and standard page/search shortcuts as alternatives to
   the sidebar. Name important controls and provide visible focus borders. These expose
   navigation without requiring pointer access to graph nodes.
4. The theme used fixed 14-pixel text without an in-app enlargement option. View → Text size
   supplies 100%, 125%, 150% and 200% choices for the current session, preserving loaded context.
   Scrolling remains available at compact sizes. Native OS density/accessibility testing is
   separate and remains pending; graph node labels and native system dialogs keep their own sizing.

## Repeatable validation

Nine new offline cases and the full **670-test** suite pass locally with Qt offscreen, plus
Ruff lint/format. These are synthetic events, not physical pointer or screen-reader results.
No new runtime dependencies, provider behavior, database schema or export format changes.

[Source run 45714463842](https://github.com/damianpitt/polarstellar/actions/runs/45714463842)
passed **670 tests on each platform** for source `4d1357d`, plus Ruff, locked dependency/version
checks and source archive/wheel builds. Linux used `ubuntu-24.04`, macOS `macos-latest` and
Windows `windows-latest`; Qt widget checks used offscreen rendering. This does not validate
native file dialogs, OS approval, system display scaling or assistive readers on those runners.

Local 0.0.32 extracted-app validation: **eleven checks passed**, frozen arm64, Qt 6.11.2,
Cocoa, using temporary fixture storage. Native menu/text/export observations above were then
performed on that extracted app. Portable uploads: not performed for this source correction;
repeat three-platform native qualification at the selected release-candidate step. Local
archives, review JSON/CSV and screenshots remain excluded from Git and source packages.

## Remaining release gate and next planned slice

The dated follow-up below records additional completed observations; pending platform and
clean-machine checks remain open unless explicitly updated there.

Complete interactive clean-machine acceptance on Linux x86_64 and Windows x86_64, and the
remaining macOS quarantine, physical gesture, scaling and assistive-access checks. Repeat
native dialogs with save, cancel, declined/accepted overwrite and permission-denied destinations;
review graph pan/zoom/fit, keyboard focus, 100–200% text and realistic interrupted workflows.
Also finish targeted live WASM/specification and explicitly supplied storage-key review.
Fix verified findings and requalify exact portable candidates before a V0.1 release candidate
or release publication. Keep unavailable checks pending; Mac Intel remains excluded.

## Follow-up — 2026-11-29

The available desktop remains the same macOS 27.2.1 arm64 host. No interactive Linux or
Windows desktop was available. The initial review used the same extracted 0.0.32 archive
identified above, without altering OS approval, keyboard or display preferences.

- Inspect the Mainnet router address published in the
  [Soroswap repository](https://github.com/soroswap/core). Production RPC confirms a WASM
  instance with hash `4c3db3ebd2d6a2ab23de1f622eaabb39501539b4611b68622ec4e47f76c4ba07`.
  The desktop loads the pinned code/specification without executing functions. The native
  JSON export contains **27 declarations**, status Available, specification hash
  `b4eefb05f8c599cfbd58d951ff25669a9ba01d0bffd7e077c95771e226e744e8`, 34,253-byte WASM,
  code retrieval ledger 65,738,457 and retrieval time 2026-11-29 18:53:07 UTC. The published
  address is a sample-selection source, not verification of source-code identity or ownership.
- Save that specification through the Cocoa panel to a deliberately created disposable
  review file. Observe the native existing-file alert, choose Replace, receive success,
  and parse the resulting versioned JSON. Declined overwrite was already checked on
  2026-11-25; this adds accepted replacement. No personal file is used as the destination.
- Inspect the published factory and read one explicit persistent symbol key,
  `PS_REVIEW_MISSING_20261129`. The desktop reports **No entry returned**, RPC ledger
  65,738,506, exact LedgerKey, source/network/time and the uncertainty notice. This is not
  evidence that the key never existed. No key enumeration or contract execution occurs.
- Discover a keyboard-navigation finding: Shift+Tab from the key field skips the format
  selector and moves to the earlier event-start text field. A disposable native Qt process
  reports a text/list-only focus policy. Source 0.0.33 chooses all-controls traversal for
  this application so enabled selectors/buttons can be reached without changing OS settings.
  Native file panels keep their own platform focus behavior.

Published storage layout used to select one explicit positive read:
[factory storage source](https://github.com/soroswap/core/blob/main/contracts/factory/src/storage.rs).
The operator chooses the persistent enum variant `PairWasmHash`, encoded as a ScVal vector
containing that symbol, before querying. Reading one known key does not enumerate storage
and does not prove the deployed code matches the published source.

### Corrected native candidate and keyboard recheck

- Clean source: `af4ca5cb0329f81c88137c73f19bc4742a1cd015`, version **0.0.33**.
- Local archive: `PolarStellar-0.0.33-macos-arm64.zip`, **51,015,083 bytes**, SHA-256
  `f6eec00a32998b28d813a39be43b3008137f94fa968eedf74aa13e3e113f35eb`.
  Exact manifest/version/clean state, archive checksum and deep/strict ad-hoc signature
  were verified before native review. The build uses Python 3.12.13, PyInstaller 6.22.3
  and Qt 6.11.2; all eleven extracted-app checks pass using Cocoa and disposable fixtures.
  The startup check now also requires all-controls keyboard traversal at the real entry point.
- In that extracted app, supply the explicit ScVal key and use Shift+Tab to reach the format
  selector. Down selects ScVal XDR; Tab reaches the key, durability and read button. Space
  starts the read. After acceptance, Tab reaches CSV/JSON export and Space opens the native
  save panel. This verifies the reported keyboard failure is fixed in the packaged app,
  without changing OS preferences. These were native keyboard inputs, not QTest calls.

### Exact positive storage-key observation

Factory: `CA4HEQTL2WPEUYKYKCDOHCDNIV4QHNJ7EL4J4NQ6VADP7SYHVRYZ7AW2`, Mainnet,
durability **Persistent**. Supplied ScVal XDR:
`AAAAEAAAAAEAAAABAAAADwAAAAxQYWlyV2FzbUhhc2g=` (`Vec[Symbol("PairWasmHash")]`).

The desktop accepts the returned matching entry at RPC ledger **65,738,595**, retrieved
2026-11-29 **19:04:32 UTC**. Last modification: **65,249,903**; reported live-until ledger:
**67,323,502**. The exact 32-byte value is
`18051456816b66f12e773a56f77c5794fac1b1fb7ab6e22d4fad5a412770f73e`.
This is a raw byte value with no inferred financial units. Native JSON and CSV exports
retain the request, raw evidence, source, network and ledger metadata. This closes one
targeted positive read, not temporary-storage, archival/restoration or lifetime-state coverage.

### Permission failure and recovery

Use a deliberately created local directory with write permission removed, containing one
known original file. Choose that directory in the Cocoa CSV save panel. PolarStellar reports
the actionable export failure, retains the accepted storage lookup and returns to the UI.
The denied directory contains only its original unchanged file: no destination or temporary
file was created. Restore the test directory permissions after inspecting it.

Retry through the native panel to a writable local review directory. The CSV save succeeds;
parsing confirms the original **65,738,595** lookup ledger and exact bytes remain unchanged.
The retry does not refetch or silently replace evidence. This tests filesystem permission
denial; disk-full, sandbox/TCC denial and network filesystems retain their own untested scope.

### Populated native graph review

Choose a public account from one bounded 200-record Horizon payment page, then load its
first account-payment page through the desktop. Source `https://horizon.stellar.org`, Mainnet,
retrieval **2026-11-29 19:07:35 UTC**. The accepted page contains **20 records**, seven
counterparty relationships, no direct-graph exclusions, and an available older-page cursor.
Loaded record times span **2026-10-27 15:32:33 UTC–2026-11-29 18:54:21 UTC**. These are bounded
provider observations, not lifetime totals, ownership claims or continuous endpoint health.

Native pointer input moves one counterparty node; its arrow follows. Wheel input zooms the
populated canvas. After zooming enough to create scrollable content, dragging empty canvas
pans the view (the visible vertical scroll position changes). Keyboard **0** fits the graph
again with the moved node retained. Selecting a relationship shows its supporting operation
IDs, timestamps, exact amounts and transaction hashes. The reviewed outgoing row still totals
**4,333.4595140 XLM** across six operations. Graph JSON saved through the native panel parses
with seven relationships and all 20 supporting records, unchanged filters/network/source.

This closes one direct-graph native pointer/keyboard scenario on the available Mac. It does
not certify physical touchpad momentum/pinch behavior, expanded-graph interaction, accessibility
readers, other display scales or the unavailable Linux/Windows desktops. Earlier synthetic
tests retain their separate scope. Local exports/captures remain inside the ignored collection.

### Source validation and remaining gates

[Source run 46298620753](https://github.com/damianpitt/polarstellar/actions/runs/46298620753)
passed **672 tests per platform** on Linux, macOS and Windows for source `af4ca5c`, plus Ruff,
locked dependency/version checks and source archive/wheel builds. Local tests, lint/format,
lockfile and package inspection are also recorded alongside this update. Later documentation
commits record outcomes; the local archive retains the exact clean build source above.

At the November 29 source update, uploaded three-platform bundles remained 0.0.31; no
binaries were uploaded with that update. The November 30 upload record follows below.
Next planned slice: complete interactive clean Linux/Windows review and the remaining macOS
approval, clean-machine, OS scaling and assistive-reader checks; resolve findings and
requalify exact native candidates before a V0.1 release candidate. Mac Intel stays excluded.


## Three-platform uploads and automated recheck — 2026-11-30

Upload version **0.0.33** from clean source
`d70b243c1595b1473ff5a980855eb303d2488b00` for Linux x86_64, macOS arm64 and Windows x86_64.
[Source CI](https://github.com/damianpitt/polarstellar/actions/runs/46299784744) and each
native package job pass **672 tests per platform**. Each extracted bundle and subsequent
fresh-runner desktop check passes all eleven offline workflows with native Qt plugins.
All three build manifests, startup screenshots and final qualification reports were reviewed.
[Downloads and exact archive hashes](RELEASES.md#0033-native-candidates) identify the bundles.

Linux/Windows live checks pass on attempt 2. Mac passes Mainnet and both RPC workflows, but
its Testnet payment-history request times out in all three attempts. Keep this live gate
incomplete and the overall native run failed, with previous reports linked in the release
record. Rechecks reuse the exact archives; no timeout is silently converted into success.

The new hosted Mac archive uses Python **3.12.10** and SHA-256
`15e9d10b9873255b57a42e7cf86e3358c9866138c390ad31dd95c2b53c9d09e1`.
The November 29 local review archive used Python **3.12.13**, source `af4ca5c` and a different
hash. There are no application/test/tool/workflow/dependency changes between that source
and `d70b243c`, but these are different binary candidates. Prior manual observations remain
attached to their original archive; automated requalification is not a manual sign-off.

No new interactive Linux/Windows or clean consumer-machine results are claimed. OS approval,
native dialogs, physical gestures, OS display scaling and assistive-reader gates remain
open. Local captures/exports stay excluded from Git and native archives. Next planned work:
investigate the Testnet timeout and repeat the Mac live check, then complete remaining
interactive gates and resolve findings before qualifying an exact V0.1 release candidate.
