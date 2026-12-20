# Version and update policy

## Release versions

`pack.toml` is the source of truth for release versions and artifact names. Its `version` is `<Minecraft version>.<pack major>.<pack minor>.<pack patch>`, currently `26.3.0.1.9`. Git tags add a leading `v`, giving `v26.3.0.1.9`. The Minecraft prefix must match `versions.minecraft` exactly. The exported mrpack retains the complete pack version; a private server ZIP carries it in its filename. This numeric candidate identity does not establish runtime readiness or authorize a release.

For a pack-only patch, increment the final component and retain the Minecraft prefix. If Minecraft gains another version component, keep the complete prefix, for example `26.3.1.0.1.0` for Minecraft 26.3.1 and pack revision 0.1.0. Release tags currently accept numeric versions only, without prerelease suffixes.

A valid matching tag always publishes exactly the validated no-JAR `.mrpack` and `.mrpack.sha256`. Release notes explain its original-host downloads, configs and notices. The selector owns one manifest for build/upload/draft comparison; the publisher independently reevaluates records and validates the exact nonempty set, checksum and archive through `make check-release`. Invalid records, stale identities, missing/corrupt texts or failed archive/checksum checks are fatal. Native success, draft-first exact-set checks and refusal to replace a published release remain required. Drafts with unexpected assets remain unpublished without automatic deletion. Existing published assets remain historical records. See the [release instructions](../README.md#github-releases) and [distribution obligations](../README.md#ownership-and-licensing). Publication to Modrinth or CurseForge is not configured.

## Version branches

`26.2` retains the original Minecraft 26.2 line. `26.3` is the default version line for the pack; see the [deployment report](verification.md#current-deployment). Later changes still require review and verification. Topic pull requests target their intended version branch. Backport a shared fix deliberately in a separate reviewed change; never synchronize the lines wholesale or replace retained 26.2 pins with 26.3 artifacts. The former `main` and `upgrade/minecraft-26.3` branch names are historical, not operational targets.

The existing `Build and release pack` workflow, job `validate`, runs for pull requests and pushes to either version branch, not duplicate topic pushes. Pins, validators and export infrastructure share a broad contract, so these PRs use the full unit suite. Source/schema/tests/index checks and validated no-JAR metadata remain usable while binary rights are unresolved. The `native-acceptance` job downloads validate's immutable artifact ID, checks its selected checksum/set and materializes that very `.mrpack` into a fresh validated folder before boot/restart, without an uncleared JAR artifact/cache bridge. Its consumed archive hash is recorded; download/hash failures never cause re-export. The public pipeline never uploads mod binaries; tagged releases require native success. A source-only green job is not real export or runtime evidence.

## Exact pins

`collection.toml` records why each active baseline project exists. Add deliberately chosen projects under `[[selected]]`; add required libraries under `[[resolved-dependency]]` with their `required-by` parent. Resolve requirements from the actual artifact as well as catalog metadata: OurDiscount's catalog dependency list is empty, but its JAR requires Fabric Language Kotlin. The validation gate requires the union of those sections to match `mods/*.pw.toml` exactly.

`candidates.toml` records staged and future projects. Staged projects retain pinned metadata under `staged/mods/`, which packwiz excludes from normal exports. Promotion requires moving both intent and metadata into the baseline in one reviewed change, with an exact distribution record. Resolve channel, notice and covered-source duties before binary transfer/publication; metadata and ephemeral verification do not clear them.

Every `mods/*.pw.toml` entry must contain:

- `side = "server"` and `pin = true`
- an exact Modrinth project and version identity: `update.modrinth.mod-id` / `version`
- an HTTPS original-host download URL and a SHA-512 hash

Modrinth collection and permission keys remain authoritative. Existing supplemental CurseForge updater records and export-ledger evidence are preserved; they are not native CurseForge-source support or platform-listing clearance.

`distribution/permissions.toml` binds the complete metafile digest and exact project/version/SHA-512 identity. Source and archive validation retain their exact URL, hash, side and notice checks. No-JAR exports retain original-host Modrinth references; they do not grant binary redistribution or platform-listing permission. Unresolved rights stay unresolved.

The Minecraft and Fabric Loader versions are pinned in `pack.toml`. Do not broaden acceptable game versions to force a 26.2 JAR onto 26.3.

The current development candidate uses Fabric Loader `0.20.1` and 36 exact Fabric 26.3 project versions. The sole explicit prerelease exception is Geyser-Fabric `2.12.2-b1344`, project `wKkoqHrH`, version `9tsiO6B9` (beta), for Bedrock 26.70 and 26.71. The other 35 versions are release-designated. This is not a global prerelease policy: `--release-only` must still reject beta/alpha records, and other prerelease-only candidates remain inactive. Primary metadata and verified artifact hashes do not establish server boot, gameplay or cross-play success.

Staged pins retain historical bytes, including 26.2 builds; they are excluded from active exports and are not certified for 26.3. Promotion requires selecting and verifying exact target-compatible versions as well as passing the existing activation gates. Future projects remain identity/gate entries only.

## Update procedure

1. Create a short-lived update branch from the intended version line and target that line in the pull request.
2. Update `collection.toml` when selection intent or dependency relationships change.
3. Select exact new version IDs; do not use an unreviewed floating update on `26.2` or `26.3`.
4. Review changelogs, dependencies, environment metadata, and licenses. Update the exact permission/evidence/text/source records, preserving unknown obligations rather than marking them allowed to obtain a build.
5. Run `packwiz refresh --build`.
6. Run useful development checks (`make validate`, `make test`); commit the coherent source and obtain independent exact-commit source review. Publish the reviewed topic PR and require its exact-head hosted `validate` and `native-acceptance` jobs, including real all-pin exports, native install/restart and validated no-JAR metadata artifacts. Run `make release` / `make check-release` for the exact public mrpack/checksum contract. Source-only success and private boot are not binary redistribution permission.
7. Record designated-host runtime results against a disposable world copy, distinguishing the hosted assertions already exercised from outstanding real-client, networking, gameplay and restore checks. Source approval and hosted static checks do not supply that missing evidence; see the [deployment report](verification.md#current-deployment).
8. Only with separate publication authorization, push a new matching release tag. The public set is always the no-JAR mrpack and its checksum; binary redistribution obligations do not change that set. Retain the selected published assets and checksums as the release record. Back up production before any separately authorized deployment.
9. For a future installation or update, complete the applicable deployment preflight, verify the result, and retain the previous known-good pack and matching world snapshot for rollback. Outstanding checks on the existing deployment are not retroactive deployment conditions.

## Current 26.3 deployment and outstanding evidence

Pack `26.3.0.1.9` changes the Geyser pin to `2.12.2-b1344` and states the upstream default `bedrock.signaling.mode: builtin` explicitly in the checked-in Geyser config. `hybrid` is a documented, reversible opt-in for one existing host, never the shipped value. Minecraft, Fabric Loader, Java requirements, Floodgate `2.2.7-b69`, all other mod pins and the rest of the configuration are unchanged. See the [exact-build evidence and limits](verification.md#bedrock-2670-hotfix). No 26.2 backport is planned.

Pack `26.3.0.1.8` changes only the Geyser runtime pin. Minecraft, Fabric Loader, Java requirements, Floodgate `2.2.7-b69`, all other mod pins and the checked-in configuration remain unchanged. See the [exact-build evidence and remaining checks](verification.md#bedrock-2670-hotfix). Earlier runs do not certify this candidate and earlier binary clearance does not transfer. No 26.2 backport is planned.

Pack `26.3.0.1.7` introduced server-only [OurDiscount](shared-villager-discounts.md), exact Modrinth `NkCzh5Pg/gMWXzRMr`, with Fabric Language Kotlin `Ha28R6CL/SKW1BTL3`. It replaced the unmerged Simple candidate, not an installed mod. See the [dated native assessment and limits](verification.md#ourdiscount-263). [PR 57 workflow run 46343481792](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46343481792), attempt 1 (`pull_request`), passed hosted `validate` and `native-acceptance` on OurDiscount revision `2e2c87a2f8b91ec489fe6b7fc8fdc0570fb1793e`. [Run 46318545663](https://github.com/vice-magus-faolan/cobbled-horizon/actions/runs/46318545663) passed on `5f5971a3cf7c80ff9a81647aed1527c7391ac979`, the historical Simple revision, not OurDiscount. Each later PR revision still requires its applicable checks and human review before merge.

Pack `26.3.0.1.6` adds exact server-only SlashLoot 0.6.0 using upstream defaults, without a pack config override: once-per-player pending-table loot, pots and orphan-record cleanup enabled, unknown containers disabled. Existing mod/runtime pins, worldgen, permissions, storage controls and 26.2 are unchanged. The [supported historical recovery utility and generated-world proof](verification.md#historical-loot-recovery) are delivered. Actual Broadwater coverage and cutover remain unperformed, and real Java/Bedrock certification is not delivered. The remaining [storage, real-client, restart and basic rollback checks](slashloot.md#evidence-and-remaining-gates) still apply; the limited generated-world proof does not certify them.

Pack `26.3.0.1.5` adds stable server-only Mc2Discord 4.4.0 and an inert example for one-way advancement, death, join and leave posts, with private runtime configuration excluded from source and archives. Existing pins, worldgen, permission policy and 26.2 remain unchanged. See the [private activation guide](discord-journal.md); real pinned-artifact no-token hosted boots and later approved live event delivery are distinct gates.

Pack `26.3.0.1.4` corrects JEB/Tasks operator guidance, refreshes pinned MSS/Hopo schemas and packages a one-time group-only LuckPerms seed with an import-ready gzip. All mod/runtime pins, Moog rarity inputs and the separate 26.2 line are unchanged. Its published tag passed hosted archive and bounded native install/restart/config/import assertions. See the [deployment report](verification.md#current-deployment) and [dated verification record](verification.md#current-263-evidence) for exact source/run and outstanding designated-host checks. Neither evidence class certifies later changed source or untested behavior.

Pack `26.3.0.1.3` adds the standalone server archive without changing mod pins, runtime versions or configuration. Pack `26.3.0.1.2` introduced Epic's placement policy through the existing Cristel auto-config mechanism: `epic:villages` uses spacing `80`, separation `22`, salt `50387312` and frequency `1.0`. All mod/loader pins and other structure tuning remain unchanged. The 75% reduction is in Epic candidate-grid positions per area, not measured settlements. Actual config loading, fixed-seed fresh-chunk density/proximity, generation cost and Java/Bedrock interaction remain outstanding checks and are required before pre-generation; existing chunks are not retroactively changed. See [configuration rationale](configuration.md#structure-generation).

Use:

```bash
python3 scripts/check_target_readiness.py --minecraft 26.3
```

A successful lookup is necessary but not sufficient for an update. Use the [provider-neutral deployment preflight](deployment.md#preflight) for subsequent installations or changes; a provider advertisement or deployment report does not verify account allocations. Hosted clean boot does not replace designated-host Java/Bedrock testing, world-generation inspection or full/differential backup restoration. No new server launch, world mutation or migration is implied by this policy. Those checks are still outstanding for the 26.3 pack.

Real-client Geyser/Floodgate checks remain outstanding evidence for Bedrock support despite the accepted beta pin. JEB full and differential restore drills and exact-pin scheduling checks across restarts also remain outstanding. Creeper No Break must preserve entity damage/knockback and unrelated mob-griefing behavior. Explorify v1.6.6 restores the original project selection in place of interim Structory without adding Formations. Use its packaged placement defaults, review generated schemas rather than transplanting legacy Explorify configs, and explicitly measure Nether Black Spiral generation/performance with the structure enabled. Standalone DnT replaces retired Lite, not the broad DnT collection. Its exact 3.0.1 archive has [historical static evidence of no custom enchantment registry definitions](configuration.md#structure-generation), not a runtime pass; verify Eyes of Ender, stronghold portals, progression, vanilla-enchanted loot and first-generation stalls without transplanting the retired Lite override. Structures require fresh chunks, density/performance and cross-play checks before pre-generation. Krypton, Fast Noise, ScalableLux and Spiral Tower Villages remain staged; future-only projects are not part of this pack.
