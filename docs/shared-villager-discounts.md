# Simple Shared Villager Discounts

Pack `26.3.0.1.7` selects [Simple Shared Villager Discounts](https://modrinth.com/mod/simple-shared-villager-discounts), exact Modrinth project `PP9Ug9tp`, version `k00rXh7t` (release `1.0`), **server-only on Minecraft 26.3**. It replaces the former CurseForge candidate, not another addition beside it. No 26.2 backport is planned.

The original `simple-shared-villager-discounts-1.0+26.x.jar` is 12,113 bytes. Its pinned SHA-512 is:

```text
110429a2de121167ede622d23648dcb192d863762954fd55e3249f536a51ff5dcce40467414cd0093b9557a5326236b1248aab66d51c1465e6f501c654efdabf
```

The existing Fabric API `0.165.0+26.3`, Fabric Loader `0.20.1` and Java 25 satisfy its declared dependencies. No client mod or pack configuration is added.

## Behavior and limits

**Curing is shared; ordinary trading is not.** When any player has permanent cure gossip at a villager, a reputation query for another player can copy the vanilla major-positive value 20 (weighted reputation 100) to that player. An old cure works with the original curer offline. Temporary cure gossip and ordinary-trading reputation are not pooled. Different curers do not multiply the copied newcomer benefit; repeated cures do not restore old unlimited stacking.

Negative reputation remains individual, but the copied positive credit can offset it. The injection is at the general reputation query, not only the trading screen: reputation-based iron-golem retaliation can also be weakened. Inspection of the pinned vanilla target goal and reputation call sites shows that a golem checking nearby players against a cured villager can trigger credit copying before a player trades. This is source-derived reasoning, not a separate gameplay observation. Do not treat shared curing as anti-grief protection. See the [dated native results and limits](verification.md#simple-shared-villager-discounts-263).

## Installation and removal

Under separate deployment authority, stop the server, preserve a matching pack/config/world rollback backup and follow the [stopped-server reconciliation procedure](deployment.md#upload). Replace the retired candidate JAR with only the exact selected Simple JAR and restart. Overlaying the new file does not remove the old mod. No settings or client installation step is required.

**Removing the JAR does not revoke credits already copied into vanilla gossip.** Stop the server, remove only the Simple JAR and restart. Previously credited players can retain their discounts; uncredited newcomers no longer acquire them. No custom registry or mandatory world migration is introduced. Do not erase villager gossip. Restoring a matching preinstallation world snapshot is a separate rollback choice that also rolls back subsequent world changes.

## Provenance and distribution

The [release uploader is MordorsElite](https://api.modrinth.com/v2/user/WSNAxirY), matching the account that owns the [linked public source](https://github.com/MordorsElite/simple-shared-villager-discounts). The published JAR still names template author `Me!`, describes an example mod and links Fabric example-mod contacts. Those placeholders are not verified creator credits. The [inspected source revision](https://github.com/MordorsElite/simple-shared-villager-discounts/tree/fb7df6ff4129385c068f132706d1b91f419a7c42) is published source, **not a proven matching build** of release 1.0; its description already differs from the JAR.

The exact JAR embeds the complete CC0-1.0 text, retained in recipient notices. CC0 imposes no corresponding-source delivery duty; its disclaimers and exclusions still apply. No CurseForge platform-listing clearance or clearance of other pack components is inferred. Public exports remain no-JAR original-host references with approved configs and finite notices.

On November 29, Faolan used Python’s `zipfile` and direct byte-string matching for a bounded screen of the two published class files: no direct network, process-execution, reflection/class-loading or filesystem-sensitive symbols from its inspected list were found. This bounded screen is not decompilation, a security certificate, a transitive-behavior audit or source-binary equivalence proof.

Legitimate unmodified Java and actual Geyser/Floodgate connections and completed trades remain **UNTESTED**. Native ServerPlayer/UUID fixtures are not real clients or production economy/performance certification. Live activation remains a separate operator decision.
