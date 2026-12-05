# AC8 Save Editor v1.1.0 — Season 2 / game 1.02.000

**WARNING: DLC unlocks do not work. Loading an edited save may wipe your save data. Make a separate manual backup before editing; do not rely solely on automatic backups. Use at your own risk.**

Catalogue checked against installed Steam build **26581806** on 5 December 2026. This remains an experimental campaign editor; adding campaign ownership entries does not grant separate online, Premium ACE PASS or DLC entitlements.

## New content

- Su-30SM — Mihaly A. Shilage, aircraft ID **37010**, from DT_LiveAircraft_Season0002. The local table marks it CampaignAndOnline; actual game access/entitlement is not verified.
- Its default skin (**137301001**) and three per-aircraft special-weapon entries: **8AAM, HPAA and LASM**. Associations were decoded from the new aircraft's player-parameter table; existing aircraft associations were cross-checked.
- **69 skins** from DT_Skin_Season0002, including 34 Su-30SM variants.
- **57 emblems** from the updated DT_Emblem, all marked Online in the local table.
- **14 new skin tracking rules**, bringing the inspected rule set to 905 entries.
- **1,779 total selectable definitions**, up from 1,649.

New filters: Season 2, New in 1.02 and Untranslated. The window shows both editor and checked game versions. Where English text is unavailable (60 new skins and all 57 new emblems), explicit untranslated labels, IDs and text keys are shown instead of guessed names.

## Compatibility and fixes

- The inspected current campaign remains save version 38. The new bCreatedInTrial property and other unedited fields are preserved byte-for-byte.
- Items requiring missing tracking rules are disabled with an Update save state. They can be unlocked after a backed-up copy has been loaded and saved by the updated game. Relocking existing ownership remains possible without inventing missing tracking records.
- Relock validation no longer counts the None sentinel or experimental Hangar 00 as a usable remaining hangar.
- Faster tracking lookups and grouped regression checks for large inventories.

## Scope

The official Season 2 update also adds online ranks, ACE PASS rewards, events and online missions. This editor writes Campaign.sav only and does not implement server-managed progression or modify online account credentials/caches. No campaign mission, medal, part or assault-record definition count changed in the inspected tables. Existing catalogue metadata and source hashes are retained with the checked-in update data.

The original DLC/save-wipe warning still applies. File-integrity and UI tests are not in-game safety tests. No source save was changed during development.

## Build and download

Run build.ps1 to compile, or package.ps1 to compile and create the ZIP plus SHA-256 checksum. The catalogue is embedded; no game files or Python installation are needed to build or run. Optional catalogue regeneration uses scripts/update_catalogue.py with the checked-in catalogue-updates/season2.json.
