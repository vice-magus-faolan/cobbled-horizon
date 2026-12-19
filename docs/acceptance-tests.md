# Acceptance tests

Run these against a disposable world to establish the outstanding assurance for the 26.3 pack and again after every mod or loader update.

Published `v26.3.0.1.4` passed the bounded hosted native assertions described below; see the separate [deployment report](verification.md#current-deployment). Neither establishes real-client, host-network, gameplay/worldgen/performance or full/differential restore acceptance. See the [dated evidence](verification.md#current-263-evidence). The unchecked lists remain designated-host acceptance, not a claim that the overlapping CI assertions have never run; historical 26.2 results do not certify this version.

All Minecraft server startup, world-generation, and gameplay tests must run on the designated, adequately resourced Minecraft test host. A control/orchestration machine may perform static validation and export only.

## Automated gates

Local checks use the [repository prerequisites](../README.md#prerequisites), including `python3 -m pip install -r scripts/requirements-recovery.txt`.

```bash
make test
make validate
make export check-metadata
```

`make release` always selects exactly the validated no-JAR `.mrpack` and its
`.mrpack.sha256`, regardless of unresolved binary redistribution obligations.
Tagged releases require successful hosted native acceptance.

The hosted `native-acceptance` job downloads the immutable artifact ID produced by
`validate`, revalidates those exact two files and the mrpack checksum, then
materializes that very `.mrpack` into a fresh
complete server folder. Download/hash failures are fatal, never a reason to re-export.
`summary.json` records the consumed `archive_sha256`. It does not rebuild or
substitute mods. In one disposable non-root Java 25 container
at a time (4 GB heap, no published ports), the first boot permits public dependency
bootstrap and the second runs offline. It checks Minecraft readiness, MSS/Hopo and
Moog policy, the pinned SlashLoot entrypoint and generated upstream-default config
without load errors, fresh group creation, native import/repeat/conflict/roundtrip preservation,
effective synthetic-account permissions, no startup reapplication, and completed
all-dimension saves with zero exits. Bounded logs and `summary.json` are Actions artifacts.

## Server lifecycle

- [ ] Rehearse the stopped-server [deployment reconciliation](deployment.md#upload) on a disposable copy with a verified pack/config/world rollback backup. The active mods set matches the verified payload of projects selected in `collection.toml`, including Explorify v1.6.6 but no Structory or superseded JARs. Remove the retired Lite config and set aside the two named legacy Explorify configs pending generated-schema review; preserve host settings, secrets, Floodgate key, unrelated files and rollback copies.
- [ ] Clean server reaches `Done` with no missing dependency or wrong-version error.
- [ ] A second boot succeeds using the generated world and configs.
- [ ] `stop` exits cleanly and saves all dimensions.
- [ ] No private key, refresh token, player database, world, or log enters Git.
- [ ] PvP remains enabled outside spawn, while an ordinary non-operator cannot normally break or place blocks inside the 16-block spawn-protection radius. Do not treat vanilla spawn protection as comprehensive land or mechanism protection.

## Clients and cross-play

- [ ] Unmodded Java 26.3 client joins successfully.
- [ ] Geyser-Fabric `2.12.2-b1344` config migration, actual listeners and advertised addresses match the verified host allocations and [network arrangement](deployment.md#geyser-networking). After every start, record Geyser readiness and the signaling lines before testing a client. Retain the existing authentication/privacy policy.
- [ ] A real Bedrock 26.70 or 26.71 PC or phone client joins directly and reconnects through that arrangement. Protocol registration or successful UDP binding alone is not a pass.
- [ ] A console running the same Bedrock version joins and reconnects through the installed console helper. Record this separately: a direct join does not verify the helper path.
- [ ] For a Nintendo Switch "Door" failure, record the exact error and subcode (for example `InitialConnection-115`), transport (`NetherNet:2259`), client version and `WorldName`, and the failing stage: (1) Add Friend `BCMain` and join its game to reach the BedrockConnect menu, or (2) transfer from that menu to this server. For stage 2, enter a trusted hostname and its port (during an approved hybrid trial, the issued Warden address), not a numeric IP. Compare a direct PC or phone join on the same version at the same time. "Door" alone is not a diagnosis, and an upgrade alone is not assumed to fix it.
- [ ] Floodgate player reconnects with the same identity and inventory on each route that passed above.
- [ ] `online-mode=true` and `enforce-secure-profile=false` are applied on the host; both Java and Bedrock players can send and receive chat.
- [ ] Java and Bedrock chat, inventory, doors, boats, and combat behave acceptably.

## Quality of life

- [ ] Ordinary players can place waystones but cannot create global, team, or server-owned waystones or use `/sswaystones` administration.
- [ ] The owner can create a server-owned waystone; it is visible and usable from both Java and Bedrock and ordinary players cannot break it.
- [ ] Same-dimension travel costs two XP levels on both clients.
- [ ] Player and mob attacks both prevent opening a waystone for 30 seconds.
- [ ] Each player can create ten player-owned waystones; an eleventh is rejected, while server-owned waystones do not consume that allowance.
- [ ] A player-owned waystone is initially known only to its owner, but another player can discover it by physically interacting with it. Record this as a limitation rather than claiming strict privacy.
- [ ] A survival player cannot pay the configured `2147483647`-level cross-dimension cost. Confirm that creative owner bypass still exists and do not describe this as a hard mod-level disable.
- [ ] Java and Bedrock players can see, open, and completely recover a grave.
- [ ] Grave XP recovery and real-time expiry match policy.
- [ ] Creeper No Break prevents creeper terrain destruction while preserving entity damage and knockback. Contrast a non-creeper explosion and unrelated mob-griefing behavior; do not disable the global gamerule to manufacture a pass.
- [ ] Java and Bedrock players see persistent villager names and can trade normally; profession text may differ because the client-side enhancement is optional.
- [ ] Rehearse the pinned [Tasks controls](configuration.md#villagers-tasks-310): inspect a profession, disable just it, observe no future actions on already loaded existing villagers, restore its recorded value and observe actions resume. Test farmer breeding and butcher culling with eligible animals; player-context status works without granting helper OP.
- [ ] Each Villagers Tasks profession action uses only vanilla-visible entities, items, particles, inventories, and sounds on both Java and Bedrock clients.
- [ ] Villagers Tasks culling, breeding, healing, resource generation, fishing, and shearing rates are acceptable for balance and occupied-village tick cost.
- [ ] On unmodded Java and Bedrock clients, vanilla trim materials and patterns render correctly on representative naturally equipped mobs, generated loot, and level-three-or-higher trade equipment.
- [ ] Naturally Trimmed does not create or duplicate smithing templates, and observed mob, loot, and trade frequencies remain uncommon enough to preserve discovery.
- [ ] During rain, directly exposed crops receive occasional extra growth while covered crops do not; normal growth remains unchanged when weather is clear.
- [ ] Bamboo receives no extra rain growth, and the tuned crop, sapling, sugar cane, berry, melon, and pumpkin rates feel useful without trivializing farming.
- [ ] Java and Bedrock players interact normally with every affected crop, and a large loaded farm shows acceptable storm-time tick cost in spark.

## OurDiscount shared curing

Use the [dated OurDiscount assessment](verification.md#ourdiscount-263), not either retired candidate's results. Retain the [participant-state, saved-credit and golem limitations](shared-villager-discounts.md#behavior-and-limits) in the operator decision. The pack leaves generated automatic registration intact and does not ship a participant database; no 26.2 work is planned.

- [ ] A legitimate unmodified Java client joins under normal authentication, receives automatic participation and completes a shared cure-discount trade without a client mod. Verify `/ourdiscount yes`, `no` and `hide` on the real player route, including reconnect behavior and retained prior credit.
- [ ] An actual Bedrock client connects through the approved Geyser/Floodgate route, reconnects with its mapped identity and completes the same cure-discount trade. Native UUID registration is not this client test.

## Personal loot

These checks are outstanding, not implied by a clean hosted boot. Use the exact pinned [SlashLoot policy](slashloot.md) on a separately authorized disposable world. Do not use a live world or its backups for this feature trial. The [source-traced mixed-double limitation](slashloot.md#mixed-double-chests-unresolved-preservation-gate) is unresolved: the preservation rows below are required observations, not evidence of a pass or claims of current behavior. Live activation remains blocked until the preservation trial passes; record failure for an operator decision.

- [ ] Two distinct Java/Floodgate UUIDs receive independent persistent copies of one supported pending-table source. Repeat visits by either account reopen the same copy without renewal; reconnect preserves identity.
- [ ] Leave distinctive component-bearing stacks in each copy, restart cleanly and verify counts/components and the remainder for each player. Exercise unmodded Java and a real Bedrock client, not just Geyser startup.
- [ ] Compare newly generated pending tables with previously generated unopened sources. For standalone controls, require previously opened empty/partial containers, ordinary player storage and player replacements without tables to retain their physical contents and normal access; no historical recovery occurs. Assess mixed pairs separately below.
- [ ] Exercise single/trapped chests, double chests with two eligible halves, barrels, shulkers and lootable vehicles, including structures from the active pack. Unknown custom containers stay vanilla; eligible decorated pots give each UUID one roll without breaking in survival, as enabled upstream.
- [ ] Mixed-double preservation trial: join an eligible unopened half to a tableless player-storage half, then separately to a previously partially looted half. Retain preimages with distinctive item counts/components in the tableless physical inventory. Open from BOTH halves with each test UUID; record which physical or private inventory is exposed, whether the menu stays valid, and whether deposited/remainder items remain accessible. Compare physical item/component/count data against the preimages, preserving unchanged physical inventory bytes where no physical edit was requested; do not require whole-world byte identity. Stop cleanly, restart, repeat both opening directions and verify physical remainders and each private copy. Record menu closure, hidden remainders or other interference as a failure, not a successful no-table exclusion. Do not clear tables or move items to manufacture a pass. This trial is not yet executed and is a live-activation gate.
- [ ] Check hopper/comparator/trapped-chest behavior, simultaneous opens, break/explosion/piston/removal paths and storage placed near or instead of sources. Never treat an empty inventory or structure coordinate as ownership evidence.
- [ ] With non-empty private copies, remove a source marker, replace a source and destroy a vehicle. Observe the upstream break/entity/background cleanup lifecycle, including the next-tick break confirmation, separate loaded-position prune, deletion of orphaned private copies and skipped unloaded chunks. Record accepted private-item loss honestly, including a player destroying other players’ deposited valuables; require physical player-storage contents and normal access to remain unaffected, including the mixed-double controls above. This requirement is not a claimed pass.
- [ ] Rehearse a basic stopped-instance rollback into a separate disposable instance: restore matching world/dimensions, player inventories/identities, SlashLoot data, mods and configs from one consistent backup. Verify source metadata, private remainders/components and player inventories after restart, without duplicate rewards. A pre-claim metadata-only proof does not satisfy this post-claim/player rollback check.
- [ ] Verify helpers and ordinary accounts cannot access game-master administration. Do not run destructive forget/prune/import operations on real data as a trial. Disable/removal may strand private copies and expose a new shared roll; do not promise lossless uninstall.

Source destruction/cleanup loss of private remainders and deposited valuables, including other players’ copies, is an **accepted limitation**, not a preservation-pass requirement. Observe and disclose it; do not require an all-player exporter to accept ordinary adoption. An expressly item-preserving export/removal operation would need separate evidence. Optional selective protection and the [one-time Broadwater migration](slashloot-migration.md) are not normal-adoption gates.

## World generation

Use disposable seeds and `/locate structure` where available.

- [ ] Inspect several Towns and Towers structures.
- [ ] Verify Cristel loads `config/cristellib/mr_epic_structuresvillagesstandaloneedition/structure_placement_config.json5` without discovery/schema errors and applies only `epic:villages`: spacing `80`, separation `22`, salt `50387312`, frequency `1.0`. Confirm existing auto-config, Towns and Towers and Moog policies remain intact.
- [ ] Within Minecraft 26.3, compare fixed-seed fresh-chunk routes with Epic's shipped `40`/`11` baseline and tuned `80`/`22` policy; record Epic counts, nearby settlements, terrain fit and generation cost. The 75% reduction concerns Epic candidate-grid positions per area, not guaranteed settlement counts or cross-mod separation. Existing chunks must remain unchanged.
- [ ] Locate Epic Standalone's plains, taiga, snowy, desert, and savanna villages in newly generated chunks; inspect terrain joins and villager access to beds and workstations.
- [ ] Confirm vanilla villages and Towns and Towers settlements still generate alongside Epic towns; inspect settlement density, overlap, and loot progression.
- [ ] Test trading, containers, and village traversal with unmodded Java and Bedrock clients in Epic towns.
- [ ] Compare chunk-generation cost and occupied-settlement tick time against the baseline without Epic Standalone using the same seed and test area.
- [ ] Inspect several Explorify structures in fresh chunks on Java and Bedrock; check terrain joins, loot, density and overlap with the other selected packs. Review generated configs against packaged defaults and the retained 26.2 placement intent without transplanting unverified legacy schemas.
- [ ] Locate and generate Explorify's Nether Black Spiral on a disposable world; measure generation stalls and tick cost alongside other Nether structures before pre-generation. Keep it enabled during acceptance; older upstream reports are neither a current-runtime failure nor a verified fix.
- [ ] MSS and Hopo configs load without missing-set recovery or new `-had-error` files. MSS retains 28 placement sets, all 35 structures/eight tree variants and nine packaged `0.6` frequencies; Hopo retains poplar and sulfur members under the correct set. Native/generated values match the shipped controls; Moog namespace migration retains MSS `0.25` and MOS `0.111111`, independent of placement-level frequencies.
- [ ] Inspect Hopo mineshafts at different depths.
- [ ] Locate and enter standalone DnT 3.0.1 (`hNKbQ85c`) strongholds; verify Eyes of Ender/locate behavior, functional portal access, surface rooms, trades, loot (including vanilla-enchanted items) and progression on Java and Bedrock. The [historical static absence of custom enchantment registry definitions](configuration.md#structure-generation) does not satisfy these checks. Measure first-generation stalls and generation cost before pre-generation; do not assume Lite's balance or config applies.
- [ ] Inspect several Moog floating structures and confirm rarity feels intentional.
- [ ] Locate several MOS structures in newly generated ordinary, deep, warm, and cold ocean chunks; include seafloor ruins and surface ships or rafts.
- [ ] On both unmodded Java and Bedrock, inspect MOS blocks and entities, open every encountered container type, and verify loot and hostile encounters remain usable and balanced.
- [ ] Sail through a repeatable test route and confirm `mos = 3.0` produces worthwhile discoveries without crowding vanilla shipwrecks, Towns and Towers fleets, or the horizon.
- [ ] If ScalableLux is promoted, generate chunks under load and inspect lighting and relighting behavior.
- [ ] If Spiral Tower Villages is promoted, inspect proximity to Epic towns, reward frequency, books, and hidden redstone mechanisms with Alternate Current on both clients.

Do not run final Chunky pre-generation until this section passes and the seed is accepted.

## Operations

- [ ] spark profile captures idle and active baselines.
- [ ] squaremap renders only the Overworld and uses the assigned HTTP endpoint; its public tracker visibly reports player position, health, and armor as intentionally configured.
- [ ] Rehearse the native [one-time group import](permissions.md#one-time-group-import) from the supplied gzip using file access and console only. Native export/readback shows only the intended policy changes; unrelated group/user data, memberships, custom/contextual nodes and backend remain preserved. Contrast a pre-existing conflicting node, repeat the import deliberately and record actual merge behavior; there is no startup reapplication. Keep synthetic identities/private exports out of the pack.
- [ ] LuckPerms contains the intended default, helper, and owner groups; only the owner is present in `ops.json`.
- [ ] Ordinary and helper accounts cannot run `/sswaystones`, Chunky operations, creative-mode commands, or JEB commands.
- [ ] The owner can run the required administrative commands without a wildcard LuckPerms grant.
- [ ] Confirm the pinned JEB legacy flags migrate only when `automaticSchedule` is absent, not as a master disable for the shipped schedule. Console `jeb list` lists archives separately from schedule status; verify successful completion and recovery independently.
- [ ] `/jeb next` reports the 24-hour full and three-hour differential intervals.
- [ ] Startup and config reload reset the timers as expected; the host's full-backup procedure still completes across scheduled restarts.
- [ ] The initial full backup completes and is recorded before players are admitted.
- [ ] The daily full-backup operation has an assigned schedule, responsible operator, completion check, and failure notification.
- [ ] Scheduled restarts wait for full-backup completion; failed or overdue backups produce an alert.
- [ ] JEB creates a named full backup and a later differential backup without save errors.
- [ ] JEB backup and restore commands require permission level 4 and are available only to the owner operator or authenticated server console.
- [ ] JEB skips inactive intervals when no player has been online.
- [ ] Retention never exceeds 6,144 MB and a low-space preflight fails without filling the filesystem.
- [ ] The named full backup is cold-restored into a separate disposable instance using the exact pack commit.
- [ ] A differential backup is restored with its base full archive into a fresh disposable instance; changes made after the full backup are present.
- [ ] Java and Bedrock login, representative chunks, inventory, and a clean shutdown pass after restoration.
- [ ] The restore result is recorded in `docs/verification.md`; archive creation alone is not a pass.
- [ ] The selected host's independent daily backup layer is enabled; schedule, responsible operator, retention, quota accounting, world/config/key scope and off-host access are confirmed, and restoration is tested. Advertised provider backups do not substitute for either JEB restore drill. Resolve the [outstanding provider questions](providers/dathost.md) against the actual DatHost account.

Ledger is not a launch test because it is not active. If it is later promoted, add tests for database loss/latency, bounded queue shutdown, purge, inspect, rollback, permissions, and database-aware restoration before deployment.
