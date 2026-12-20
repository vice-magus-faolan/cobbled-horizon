# Deployment

These requirements apply to any selected host. Build and test a materialized server tree before upload; do not assume a provider imports packwiz or `.mrpack` files. Provider-specific offerings and account-verification questions belong in the [DatHost profile](providers/dathost.md), not in the pack configuration. See the [deployment report](verification.md#current-deployment). DatHost labels in `server.properties.example` and `squaremap/config.yml` are not verified allocations; apply the selected host's actual settings while preserving the security policy.

## Preflight

See the [deployment report](verification.md#current-deployment) and the [verification record](verification.md#current-263-evidence) for hosted native install/restart, selected config/permission-import evidence and outstanding checks. For subsequent installations or changes, use the preflight below and preserve the 26.2 pack and its world snapshot as a separate rollback line. Private installation on the owner's own server does not require a public redistribution-clearance record. Sharing or public distribution still requires the applicable exact-pin [distribution and source-delivery obligations](../README.md#ownership-and-licensing); archive integrity alone does not authorize sharing.

- Confirm Java 25 and Fabric 0.20.1 for Minecraft 26.3, or an equivalent supported installation path for those pinned versions.
- Confirm a suitable Geyser UDP allocation and signaling arrangement, including the [signaling checks before the first start](#before-the-first-start), as described in [Geyser networking](#geyser-networking); UDP alone is insufficient for this build.
- Confirm an HTTP port or proxy arrangement for squaremap.
- Verify the actual filesystem quota, backup retention/restore scope and quota accounting. Keep an independent daily host/provider backup layer enabled; JEB does not replace it. See [storage and recovery](storage-and-recovery.md).
- Confirm at least 8,192 MB remains free after the world, squaremap tiles, logs, and current JEB backups are present, with additional headroom for temporary backup work. Do not infer capacity from an advertised plan.
- Verify authenticated file upload, server console and stop/start access, permission bootstrap, secret storage and a usable rollback/restore route before changing the installation.
- Before enabling SlashLoot on an existing world, complete the [ordinary and mixed-double storage, real Java and Bedrock, private-inventory restart and basic rollback checks](acceptance-tests.md#personal-loot). Generated loot containers can lose all players’ private items on source destruction/cleanup; this accepted lifecycle limitation is not an additional deployment hold. No all-player escrow or lossless-uninstall gate or historical migration is required for normal adoption. Reconcile an existing host-owned SlashLoot config deliberately; this pack ships no override.
- Disable automatic mod/server-version updates.
- Establish the [full-backup procedure across restarts](storage-and-recovery.md#create-full-backups-across-restarts) before enabling unattended restarts.
- Take a host-level backup before replacing an existing installation.

## Geyser networking

Geyser-Fabric `2.12.2-b1344` registers the [Bedrock 26.70 and 26.71 protocol (2259)](verification.md#bedrock-2670-hotfix) for this pack. Floodgate remains at `2.2.7-b69`. During an authorized stopped-server update, replace the superseded Geyser JAR in the active `mods/` set rather than leaving both versions installed. Preserve the existing Floodgate key, configuration, the `config/Geyser-Fabric/nethernet/` folder and rollback copies as described in [Upload](#upload). The upgrade alone is not expected to fix a console join failure; diagnose one with the [cross-play checks](acceptance-tests.md#clients-and-cross-play).

### Built-in signaling (shipped)

The checked-in `config/Geyser-Fabric/config.yml` sets `bedrock.signaling.mode: builtin` explicitly, the [exact build's default](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/configuration/GeyserConfig.java). A common install, CI and the hosted native job therefore register nothing with an external service, provided the signaling port does not collide with Java's (see below). Built-in signaling needs TCP on its signaling port and UDP for media. The signaling port is the Bedrock port unless the host's JVM flags set `-DgeyserSignalingPort` ([`SignalingConfig.port`](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/configuration/GeyserConfig.java)); the media port is the Bedrock port unless `webrtc-port` is set. Both are distinct from Java's TCP listener. Without a certificate it serves plain HTTP, so players see a one-time "trust on first use" prompt. Some consoles reaching the server through a helper may additionally need HTTPS with a publicly trusted certificate for a hostname; that is reported upstream, not verified here, and it is not required for every player.

Two automatic behaviors matter:

- **Java port collision and automatic fallback.** If the effective signaling port equals the Java server port (for example with `clone-remote-port: true`, or `-DgeyserSignalingPort` set to Java's port), [Geyser falls back](https://github.com/GeyserMC/Geyser/blob/6445847491c69ee2f96830e69e4e9d6075f57363/core/src/main/java/org/geysermc/geyser/network/bedrock/nethernet/NetherNetServer.java) to external signaling even in `builtin` mode, registering with whatever service `bedrock.signaling.nxs.endpoint` names (Warden only by default), and logs `Built-in signaling cannot use port ... because the Java server already uses it`. Prevent this before the first start as described below; keep `clone-remote-port: false` and a signaling port separate from Java's. That warning remains the backstop: without approval for that exact provider, treat it as an unapproved registration, stop the server and fix the port.
- **STUN.** With `advertise-addresses` empty and `stun-discovery: true` (the default), built-in signaling asks public STUN servers (Cloudflare, then Google) for the public address; external signaling asks its own. Where the host provides a verified public hostname or address, listing it in the existing `advertise-addresses` key avoids relying on that discovery.

#### Before the first start

Do this before the first start on any host, including one that stays on `builtin`, and again before a hybrid trial:

1. Record the host's original settings with the rollback copies: the whole `bedrock.signaling` block (`mode`, `builtin`, and `nxs` with its `endpoint` and whether a token or `file:` token reference is set, without copying the secret), `bedrock.port`, `webrtc-port`, `clone-remote-port`, and the actual startup command or panel JVM flags, including any `-DgeyserSignalingPort` and other `-Dgeyser...` properties.
2. Determine the effective mode from the host's file, not from the pack default, and the effective signaling TCP port: `-DgeyserSignalingPort` if set, otherwise the Bedrock port. Compare that port with Java's actual TCP port. Check the media UDP port separately; an open UDP allocation says nothing about signaling TCP.
3. Read the actual `bedrock.signaling.nxs.endpoint`. Warden (`https://agent.warden.cloud`) is the build default, not a guarantee; the host may name another provider. Preserve custom settings rather than resetting them to the defaults.
4. If the effective mode is `nxs` or `hybrid`, or the effective signaling port equals Java's, the start can register with that endpoint. Start only with the operator's explicit consent for that actual provider on this host. Otherwise, or if the mode, ports or flags cannot be determined, stop and correct the port or mode before starting.

After every start, check Geyser's readiness in the console before testing any client: `Built-in signaling started on http://<address>:<port>` (`https://` with a certificate) and Geyser's own `Done` line, with no NetherNet error. A `Built-in signaling cannot use port` warning or a `Registered with the external signaling service` line without consent for that provider means stop, as above.

Verify config migration, actual listeners, allocations and advertised addresses on the designated test host. Check direct UDP to the media port and TCP to the effective signaling port from outside the host network, separately from Java's TCP port. For an authorized deployment, exercise direct Bedrock joins/reconnects and the installed console helper separately. A successful bind or direct join does not establish console-helper compatibility.

### Optional hybrid trial for existing hosts

`hybrid` keeps built-in signaling for existing players and also registers the server with the external signaling service named in `bedrock.signaling.nxs.endpoint`, which issues a second, HTTPS join address. By default that is [Warden](https://geysermc.org/crp/blog/preparing-for-nethernet) (`https://agent.warden.cloud`, run by Ziax), but a host may name another provider. It is a reversible trial for one existing host, not the pack default. Keep the common install on `builtin` so every installation and CI run does not register with a third party.

Registration is an external effect that needs the operator's explicit consent for the provider actually configured, before the first start. Complete the [checks before the first start](#before-the-first-start); if the host's endpoint is not the provider the operator approved, stop. That provider (Warden by default) then learns the server's advertised addresses, status and join outcomes, and verifies the NetherNet logins it relays, so it becomes a trusted third party for that route. Floodgate authentication and the pack's privacy settings are unchanged.

With the server stopped, the recorded original settings and JVM flags, and rollback copies of `config/Geyser-Fabric/config.yml` and `config/Geyser-Fabric/nethernet/`, edit the host's existing file. Change only the value of `mode` under the existing `bedrock.signaling` key; if the file has no `signaling` key yet, add it once under the existing `bedrock` key. Do not paste a second `bedrock:`, `signaling:` or `nxs:` block. Keep the host's `address`, `port`, `webrtc-port`, `transport`, `advertise-addresses`, `stun-discovery`, `builtin`, existing `nxs` values (including a custom `endpoint` or token reference) and other private settings, and leave its JVM flags unchanged. The merged result, with unchanged keys omitted, is:

```yaml
bedrock:
  # address, port, webrtc-port and transport keep their verified host values
  clone-remote-port: false
  signaling:
    mode: hybrid
    # advertise-addresses, stun-discovery and builtin keep their host values
    nxs:
      token: ""
      endpoint: https://agent.warden.cloud # build default; keep the host's actual value
```

The `nxs` values shown are the build defaults. If the host already has `nxs` values, keep them; the approved provider is the one in the host's `endpoint`, not an assumed default. An empty `token` registers without an account. Never commit a token, the `nethernet/operator-link.txt` claim link Geyser writes with owner-only permissions, or anything else under `nethernet/`. That folder also holds the server identity clients pin and the registration state: preserve it across restarts rather than deleting it, or the server registers again as a new one. Leave the `advanced.nxs` defaults (`assisted-joins: false`, `connection-checks: true`, `deregister-on-shutdown: false`).

Start once and read the issued address from the console line `Registered with the external signaling service. Players can join at <host>:<port> (instance <id>).` Use that exact hostname and port for console testing; do not substitute a numeric IP or the Java address. Re-read it after each start, because the service controls it. Built-in signaling must still report `Built-in signaling started`. Players still need direct UDP to the media port: with assisted joins off, the HTTPS address does not replace that reachability.

**Rollback:** record the trial's instance ID, stop the server and restore the original recorded settings: the saved `config.yml` and `nethernet/` copies (including the original `mode` and any prior `nxs` endpoint and token reference) and the original JVM flags. Do not assume the original was `builtin`; a host already on an approved `nxs` or `hybrid` route returns to that route. Start again and verify the restored route: for `builtin`, `Built-in signaling started` and no `Registered with the external signaling service` line; for a prior `nxs` or `hybrid` route, the restored config naming its previously approved endpoint and a `Registered with the external signaling service` line, plus `Built-in signaling started` for `hybrid`. Restoring files does not delete the trial's registration at the service, and shutdown does not deregister it by default; do not assume remote deregistration. Give the operator the instance ID so they can retire it there if needed.

Historical transport references: [build 1280](https://download.geysermc.org/v2/projects/geyser/versions/2.12.1/builds/1280) and [build 1281](https://download.geysermc.org/v2/projects/geyser/versions/2.12.1/builds/1281).

## Build

Run server preparation on the designated Minecraft test host, not on a lightweight control machine:

```bash
make test
make validate
make server-zip
```

`make server-zip` first runs `make materialize`: it validates the `.mrpack`, downloads every original pinned mod and writes indexed configs/notices to a fresh `build/server/`. It then revalidates that folder and creates `build/cobbled-horizon-<pack-version>-server.zip`, using the version from `pack.toml`, with contents at the ZIP root, sorted names, fixed timestamps and 0644 file / 0755 directory modes. Preparation never starts Minecraft. Keep the folder quiescent while archiving. Neither an existing server directory nor an existing ZIP is overwritten; use a fresh owned `SERVER_DIR=build/server-inspect` if needed and move aside only a prior ZIP you own. `make materialize` remains available when only the folder is wanted.

The command reports actual ZIP bytes and warns above DatHost's 100 MB (100,000,000-byte) web-upload limit. Use the [Custom upload instructions](providers/dathost.md#modpack-import-options) for this local prepared ZIP, or authenticated FTP/file-manager transfer of the extracted contents for larger files; a browser file-manager upload is not necessarily exempt from the web limit. Do not rename a `.mrpack` into a ZIP. CI never builds, uploads or caches a real complete server ZIP, and the release plan never selects it. Private owner installation needs no public redistribution-clearance record; sharing binaries still requires the applicable permissions, notices and source-delivery obligations. The public pipeline publishes only the no-JAR `.mrpack` and its checksum. The hosted native job materializes that `.mrpack` before real first-install/restart without uploading JARs.

The generated server tree is `build/server/`. Inspect it before upload. It must contain all active project JARs selected in `collection.toml`, including Explorify v1.6.6 rather than Structory, and reviewed config overrides, but no staged/client-only JARs or credentials. For the current pack, verify the Epic override at `config/cristellib/mr_epic_structuresvillagesstandaloneedition/structure_placement_config.json5` is included with only `epic:villages` at spacing `80`, separation `22`, salt `50387312` and frequency `1.0`. Reconcile generated configs with the retained policy; distinguish the retired Lite file from the two legacy Explorify files awaiting schema review as described in [`configuration.md`](configuration.md#structure-generation).

For a downloaded release through `v26.3.0.1.4`, download `cobbled-horizon-<pack-version>.sha256` beside the `.mrpack`. This legacy checksum also lists the retired ZIP; downloading that ZIP is unnecessary. In the download directory, replace `<pack-version>` with the release's version and run:

```bash
MRPACK='cobbled-horizon-<pack-version>.mrpack'
sha256sum --check --ignore-missing cobbled-horizon-<pack-version>.sha256
```

Require the `.mrpack` line to say **OK**. The command ignores missing files; an absent `.mrpack` result is not verification.

Future releases from the mrpack-only pipeline instead provide `.mrpack.sha256`. Download it beside the `.mrpack`, set `MRPACK` to that release's filename as above, and run:

```bash
sha256sum --check "$MRPACK.sha256"
```

After verification, use the matching source revision, place the `.mrpack` under `dist/` and create the `build/` parent. Prepare the private folder and optional ZIP:

```bash
python3 scripts/server_folder.py materialize "dist/$MRPACK" build/server
python3 scripts/server_folder.py zip build/server build/cobbled-horizon-<pack-version>-server.zip
```

This validates all original pins, configs and recipient notices. `python3 scripts/server_folder.py validate build/server` checks the unmodified prepared folder before runtime provisioning. Provision Minecraft 26.3, Fabric 0.20.1 and Java 25 separately; preparation includes no runtime, launch scripts, EULA, world or host secrets.

Retain recipient credits/licenses/source directions. Complete stopped-server reconciliation; overlaying a fresh folder does not remove retired JARs or protect existing host configuration. Provider import limitations remain in the [provider profile](providers/dathost.md#modpack-import-options).

The current payload also includes the reviewed MSS/Hopo controls and the canonical/import-ready permission seed under `config/cobbled-horizon/`. Verify these exact bytes through the matching archive validator; do not copy a live LuckPerms directory into an export.

## Upload

This procedure covers an operator-authorized installation or update; live changes require separate authorization. With the target server stopped (paths below are relative to its server root):

1. Verify a completed host backup containing the current pack, configuration and matching world snapshot, with an off-host rollback copy. Preserve the 26.2 pack/world rollback line; do not alter backup copies during reconciliation. Before a provider's removal or Custom upload action, separately preserve world data, the generated Floodgate key and `mods/luckperms/` (backend, exports and private data). Confirm the panel's exact removal/extraction scope; if it cannot preserve host-owned data safely, use selective FTP/file-manager transfer instead.
2. Set the server type and version to Fabric / Minecraft 26.3 with the pinned loader.
3. Preserve the host-owned `mods/luckperms/` directory (including its configured backend, native exports and private data) separately from the mod JAR set. Reconcile or replace only the active `/mods` JAR set with the verified `build/server/mods/` payload, matching the projects selected in `collection.toml`. Remove interim Structory, retired Creeper No Break Blocks and DnT Stronghold Lite JARs, along with superseded versions (including older Explorify), from that active set before startup. Keep the selected Explorify v1.6.6 JAR and verify the set matches the payload with no staged or extra JARs. A simple upload overlay leaves obsolete JARs installed.
4. Reconcile `build/server/config/` into `/config` selectively. Remove the [retired Lite config](configuration.md#structure-generation) and set aside only the two named legacy Explorify active-host files, preserving rollback copies, before reviewing newly generated Explorify configs against packaged defaults. Their absence from `build/server/` does not reconcile existing host copies; Explorify is active, but the old schemas are unverified. Preserve generated Floodgate keys, host-owned secrets, other settings, backup/rollback copies, world snapshots and unrelated files. Do not replace the whole config tree or copy old settings into replacement namespaces. Preserve the Cristel/Towns and Towers policy; Nether Black Spiral generation/performance checks remain outstanding and are required before pre-generation.
   Reconcile only the reviewed MSS/Hopo placement/toggle files, preserving rollback copies of old and any `-had-error` files outside active config paths; do not blindly restore stale tree-set schemas. Confirm all eight MSS tree variants and both Hopo additions remain enabled and there is no missing-set recovery. Keep Moog rarity inputs unchanged.
   Include the reviewed Epic placement file at its exact owning-loader-ID path above; do not substitute an `epic/` directory or the BuiltInAPI filename. Review any existing host copy before replacing just that file, preserving rollback copies and generic Cristel settings. Confirm actual loading and the [fresh-chunk acceptance checks](acceptance-tests.md#world-generation) before pre-generation. The policy does not remove existing settlements or impose cross-mod clearance.
5. Reconcile the reviewed `build/server/squaremap/` overrides into `/squaremap`, preserving host-specific settings and unrelated files.
6. Apply selected values from `server.properties.example`, including `online-mode=true` and `enforce-secure-profile=false`; preserve host-managed ports and secrets. Recheck the [Geyser network arrangement](#geyser-networking) and squaremap web address against verified host allocations before startup.
7. Start once, preserving an existing Floodgate key; let Floodgate generate its key only for a new instance. Verify config migration, actual listeners and advertised addresses, then test real Java and Bedrock login and chat.
8. Apply the [one-time permission bootstrap](permissions.md) after its existing-data preflight and private backup; assign accounts/OP separately and verify effective role boundaries before admitting players. From console, run `jeb next` and `jeb list` to inspect schedules/archives. The schedule object, not the ignored legacy enable flag, controls this pin; neither listing proves a completed backup or restore.
9. Create and verify the initial full backup before admitting players.
10. Restart and run the acceptance tests, including Bedrock reconnects and separate-instance full and differential restore drills.

## Rollback

If startup fails, stop the server before making further changes. Restore the prior `/mods`, `/config`, `/squaremap`, and world snapshot together, including all dimensions, player inventories and identities and matching SlashLoot private state. Do not restore a loot ledger independently after rewards have moved into player inventories. Do not allow a failed version migration to keep writing into the only world copy.

If the one-time group import was applied, also restore or reconcile the LuckPerms backend from its private pre-import backup through the [separately approved recovery procedure](permissions.md#one-time-group-import). Restoring server files does not revert an external LuckPerms backend.

## Backups

JEB remains the backup component in this pack. Its checked-in policy limits retained backups to 6,144 MB per world and preserves an 8,192 MB free-space reserve. Keep the independently managed daily host/provider backup layer enabled, verify its scope and restore behavior, and download an off-host snapshot before every pack or loader update. A different advertised storage allocation is not a reason to retune JEB automatically.

Previously inspected JEB versions reset automatic timers at startup and config reload; verify that behavior again for the updated pin. Coordinate explicit full backups with the host's restart schedule, and verify completion before each scheduled restart. Follow [`storage-and-recovery.md`](storage-and-recovery.md) for the operating procedure and required full and differential restore drills.

## Optional Ledger deployment

Do not upload Ledger or Ledger Databases at launch. If their activation gate is later approved, use the proposed bounded MySQL configuration in [`storage-and-recovery.md`](storage-and-recovery.md), verify the selected database service and inject credentials only on the deployment host, and complete the documented failure and recovery tests first. An included database offer is not proof of compatibility, capacity or recovery.
