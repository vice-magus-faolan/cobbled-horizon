# Verification record

## Current 26.3 evidence

### Bedrock 26.70 hotfix

December 19, 2026: pack candidate `26.3.0.1.9` pins [Geyser-Fabric `2.12.2-b1344`](https://modrinth.com/mod/geyser/version/9tsiO6B9) (`wKkoqHrH/9tsiO6B9`), [upstream build 1344](https://download.geysermc.org/v2/projects/geyser/versions/2.12.2/builds/1344) from commit `6445847491c69ee2f96830e69e4e9d6075f57363`. The downloaded JAR matched the pinned SHA-512 and that build's Fabric SHA-256. At that commit [GameProtocol](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/network/bedrock/GameProtocol.java) registers Bedrock 26.70 and 26.71 on protocol 2259. [GeyserConfig](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/configuration/GeyserConfig.java) defaults `bedrock.signaling.mode` to `builtin`, offers `nxs` and `hybrid`, and names Warden as the default external endpoint. [ConfigMigrations](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/configuration/ConfigMigrations.java) carries configs to version 12 without rewriting an explicit mode. `SignalingConfig.port` documents the `-DgeyserSignalingPort` JVM property, falling back to the Bedrock port. [NetherNetServer](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/network/bedrock/nethernet/NetherNetServer.java) compares that effective signaling port with the Java port and, on a match, falls back to external signaling with the configured `nxs.endpoint` passed to the provider; it logs the issued join address on registration. The pack config now sets `mode: builtin` explicitly; Floodgate, other pins and policy are unchanged. Source validation, the inventory test and the 36-reference no-JAR export passed on the initial pin commit.

Affected players are primarily on Nintendo Switch reporting "Door"; whether that happens on the way into BedrockConnect or on the transfer from its menu is unknown. Public reports in [BedrockConnect #746](https://github.com/Pugmatt/BedrockConnect/issues/746) and [#730](https://github.com/Pugmatt/BedrockConnect/issues/730) describe Switch 26.70 transfers failing with `InitialConnection-115` and later succeeding once the destination served signaling over HTTPS with a publicly trusted certificate for its hostname. That is external, unverified evidence, not a diagnosis of this server. Apart from the hosted CI below, no server, client, join or Warden registration was exercised for this candidate. The [hybrid trial](deployment.md#optional-hybrid-trial-for-existing-hosts) is documented, not activated, and the upgrade is not claimed to fix the failure. For predecessor commit `5c810179c41a3febd38d73579281019ec83997ad` only, [hosted run 50552864662](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/50552864662) attempt 1 passed `validate` and `native-acceptance` with built-in signaling (first install and offline restart). It did not exercise a live Switch join, hybrid signaling or any external registration, and it does not cover later revisions.

The b1344 record is unresolved for binary redistribution; the public export remains original-host references, approved configs and notices, with no JARs.

The December 11 record below is historical and does not certify b1344.

December 11, 2026: pack candidate `26.3.0.1.8` pins [Geyser-Fabric `2.12.2-b1333`](https://modrinth.com/mod/geyser/version/fooIfQ60) (`wKkoqHrH/fooIfQ60`). The downloaded JAR matched the pinned SHA-512 and [upstream build 1333](https://download.geysermc.org/v2/projects/geyser/versions/2.12.2/builds/1333) SHA-256. Its embedded build revision matches the [protocol registration](https://github.com/GeyserMC/Geyser/blob/52e8a8ae5e476e8bd41b16c7b961c8e005c774ea/core/src/main/java/org/geysermc/geyser/network/bedrock/GameProtocol.java#L84-L90) for Bedrock 26.70 (2259), absent from build 1281. The JAR declares Minecraft `~26.3`, Fabric Loader `>=0.19.5` and Fabric API; the pack retains its existing Java, Fabric Loader, Fabric API and Floodgate pins.

This is artifact and upstream source evidence, not a server boot, successful live join or deployment. Require this revision's own hosted `validate` and `native-acceptance` results. At an authorized deployment, check [direct Bedrock and console-helper joins separately](acceptance-tests.md#clients-and-cross-play) and verify the existing Floodgate identity and network policy.

The older b1281 binary clearance stays bound to that exact artifact. The b1333 record is unresolved for binary redistribution; the public export remains original-host references, approved configs and notices, with no JARs.

### Prior OurDiscount and published-release evidence

Reconciled November 30, 2026. Candidate `26.3.0.1.7` selected OurDiscount `NkCzh5Pg/gMWXzRMr` and its explicit Fabric Language Kotlin dependency `Ha28R6CL/SKW1BTL3`; see the [dated assessment](#ourdiscount-263). Source validation, the 36-reference no-JAR export and 124 unit tests passed on the revised product inputs. Hosted `validate` and `native-acceptance` jobs passed in [PR 57 workflow run 46343481792](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46343481792), attempt 1 (`pull_request`), on OurDiscount revision `2e2c87a2f8b91ec489fe6b7fc8fdc0570fb1793e`. [Run 46318545663](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46318545663) passed on `5f5971a3cf7c80ff9a81647aed1527c7391ac979`, the historical Simple revision, not OurDiscount. Later PR revisions still require their own applicable hosted checks and human review before merge.

The successful [PR57 workflow run 46309316004](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46309316004) checked predecessor `c0dec5ccde493ae82dfa865a36b3e9152926231a`, which selected a different CurseForge mod. That result and its gameplay observations are historical, not OurDiscount passes. The earlier published-release evidence below retains its November 19 reconciliation scope:

- **Hosted and published:** [v26.3.0.1.4](https://github.com/vice-magus-faolan/cobbled-horizon/releases/tag/v26.3.0.1.4)
  (release `449277512`) was published November 17, 2026 at `22:29:33Z`, non-draft,
  non-prerelease and Latest at reconciliation preflight. Its exact tag source is
  `dd8b40ecc017f3e98e739e83d8ae70729d6f3f02`.
  [Workflow run 44190025103](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/44190025103)
  succeeded with jobs `validate` (`134416621616`), `native-acceptance`
  (`134417269399`) and `publish` (`134418409229`). These are existing release
  properties, not permission to alter that release.
- **Native assertions:** the same `scripts/native_acceptance.py` is retained in
  this source. The run validated the selected artifact/checksum and materialized
  its actual `.mrpack`; provisioned the pinned Minecraft/Fabric under Java 25;
  reached readiness, saved all dimensions and exited cleanly on first boot and
  an offline restart. It checked MSS/Hopo generated placement/toggle values, no
  missing-set/config recovery and Moog namespace migration. LuckPerms assertions
  covered fresh group import, conflicts, unrelated group/user/context preservation,
  deliberate repeat, export/import roundtrip, effective synthetic-account waystone
  permissions and persistence without startup seed reapplication, followed by
  explicit reconciliation. This is real native-server execution with synthetic
  identities, not a real-player, DatHost or all-configuration behavioral pass.

### Current deployment

**Deployment.** `jabez007` runs the 26.3 pack on DatHost, as reported on November 19, 2026. The outstanding checks below haven't been run on that server yet.

### Outstanding checks

Designated-host real Java/Bedrock login, reconnect, chat and gameplay; Geyser
UDP/TCP/signaling and account allocations; live account permissions/OP boundaries;
worldgen density/progression/performance; JEB scheduling and full/differential
restore drills; provider backup scope and recovery. The
[complete acceptance checklist](acceptance-tests.md) remains, including Epic,
Explorify Black Spiral, DnT, graves, waystones and villager/crop behavior.

These are outstanding checks on an already-deployed pack, not prerequisites to
that past deployment. Existing releases/assets are unchanged. Historical sections
below retain their dated scope and are not retroactively certified by this evidence.

## OurDiscount 26.3

November 30, 2026: a fresh generated-world experiment on the designated development host exercised exact OurDiscount `NkCzh5Pg/gMWXzRMr` with Kotlin `Ha28R6CL/SKW1BTL3`, the actual 26.3 pack, Fabric Loader 0.20.1 and Java 25. All 36 runtime artifacts were revalidated against the no-JAR archive SHA-256 `caf905d948c9ea0c7dbc0ae44c7a845e2b2dc4e36176d95565e6b2a2c15c3eec`. Control, candidate, restart and removal phases reached readiness, saved all dimensions and exited cleanly. The initial control boot permitted dependency bootstrap; subsequent phases were network-denied.

A private, non-shipping native helper used ServerPlayer/UUID fixtures, genuine registered Brigadier player-command handlers and Fabric's entity-interaction producer. It did not insert a participant database or directly copy cure credit to simulate the mod. Native zombie conversion, merchant payments, hurt events, witness sensors and the real golem target goal supplied the comparisons. These fixtures are not authenticated clients or login events. The isolated fixture disabled empty-server pausing so its UUID-only world could tick during the command cooldown and chunk unload; authentication and loopback listeners remained unchanged.

| Observation | Actual OurDiscount/control result |
|---|---|
| Generated configuration | `registrationMode=automatic`, `players=[]`; no runtime participant file is shipped by the pack. Genuine `/ourdiscount yes` commands persisted participant choices |
| Old/offline cure and new participant | The control curer had 125 and newcomer 0. Registration/interaction with OurDiscount gave the newcomer and a later participant 125, including an offline original curer; the example offer fell from 32 to 7 at multiplier 0.2, demand 0 |
| New native cure | Interaction gave a participating newcomer 125 and price 7, versus control 0 and price 32 |
| Individual negatives | Hurting a shared-cure villager reduced the responsible player's reputation to 100 and raised price to 12; another participant retained 125. Control hurt produced -25 and price 37 |
| Ordinary trading only | 13 native paid transactions produced the trader's reputation but gave another interacting participant 0 in both control and candidate. Restocking reset uses and changed demand |
| Golem retaliation | Control targeted at -125 after one witnessed murder and -250 after two. OurDiscount produced 0/no target after one and -125/target after two. Shared curing weakens retaliation |
| Opt-out | After the actual command cooldown, `/ourdiscount hide` persisted `dont_show_again`, prevented sharing on a newly cured villager and retained existing reputation 125. The choice and refusal survived a fresh server restart |
| Chunk reload and restart | Releasing the chunk ticket made the old villager unavailable; reloading it and a fresh server process both retained the credited player's reputation 125 and price 7 |
| Removal and decoded persistence | Removing OurDiscount required no world migration. The credited player retained 125; a never-credited newcomer had 0 and price 32. The old villager's decoded vanilla gossip gained major-positive value 20 and minor-positive value 25 for each of three additional participants; its complete UUID/type/value set was identical across shared, restart and removal snapshots |

Opt-out and removal stop future copying, not previously written vanilla credit. The runtime config also retains participant choices; preserve it during updates. All owned disposable containers, volumes and networks were removed after the experiment. These observations do not establish automatic login registration, real Java/Geyser/Floodgate trading, repeated-cure caps, long-term decay or production performance. Those unexecuted surfaces must not inherit Simple's or the former CurseForge candidate's results. Source/export checks and 124 unit tests passed separately. Hosted `validate` and `native-acceptance` passed in [PR 57 workflow run 46343481792](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46343481792), attempt 1 (`pull_request`), on OurDiscount revision `2e2c87a2f8b91ec489fe6b7fc8fdc0570fb1793e`; later revisions still require their applicable checks, and human review remains required before merge. See the [current operator guide](shared-villager-discounts.md).

## Simple Shared Villager Discounts 26.3

**Historical unmerged candidate, superseded by OurDiscount.** These observations belong only to Simple and are not current-candidate acceptance.

November 29, 2026: a fresh generated world exercised the exact `PP9Ug9tp/k00rXh7t` JAR alongside the actual 26.3 pack, Fabric Loader 0.20.1 and Java 25. The validated no-JAR archive had SHA-256 `9592435b7109f1aae9e05c5b19719bb6044ffe05a9385b6e05fd98077b13b919`. All 35 runtime JARs were reused from retained artifacts and revalidated against that archive; no old world or generated mod configuration was copied. The first control boot performed normal dependency bootstrap; candidate, restart and removal phases were network-denied. Each phase reached readiness, saved all dimensions and exited cleanly.

The private non-shipping helper used native ServerPlayers, zombie conversion/cure callbacks, merchant payments and trade notifications, hurt events, visibility sensors and the actual golem target goal. Cure conversion and sensor/AI steps were accelerated through native methods. These are engine/UUID fixtures, not authenticated clients or a production economy/performance trial. The golem witness received a controlled native cure-reputation event; its visible murders and target-goal checks were native.

| Observation | Actual replacement/control result |
|---|---|
| Old cure and offline curer | Before installation the curer had 125 and newcomer 0. With Simple the newcomer gained permanent reputation 100 and paid 12 instead of 32 at multiplier 0.2, demand 0 |
| Fresh native cure | A new cure also gave the newcomer 100 and price 12; temporary cure reputation was not pooled |
| Ordinary trading only | 13 native paid transactions produced reputation 25 for the trader, but 0 for another player in both control and Simple. Restocking reset uses and changed demand |
| Individual hurt | With Simple the responsible player had 75 and price 17, while the innocent newcomer retained 100 and price 12. Control hurt produced -25 and price 37 |
| Bounded cures | Eight distinct native curers still gave a newcomer only 100; repeating a cure did not stack that benefit. A high-multiplier offer remained at the positive floor of 1 |
| Golem retaliation | Control targeted at -125 after one witnessed murder and -250 after two. Simple gave -25/no reputation target after one, then -150/target after two. Shared curing therefore still weakens reputation-based retaliation |
| Chunk reload and restart | The saved entity actually became unavailable after releasing its chunk ticket; its copied-credit offer returned on reload and on a fresh server process |
| Removal and saved credit | After removing Simple, the already-credited newcomer still had 100 and price 12; the original curer retained 125. A never-credited newcomer had 0 and price 32. Decoded vanilla gossip added that first newcomer major-positive value 20 during sharing and preserved the complete UUID/type/value set across restart and removal |

Removal stops new copying; it does not undo credits already written into vanilla saves. This accepted tradeoff needs no custom registry or mandatory migration. See the [installation, removal and provenance guide](shared-villager-discounts.md). No live world, backup, deployment or 26.2 runtime was accessed. Legitimate Java and actual Geyser/Floodgate clients remain **UNTESTED**; no credential, authentication or network policy was weakened to manufacture those results.

## Historical loot recovery

**November 24, 2026 — manual development-host experiment, not CI.** The proof ran on `jabez-Inspiron-3525` against the recovery utility in the uncommitted working tree, subsequently committed in `367ee30a462ea661c97cb52afc3353707f7d9233`; that commit was not checked out during the experiment. Later input-safety corrections have focused synthetic regressions, not a replay of this game world. The checked-in CI runs the synthetic recovery suite and normal native pack install/restart, not this two-player recovery experiment.

Retained evidence is under `/srv/projects/kanban-evidence/cobbled-horizon/broadwater-recovery-simple/builder/` on that development host. The temporary Fabric helper `RecoveryTest.java` uses real ServerPlayers, GameMode interaction and menu transfers; `build_helper.py` built that helper without modifying SlashLoot. Drivers `game_slots188.py proof` and `game_codec188.py persist` produced `slots188-proof.log` / `slots188-proof-driver.log` and `codec188-persist.log` / `codec188-persist-driver.log`. `apply188.py` and `apply188-positive.json` record the offline restoration; `final188.json` records preservation and post-claim repeat results. These are retained manual evidence/helper files, not a checked-in or CI-executed harness. The original vanilla-history logs are `history-driver.log` and `game-history.log` in the same directory.

Minecraft 26.3, Fabric 0.20.1 and exact unmodified SlashLoot 0.6.0 were exercised in an isolated full-pack native server. A naturally generated shipwreck supply chest at (-268,49,520), seed 37569, was genuinely opened and drained through ServerPlayer.gameMode.useItemOn and ChestMenu.quickMoveStack **without SlashLoot**, then cleanly saved and verified empty/tableless on restart. The offline utility subsequently restored its identified shipwreck_supply table and deterministic per-location seed.

The actual scan found five supported positions: one eligible, two already marked and two incompatible. It also reported 863 unsupported pieces and two unreadable outlying regions; those gaps were skipped, not repaired or counted as success. Apply changed exactly the eligible chest metadata; all other logical chunk content and every other world/player file remained unchanged. Repeat apply changed nothing. An actual occupied contrast at that expected position (13 synthetic diamonds) applied zero changes and preserved every world/player byte. Ordinary barrel with 19 emeralds, a separate chest with 13 diamonds and native player carrying 7 diamonds were preservation controls.

Native automated ServerPlayers with two distinct UUIDs used the normal GameMode/Fabric interaction and actual LootChestMenu slots. A received 27 supply items and transferred them out via quickMoveStack; B independently received 45 appropriate supply items after A drained the chest. Same-boot repeat visits kept A empty and B unchanged. After strict clean save/stop and restart, A remained empty and B retained all 19 occupied slots, 45 items and their serialized components, compared through ItemStack.CODEC against the actual native producer record. Persisted private state was logically identical, the player file was byte-identical, and both ordinary storage controls retained their exact items/counts. Post-claim repeat apply changed no world, player or private-state file. Pinned SlashLoot startup and generated upstream defaults passed on both final boots. This is real-engine automated gameplay, not packet/client authentication or Bedrock certification. The helper observes slots: LootChestMenu.getContainer returns the empty physical animation container, not the private slot inventory. Synthetic saved records or inserted reward items were not used to establish recovery.

Full Java/Bedrock networking, mixed-double safety, all structure families, a complete rollback trial after private claims and actual Broadwater coverage remain separate unperformed acceptance. The older manifest/metadata-only experiment below is retained as dated evidence, not the current recovery method.

## SlashLoot 26.3

Updated November 24, 2026. Pack `26.3.0.1.6` pins SlashLoot `0.6.0+mc26.3-fabric` with no config override. [PR54 workflow 45284487804](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/45284487804) passed `validate` and `native-acceptance` on `88c4b7814ae4f070a28c8d074051f970d2b27f03`, including generated defaults on first install and restart. This records completed checks on that exact candidate, not gameplay certification or CI clearance for later documentation revisions; each successor still needs its own exact-head hosted checks.

A bounded console-only experiment on the designated development host used the validated full-pack mrpack (SHA-256 `c2ae66d2f085bf5d68bde0df443f7c916acb974f5399d7d238623446b0bae752`), Minecraft 26.3, Fabric 0.20.1 and the pinned Java 25 container. It created a new synthetic world, not a copy of Broadwater. The explicit manifest had eight synthetic target rows:

- The report-only phase preserved all observed block-entity preimages. The one approved empty single chest received exactly `LootTable: minecraft:chests/simple_dungeon` and `LootTableSeed: 1234567` through the native guarded metadata command.
- Runtime guards left a chest containing seven diamonds, a verified double-chest half, a barrel outside this chest-only proof, and a conflicting existing table/seed unchanged. Separate manifest filters omitted rows labelled ambiguous, replaced and unapproved; those labels were test inputs, **not automatic ownership detection**. Every rejected row retained its observed block-entity preimage.
- Repeating the guarded command was a no-op. Complete clean saves and offline restarts preserved the proposed metadata and negative controls. Restoring the consistent pre-application world snapshot while stopped, then booting offline, restored all observed baseline preimages. This was a pre-claim world with no connected players or private claims, not a post-claim player/mod-state restore drill.
- The metadata experiment completed on a disposable world and left no running test server. No production tool, dependency, scanner or launch hook was added.

This proves only the limited metadata command, negative controls, idempotent rerun, save/restart durability and pre-claim snapshot restoration. A synthetic tableless chest is **not an actual player-opened/drained historical source**. No real unmodded Java or Bedrock client, UUID-specific loot roll, private-remainder persistence, mixed-double menu behavior, donor reconstruction, historical continuity classification or Broadwater recovery was exercised. Those remaining [personal-loot checks](acceptance-tests.md#personal-loot) and [Broadwater follow-up](slashloot-migration.md#proof-and-remaining-work) retain their actual scope. Accepted source-destruction/private-item loss is not an adoption blocker, and neither optional protection nor historical migration is required for normal adoption.

## Distribution-aware source and export checks

Source validation and public distribution are separate gates. `make validate test` checks the active exact-pin records, required text bytes/provenance and existing source/archive contracts without pretending unresolved rights are allowed. The hosted `Build and release pack` / `validate` job refresh-checks the index and runs this source/test feedback even while public clearance is unresolved. See [ownership and licensing](../README.md#ownership-and-licensing) for the authoritative channel/notice/source contract.

For current releases, `make check-release` verifies the exact asset set, checksum and archive against the plan: only the no-JAR `.mrpack` and its `.mrpack.sha256`. Hosted `native-acceptance` consumes that immutable validated archive, not a re-export or cached JARs. See [release and verification policy](version-policy.md#release-versions).

### Former binary export policy (historical only)

Real export/runtime evidence comes from the exact revision's successful hosted `validate` and `native-acceptance` jobs: native downloads validate's immutable artifact ID, verifies the exact set and selected checksum, and materializes that very `.mrpack` before provisioning, first install and restart. Its `summary.json` records `archive_sha256`; download/hash failure never re-exports a substitute. No uncleared JAR artifact/cache transfer is used. A tag with unresolved bundled obligations selects exactly the validated no-JAR `.mrpack` and `.mrpack.sha256`; release notes name its unresolved bundled mods. With clearance for conveyed JARs, the set is exactly `.mrpack`, primary CurseForge ZIP and combined `.sha256`. Both modes require native success. Neither private boot nor metadata export grants binary redistribution rights.

`scripts/distribution.py release-plan` owns the selected asset manifest. The publisher reevaluates the exact source policy/tag and runs `make check-release` against the downloaded exact nonempty set and checksum membership; full mode must pass the existing `make check-upload` before any ZIP upload, while metadata mode must pass `make check-metadata`. Invalid policy/identity/text/archive/checksum inputs fail, never downgrade. Draft publication compares that same selected manifest with the provider's complete nonempty asset set and refuses already published reruns. Production selector/Make/publisher tests use bounded synthetic provider transport for both modes and no-upload failures; these tests are not live tag acceptance. Actual tagged publication remains a separately approved operation.

The mixed hosted-reference/override regressions use project-owned synthetic bytes and exercise complete mrpack-to-folder materialization, exact configs/notices, fresh destinations, type/traversal/duplicate/private-path rejection and failed-download cleanup. They are not real third-party runtime evidence or permission. Referenced unresolved versus bundled unresolved cases exercise the real selector and publisher; wrong/missing/digest-mismatched mapping evidence stays fatal. Official CF downloads independently match the selected SHA-512 for Fabric API, the four mapped ARR projects and Forge: Explorify `698309/9509145`, Collective `342584/9394030`, Villager Names `345854/9272149`, DnT Stronghold `920416/8926271` and Forge Config API Port `547434/8938808`. Forge's official endpoint was retrieved with `curl --fail --location --max-time 45`; `sha512sum` matched the unchanged original pin `b9339c21e14beec2eae0ca215317284bcaacef72e1d1dee8b3dfbe2de0eefaa758a172446df85419b6534557c479abe972d7d21f4ec194f2d436f9ed4329cb9f` and `sha256sum` returned `95cc2bd7a943f910a54baf2f65acde301dcfb3d8aeff2c989c04c416d5a4a1cd` (609574 bytes). The native partition remains six references and 26 bundled JARs; no pin or mapping changes. Forge's matching MPL-covered source and access directions are supplied; unavailable external build-logic is a rebuild limitation, not a missing redistribution grant. The ZIP still references its already-approved official file rather than bundling it. Geyser's actual native notices/runtime exceptions and covered-source directions, and distinct Polymer 0.18.6 / Waystones 0.18.2 MIT module terms and Patbox credit, are supplied through the existing ledger and recipient notices. Only the four ARR records remain uncleared on GitHub; all are manifest references, not bundled copies. The current plan therefore selects full mode and the three-file set; require the exact-head hosted validate/native jobs for delivery evidence.

Known external full license/NOTICE/author-exception texts are content-addressed; original embedded licenses remain preserved inside unmodified hash-validated JARs. Exact source candidates and unresolved source/nested/shaded duties remain explicit. Historical published assets and historical checks below are not retroactively corrected or licensed by these source safeguards.

## First-server setup 26.3.0.1.4

This release corrects JEB 1.2.0.10 and Tasks 3.1.0 operator guidance, refreshes MSS/Hopo controls against their pinned resources, and ships a readable group-only LuckPerms policy plus an import-ready gzip generated from the same bytes. Mod/runtime pins and Moog rarity inputs are unchanged. Static policy/index/archive regressions do not prove native loading, merge semantics or effective role security. Use the exact revision's successful hosted export/native jobs for private verification, and separately cleared downloadable archives/checksums for public delivery. The published tag's native config/import/roundtrip evidence is now recorded [above](#current-263-evidence); wider gameplay, cross-play and restore acceptance remains separate, and changed source still needs its own exact-head hosted checks. Historical records below do not certify this release.

## Complete server-folder preparation

`make materialize` uses the validated Modrinth plan for the exact active downloads, then validates the complete folder against selected hashes, exact configs and deterministic notices. It refuses an existing destination and exposes no partial folder after a failed download. Use the exact revision's successful hosted mrpack/native job as runtime evidence, not synthetic fixtures alone. The public checksum covers only the `.mrpack`, not the privately prepared server folder or ZIP.

Folder preparation neither launches Minecraft nor verifies DatHost import, Java/Bedrock gameplay or restore behavior. The separate native hosted job provisions and boots that actual folder with the retained lifecycle assertions. Earlier records below retain their historical pack identities and results; they are not runtime acceptance for changed source.

## Fabric 26.3 development candidate

Date: 2026-11-10 UTC

The candidate targets Minecraft 26.3, Fabric Loader 0.20.1 and pack version `26.3.0.1.2`. The November 2 audit checked the previous 32 primary artifacts against published sizes and SHA-512 hashes and inspected required API and embedded Fabric dependency IDs. The only artifact change since that audit restores release-designated Explorify v1.6.6 (`HSfsxuTo` / `oyrAnNG8`) in place of Structory `GjOkOVW4`. Its 775401-byte JAR independently matches the published SHA-512 pin. The active composition remains 26 selected projects plus six dependencies: 31 release-designated versions and the explicitly accepted Geyser beta `2.12.1-b1281` (`MJYV1WUM`). Explorify's actual manifest requires existing Fabric API despite the empty version-API dependency list; Cristel Lib is optional for Explorify. This does not prove all version-range or runtime compatibility.

Creeper No Break `wdzLurKR` and standalone Dungeons and Taverns Stronghold Overhaul `hNKbQ85c` retain their replacement roles. Creeper's static mixin evidence targets creeper block interaction without replacing the global mob-griefing policy; entity damage/knockback still need gameplay checks. Explorify contains no Java classes, mixins or client assets and supplies genuine format-121 loot/processor compatibility overlays. Its 14 placement sets and 330 templates match the earlier 26.2 selection; packaged defaults preserve that placement intent without reinstating unverified legacy config schemas. Black Spiral stays enabled. Older NeoForge/v1.6.5 performance reports are not reproduced failures or verified fixes on this Fabric runtime; Nether generation and tick cost remain explicit acceptance items. DnT replaces vanilla stronghold generation, with an upstream first-generation-freeze warning. The [October 6, 2026 investigation in issue #1](https://github.com/vice-magus-faolan/cobbled-horizon/issues/1) records SHA-512-verified exact-archive inspection of standalone DnT 3.0.1 (`hNKbQ85c`) and no custom enchantment registry definitions. This scopes the earlier ambiguous enchantment-data claim: it does not rule out vanilla-enchanted loot or prove progression, balance or cross-play behavior. These are favorable packaging observations, not a Java/Bedrock or progression/performance pass.

The five staged pins remain excluded and unchanged; future projects remain future-only. The retained `26.2` version line is separate. All historical results below apply only to their original candidates, not this 26.3 artifact. Exact-head hosted source/index/export checks, clean boot, real Bedrock access, config migration, backup restoration and fresh-chunk worldgen tests remain required at their respective gates.

## Epic village rarity source policy

Date: 2026-11-10 UTC

Pack `26.3.0.1.2` adds only `config/cristellib/mr_epic_structuresvillagesstandaloneedition/structure_placement_config.json5` to the shipped configuration. Its sole key `epic:villages` sets spacing `80`, separation `22`, salt `50387312` and frequency `1.0`. The Epic 1.0.0 JAR and all other mod/loader pins remain unchanged. Static inspection of the pinned Cristel 3.1.13 automatic-discovery implementation supports the owning-loader-ID path and placement mechanism; this is not a runtime loading pass.

After `packwiz refresh --build`, `make validate test` passed: 26 selected projects plus six dependencies, 59 indexed pack files, and all 31 tooling tests, including the exact Epic policy/index regression. These are source and synthetic-archive checks, not real export or runtime results.

The shipped Epic grid is `40`/`11`; the tuned spacing yields 75% fewer Epic candidate-grid positions per area, not measured settlement totals, an all-structure reduction or guaranteed cross-mod separation. Village styles/weights, existing Cristel auto-config settings and Towns and Towers/Moog policies are unchanged. The source regression pins the exact path, complete policy and index membership; existing archive validation compares indexed configuration bytes with source. Exact-head hosted index freshness and both real export validators remain required. No server was started or world generated; actual loading, fresh-chunk routes, generation cost and Java/Bedrock behavior remain [runtime acceptance gates](acceptance-tests.md#world-generation). Historical results below retain their original identities and counts.

## Superseded full-stack smoke test

Date: 2026-09-10 UTC

The original 27-project test candidate was exported with packwiz, materialized with `mrpack-install v0.16.10`, and run using Temurin Java `25.0.4.1`. It included Krypton, Fast Noise, ZConfig, and ScalableLux, which are now staged outside the baseline.

This initial smoke test was run on the control host before the test-host boundary was established. That was an operational mistake. Future Minecraft server execution belongs exclusively on the designated Minecraft test host; the control host is limited to static pack validation and export.

Observed server result:

```text
Minecraft server: Done (30.553s)! For help, type "help"
Registered 199 custom block overrides.
Registered 7 custom blocks.
Started Geyser on UDP port 19132
Geyser: Done (5.346s)! Run /geyser help for help!
```

The two `Done` lines are separate readiness events: `30.553s` is the Minecraft server startup, while `5.346s` is Geyser's own initialization message.

The server then accepted `stop`, shut down Geyser and squaremap's Undertow web server, saved the Overworld, Nether, and End, and exited with status 0.

This historical result verifies the superseded full-stack candidate only. It does not prove the current conservative baseline.

## Initial 26.2 baseline export

Date: 2026-09-11 UTC

The active pack now contains 24 projects, including JEB 1.2.0.6+26.2. Local static verification completed with:

```text
make test
-> 5 tests passed

make validate
-> PASS: baseline 20 selected + 4 dependencies; staged 3 selected + 1 dependency; 5 future candidates; 51 indexed pack files

make export
python3 scripts/validate_mrpack.py dist/cobbled-horizon-0.1.0+mc26.2.mrpack --minecraft 26.2
-> PASS: 24 required server file(s); metadata and hashes are valid
```

Export SHA-256:

```text
4314cf40aa0a545392688a61e4e0f92689b94bc526321db9ab00b5511304cc94  dist/cobbled-horizon-0.1.0+mc26.2.mrpack
```

The exported JEB entry is server-required and pinned to Modrinth version `n1Jc09sK`; the checked-in JEB config is present in overrides, and the staged tree is absent. A runtime smoke test and JEB cold restore have not yet been performed on the designated Minecraft test host; complete both before treating this baseline as production-ready.

## Configuration and export validation changes

Date: 2026-09-11 UTC

The server-properties template now disables secure-profile enforcement for Bedrock chat while retaining online authentication. The backup procedure requires an initial full backup, daily full backups coordinated with host restarts, and full and differential restore drills. JEB's configured intervals remain unchanged.

`make test validate` passed with 14 tests and 51 indexed pack files. Archive regression tests cover missing and changed configs, missing and extra mods, changed pins, invalid client/server flags, duplicate archive paths, and manifest-only validation attempts.

A fresh export passed using packwiz revision `ef87d964f8cbd52b3b13ea42453ef322290e2b9e`, the revision pinned in CI. The local build used a temporary packwiz binary and download cache through the Makefile's `PACKWIZ` override. Refresh left the committed pack and index hashes unchanged.

```text
PASS: 24 required server file(s); pins and configuration overrides match source
```

All 27 configuration overrides matched the source files. Two consecutive local exports produced different archive SHA-256 values while both passed the exact-content validator; packwiz does not normalize all ZIP metadata. Treat the artifact uploaded by a specific CI run as immutable, rather than using a source-committed archive hash as a reproducibility claim.

No host configuration or scheduler was changed. Minecraft was not started. Java and Bedrock chat, backup completion across restarts, and both restore drills remain required on the designated test host.

## Village collection update

Date: 2026-09-12 UTC

Epic Structures: Villages Standalone Edition 1.0.0 is active, pinned to Modrinth version `OD6SDuW4`. Spiral Tower Villages 0.0.3 is staged at version `CDwhH6U0` and excluded from the export. CTOV is future-only, with Lithostitched dependency review recorded as an activation gate.

Both new metadata records were generated by the CI-pinned packwiz revision and set to `side = "server"` with `pin = true`. The downloaded JARs matched their published SHA-512 hashes. Their Fabric dependencies are resource-loader components supplied by the existing Fabric API, so no new library was added.

Static validation completed with:

```text
make test validate
-> 14 tests passed
-> PASS: baseline 21 selected + 4 dependencies; staged 4 selected + 1 dependency; 6 future candidates; 52 indexed pack files

make export PACKWIZ='/tmp/cobbled-horizon-village-tools/packwiz --cache /tmp/cobbled-horizon-village-cache'
-> PASS: 25 required server file(s); pins and configuration overrides match source
```

The export downloader stalled initially. All 25 pinned artifacts were then downloaded or reused from the inspection files, checked against their source SHA-512 pins, and cached with computed SHA-256, SHA-512, and SHA-1 entries. The pinned packwiz binary completed the export from that temporary cache. Archive validation confirmed all active pins and configuration overrides and excluded the staged tree.

Epic Standalone retains its packaged placement defaults. No Minecraft server was started or world generated. Clean boot, Java and Bedrock village interactions, settlement density, and generation and occupied-settlement performance remain unverified. Complete the village checks in [`acceptance-tests.md`](acceptance-tests.md) on the designated test host before deployment or final pre-generation.

## GitHub release exports

The release identity is now `26.2.0.1.0`, with Git tag `v26.2.0.1.0`. A local `make release` completed with the same pinned packwiz revision and the existing temporary download cache. Both archives carry the complete version. The `.mrpack` references 25 required server mods; the CurseForge-format ZIP bundles all 25 JARs. Each archive contains all 27 configuration files, and both validators passed. Refresh left `index.toml` unchanged.

All 27 Python tests passed, including tag mismatch, Minecraft prefix, missing server mod, changed JAR, missing or changed configuration, duplicate archive entry, and unexpected file regressions. Actionlint 1.7.12 accepted the workflow.

The publication shell step was exercised locally with a fake `gh` executable. New release creation and draft recovery completed; an upload failure prevented publication, a checksum failure prevented all GitHub calls, and an already published release was left untouched. No live GitHub release or Minecraft server test was run for this change.

## Villager behavior additions

Date: 2026-09-14 UTC

Villager Names `26.2.0-8.6` (Modrinth version `D78qWxUx`) and Villagers Tasks `1.1.3+mod` (`iagZx4K4`) are active and pinned. Villager Names resolved Collective `26.2.0-8.39` (`M75JwjyS`) as a required dependency. All three records are marked `side = "server"`.

Modrinth classifies both selected projects as required on the server and optional on the client. Villagers Tasks is a resource/data-pack JAR with no Java classes or custom client assets; its actions use vanilla entities, loot, inventories, particles, sounds, and scoreboard/functions. Villager Names assigns ordinary entity custom names; its client-side trade-screen enhancement is optional and will not be installed through this server pack. The downloaded files matched their published SHA-512 hashes.

Static validation completed with:

```text
make test
-> 27 tests passed

make validate
-> PASS: baseline 23 selected + 5 dependencies; staged 4 selected + 1 dependency; 6 future candidates; 55 indexed pack files

make export
-> PASS: 28 required server file(s); pins and configuration overrides match source
```

This is strong evidence that both mods remain server-only and use vanilla-visible behavior, but it is not a real Bedrock compatibility pass. Clean boot, villager naming/trading, each profession task, balance, occupied-village tick cost, and direct Bedrock observation through Geyser remain acceptance gates on the designated test host.

## Friends-and-family configuration baseline

Date: 2026-09-14 UTC

All 28 active project records and 27 committed configuration overrides were reviewed for ordinary-player authority, destructive administration, cross-play, mutable inputs, gameplay balance, and world-generation scope. The resulting source policy keeps PvP and the public squaremap live-player tracker by explicit operator choice, retains Villagers Tasks unchanged, and establishes one owner operator with non-operator helpers receiving explicit permissions only.

Source changes include:

- a 16-block vanilla spawn-protection radius
- JEB commands raised from permission level 2 to level 4
- Polymer no longer imports the untracked mutable `world/resources.zip`
- same-dimension waystone travel costs two XP levels, with a 30-second PvP/PvE combat lock and ten player-owned waystones per player
- global, server-owned, management, and configuration waystone capabilities reserved for the owner through the documented LuckPerms bootstrap
- the maximum signed integer cross-dimension XP cost as an effective survival-player barrier

Server-Side Waystones 1.3.2 has two material limitations that are documented rather than hidden. Its waystone limit is per owner and excludes server-owned waystones, but a player-owned waystone can be discovered by another player who physically interacts with it. The mod has no true cross-dimension disable switch, and creative players pay no XP, so the configured cost is not a hard prohibition for the owner in creative mode.

Static verification completed with:

```text
make test
-> 28 tests passed

make validate
-> PASS: baseline 23 selected + 5 dependencies; staged 4 selected + 1 dependency; 6 future candidates; 55 indexed pack files

make release
-> PASS: 28 required server file(s); pins and configuration overrides match source
-> PASS: CurseForge server ZIP metadata, bundled mod hashes, and configs match source
```

No Minecraft server was started and no DatHost, LuckPerms, map endpoint, or live world state was changed. The permission bootstrap, spawn protection, public tracker visibility, waystone behavior, new Villager Names/Collective generated configs, Villagers Tasks balance, and Java/Bedrock behavior remain runtime acceptance gates on the designated Minecraft test host.

## Moog's Ocean Structures

Date: 2026-09-15 UTC

MOS 1.1.0 (Modrinth project `ZKBkklMv`, version `4b7dG23l`) is active, pinned, and marked server-only. Its published SHA-512 matches the selected artifact. Moog's Structure Lib remains pinned at 3.2.0 and is now recorded as a dependency of both MOS and MSS.

Static artifact inspection found 12 MOS structure sets, 26 registered structures, more than 100 structure templates, and no Java class files. The content uses vanilla-visible blocks and entities through Moog's Structure Lib. This is favorable static evidence for unmodded clients, not a Java or Bedrock runtime pass.

The Moog configuration now uses a universal multiplier of `1.0`, with namespace-specific multipliers `mss = 2.0` and `mos = 3.0`. The MSS effective placement policy is unchanged. For MOS, the ten broadly ocean-eligible candidate grids total approximately 1.03 candidates per square kilometre, or one candidate cell per approximately 0.97 square kilometres, with a Poisson-style median-nearest estimate of approximately 462 blocks. These are placement candidates rather than guaranteed structures; biome and terrain checks can reduce observed generation.

Static verification completed with:

```text
make test
-> 29 tests passed

make validate
-> PASS: baseline 24 selected + 5 dependencies; staged 4 selected + 1 dependency; 6 future candidates; 56 indexed pack files

make release
-> PASS: 29 required server file(s); pins and configuration overrides match source
-> PASS: CurseForge server ZIP metadata, bundled mod hashes, and configs match source
```

No Minecraft server was started and no world or DatHost state was changed. Clean boot, fresh-chunk ocean generation, loot and encounter balance, overlap with vanilla and Towns and Towers structures, unmodded Java interaction, and direct Bedrock observation remain acceptance gates on the designated Minecraft test host.

## Naturally Trimmed and Crops Love Rain

Date: 2026-09-16 UTC

Naturally Trimmed 3.5.0 (Modrinth project `hHVaPgFK`, version `vnFt7Fhi`) and Crops Love Rain 3.2.1 (project `cRci7UZp`, version `YzNJMQVQ`) are active, pinned, and marked server-only. Forge Config API Port 26.2.1 (project `ohNO6lps`, version `rSd3GiG8`) is included as Crops Love Rain's required dependency. All three published SHA-512 hashes match the selected artifacts.

Naturally Trimmed is constrained to vanilla trim materials and patterns. Its policy gives 75% of eligible mobs no trims, then applies a 35% chance per equipped piece; generated loot uses 15%, and level-three-or-higher trades use 10%. Static artifact inspection found no template items, recipes, extraction behavior, or custom networking. This is favorable evidence for unmodded clients, not a Java or Bedrock rendering pass.

Crops Love Rain uses per-plant chance denominators: 10 for ordinary crops and cocoa, 15 for saplings, sugar cane, sweet berries, melons, and pumpkins, and 0 for bamboo. Regular growth remains enabled. Static artifact inspection found no custom blocks, items, or networking. The exact artifact checks global rain for bamboo rather than direct plant exposure, which is why bamboo's extra-growth path is disabled.

Static verification completed with:

```text
make test
-> 29 tests passed

make validate
-> PASS: baseline 26 selected + 6 dependencies; staged 4 selected + 1 dependency; 6 future candidates; 61 indexed pack files

make release
-> PASS: 32 required server file(s); pins and configuration overrides match source
-> PASS: CurseForge server ZIP metadata, bundled mod hashes, and configs match source
```

No Minecraft server was started and no world or DatHost state was changed. Clean boot, unmodded Java login, direct Bedrock trim rendering and crop interaction, exposed-versus-covered rain growth, observed trim frequencies, and storm-time farm tick cost remain acceptance gates on the designated Minecraft test host.
