# Shared Villager Discounts

Pack `26.3.0.1.7` selects [Shared Villager Discounts](https://www.curseforge.com/minecraft/mc-mods/shared-villager-discounts), exact CurseForge project `1749406`, file `9218633`, server-only. The original JAR is `shared-villager-discounts-1.0.0+26.1-26.3.jar`; its SHA-256 is `6e08f01c24eed269f05ad61101e339ad0b369127b202f064b738b8309e0e4a8e`. The pack pins its full SHA-512 and original-host URL. This source candidate does not activate a live server.

## Behavior and limits

Positive reputation at each villager is communal: cures and ordinary trading benefit other players, including newcomers when the original curer is offline. Existing vanilla cure gossip is sufficient; players do not need to cure an old villager again. Negative reputation remains attached to the responsible player, but shared positives can outweigh its price effect. Shared ordinary trading is intentional.

The inspected rule caps weighted shared permanent cure reputation at 100, equivalent to one modern cure. Different curers enlarge the temporary positive pool, capped at 200; shared trading caps at 25. The total ceiling is 325. Repeating the same cure does not restore pre-1.20.2 stacking. Native price clamping still prevents free or negative-price offers. Demand, restocking, Hero of the Village and temporary-gossip decay remain vanilla mechanisms.

**Iron-golem retaliation is weaker.** The reputation goal uses the same shared total as trading. A shared cure can mask one witnessed murder; two witnessed murders exceed that benefit in the controlled one-cure case. Minor-negative-only reputation can never reach the -100 goal threshold when shared positives are at least 125, because minor negatives cap at 200. Direct anger from attacking a golem is a separate mechanism; do not treat communal discounts as ordinary anti-grief protection.

## Installation and removal

Under separate deployment authority, stop the server, preserve a matching pack/config/world rollback backup and follow the [stopped-server reconciliation procedure](deployment.md#upload). Install only the exact selected server JAR, then restart. This mod has no settings or client installation step.

For removal, stop the server, remove only this JAR and restart. Vanilla per-player reputation and pricing resume from existing gossip; no world migration or custom discount registry is expected. Do not delete villager gossip or unrelated mod data.

## Evidence boundary

The isolated generated-world assessment uses the actual 26.3 pack, Fabric 0.20.1, Java 25 and a no-candidate control. Automated native ServerPlayer fixtures are not legitimate Java or Bedrock clients. Native method calls and accelerated sensor/AI steps distinguish engine behavior from ordinary elapsed gameplay; they do not measure production economy or tick cost.

Actual unmodified Java connection/trading and real Geyser/Floodgate connection/trading are **UNTESTED**: no legitimate clients and approved isolated connection route were available. No authentication or network policy was weakened. Final live adoption remains a separate operator decision; see [verification](verification.md).

## Distribution

The JAR declares MIT, but complete bundled terms/copyright and website terms were not established. Binary-channel permissions remain unknown. The public no-JAR mrpack references the exact original host; it does not rehost this JAR or establish CurseForge/Modrinth listing clearance. The separate 26.2 assessment/backport remains pending and does not inherit 26.3 evidence.
