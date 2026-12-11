# OurDiscount

[OurDiscount](https://modrinth.com/mod/ourdiscount), exact Modrinth project `NkCzh5Pg`, version `gMWXzRMr` (release `26.3`), remains **server-only on Minecraft 26.3**. Pack `26.3.0.1.7` introduced this pin in place of the unmerged Simple candidate, not an installed mod. No 26.2 backport is planned.

The original `ourdiscount-26.3.jar` is 55,791 bytes. Its pinned SHA-512 is:

```text
3da34f5e83d842751fdfd73799e020a805d71dbd7d3f4bb5623fe883620a143336e4fb3a84cbe68068ea8a685b22986bb4b0dc4858f09f62a9de100ac7e7a1e3
```

The actual JAR requires Fabric Language Kotlin >=1.13.11 despite an empty dependency list on its Modrinth version. The pack explicitly pins Kotlin `Ha28R6CL/SKW1BTL3`, version `1.14.2+kotlin.2.4.21`, alongside the existing Fabric API `0.165.0+26.3`, Fabric Loader `0.20.1` and Java 25. No client installation is required by the publisher; actual Java and Geyser/Floodgate clients remain untested.

## Participation and configuration

The observed generated `config/ourdiscount.json` starts with `registrationMode` set to `automatic` and an empty `players` list. The cooperative-server default does not require a pack-added opt-in step. The publisher also offers `prompt` mode for servers that want players to choose.

**This file is runtime state as well as settings.** Player commands persist names, UUIDs and choices in `players`. The pack does not ship an override. Do not repeatedly upload a sample empty list or overwrite this file during pack updates. If changing the registration mode under separate administration authority, stop the server, back up its existing file and preserve its player records while changing only the setting.

Publisher-documented player controls are `/ourdiscount` (menu), `/ourdiscount yes` (participate), `/ourdiscount no` (decline, ask again in prompt mode) and `/ourdiscount hide` (decline without future login prompts). Console controls are `ourdiscount check <name>`, `ourdiscount reapply`, `ourdiscount add <playerName>` and `ourdiscount debug`. These are not permission to run a bulk reapply on a live world. Native command and interaction observations, and the distinction from actual client/login verification, are recorded in the [dated assessment](verification.md#ourdiscount-263).

## Behavior and limits

The [native OurDiscount assessment](verification.md#ourdiscount-263) observed shared curing from old and new cures, including an offline original curer and a new participant. Shared reputation was 125 and an example offer cost 7 instead of the vanilla newcomer's 32. Ordinary-trading-only reputation stayed individual, as did a player's negative hurt reputation.

Shared curing weakens reputation-based golem retaliation: one witnessed murder produced reputation 0 and no target with OurDiscount, versus -125 and a target without it. Two murders produced -125 and a target with OurDiscount. This is not anti-grief protection.

After the command cooldown, `/ourdiscount hide` blocked new sharing and persisted across restart, but retained previously copied credit. Chunk reload, clean restart and removal also retained that credit in vanilla gossip. Removal stops new copying; it does not restore earlier per-player prices. These are native UUID/engine observations, not actual-client, long-term decay or production balance certification.

## Installation and removal

Under separate deployment authority, stop the server, preserve a matching pack/config/world rollback backup and follow the [stopped-server reconciliation procedure](deployment.md#upload). Install the exact OurDiscount and Kotlin pins, retaining existing Fabric API. Do not leave either retired candidate beside OurDiscount. Revising this unmerged PR does not require migrating a live Simple installation.

Removing a JAR or opting out must not be described as undoing earlier world changes. Preserve the runtime participant file and vanilla gossip; do not clear either to manufacture a rollback. Restoring a matching earlier world snapshot is a separate choice that also rolls back subsequent world changes. Kotlin remains required by any other installed mod that uses it.

## Provenance and distribution

[Modrinth](https://api.modrinth.com/v2/project/NkCzh5Pg) declares All Rights Reserved; the hash-verified JAR's manifest declares MIT but contains no operative LICENSE/COPYING/NOTICE text. Neither declaration is silently converted into redistribution clearance. The JAR-linked public repository was unavailable at inspection; no corresponding-source or reproducible-build claim is made. This is a reviewability limitation, not proof of malicious behavior.

CurseForge project `1719772`, file `9021368` is an older 55,266-byte artifact, **not** the selected Modrinth release or an equal-hash mapping. The permission ledger retains unknown binary rights for OurDiscount and unassessed exact bundled-library obligations for Kotlin. Public exports remain no-JAR original-host references with approved configs and finite notices; they grant neither binary rehosting nor platform-listing clearance.

Legitimate unmodified Java and actual Geyser/Floodgate connections and completed trades remain **UNTESTED**. Native ServerPlayer/UUID fixtures are not authenticated clients, login compatibility proof or production economy/performance certification. Live activation remains a separate operator decision.
