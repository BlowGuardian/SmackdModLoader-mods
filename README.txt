Smackd Mod Loader v01.21 + #Get Smackd v6.9.420 ready mod pack (GTA V 1.57)

WHAT IS NEW IN v01.21
- Fixed the bundled PKG files: after the sandbox escape, /app0 (inside the PKG) is not
  reachable. The app now reads the hash manifest, #Get Smackd menu and SmackdNotify
  helper BEFORE the escape, then writes them to /data. The log now shows
  "Installed plugin hash manifest" and "Refreshed bundled #Get Smackd menu".
- Fixed file reading on PS4 /data: the app no longer trusts stat() sizes (they were
  wrong on the PS4: 8 bytes for plugins.ini, 6464 for a 3 MB PRX). Files are read
  until EOF. The log now shows real sizes and the SHA-256 of the copied plugin.
- plugins.ini is set to mode 0666 and plugins to 0777, like the working installer.

WHAT IS NEW IN v01.20
- If the pack copy on the PS4 is old or broken, but the plugin already in
  /data/GoldHEN/plugins/ is the correct file (for example installed by the Expulsion
  Installer), the app now KEEPS that good plugin and still turns the menu ON.
  Old pack data folders are not copied in that case.
- The app header shows v01.20. The log starts with "Smackd Mod Loader v01.20 starting".
- Check the app header: if it does not say v01.20, the new PKG is not installed yet.

WHAT IS NEW IN v01.19
- For GTA V, the app now writes the menu line under BOTH sections: [CUSA00411] (EUR)
  and [CUSA00419] (USA), like the working Expulsion Installer file. If your game runs
  with the other region ID, the menu loads now.
- plugins.ini is written fresh and clean: one [settings] block with
  show_load_notification=true, the GTA sections with the one menu line, and the other
  game sections with only valid plugin lines. Bad, dead or junk lines are dropped.
- The app reads the GTA menu ON state from both region sections.

WHAT IS NEW IN v01.18
- The app now checks each menu file against a SHA-256 manifest of the pack. If the file in
  /data/SmackdModLoader/mods/ is old, cut short or broken, the app refuses it and shows:
  "ERROR: Old or broken file: <path>. Re-copy the mod pack to the PS4."
- If a menu folder holds two plugin files (old + new), the app picks the one that matches
  the manifest, so an old leftover file cannot be copied by mistake.
- The app checks the copied plugin right after copying (same size and hash).
- The app now sets plugins.ini to mode 644 and plugins to 755 after writing, so the game
  process can always read them.
- The app writes detailed lines to /data/SmackdModLoader/modloader.log: app version,
  plugin path, size, SHA-256, copy result, plugins.ini mode and the full plugins.ini text.
- #Get Smackd PRX is refreshed from the PKG on every app start.
- Version v01.18 is shown in the app header.

WHAT IS NEW IN v01.17
- Fixed the main reason menus did not load after v01.13/v01.14: those versions added a
  SmackdNotify.prx line in plugins.ini, and v01.15/v01.16 did not remove that old line.
  So GoldHEN loaded TWO plugins (menu + SmackdNotify). The app now ALWAYS removes the old
  SmackdNotify.prx line from your game's section. Only the one menu line stays.
  The helper is added again only when /data/SmackdModLoader/use_notify exists (opt-in).
- Your LushModz-Expulsion-1.57.prx from the PS4 is byte-identical to the pack copy.
  The working plugins.ini from Expulsion Installer has plain lines under [CUSA00419]
  (and [CUSA00411]); the app now writes the same thing.

WHAT IS NEW IN v01.16
- Fixed the Square "Start game" button in the app. It now tries the same launch call as
  the Smackd launcher (sceAppInstUtilLaunchApp) and then sceLncUtilLaunchApp as fallback.
  Before it always said "ERROR: Launch API not found" on the PS4.
- "Cannot copy data folder to /data" now shows the exact file that failed (path and log).
- Includes all v01.15 changes below.

WHAT IS NEW IN v01.15
- The app now writes plugins.ini the same simple way as the working Expulsion installer:
  plain path lines, ONE menu line only. No =true suffix. No extra helper plugin line.
  (v01.13/v01.14 wrote =true and a SmackdNotify line; both are gone by default now.)
- Dead lines in your game's plugins.ini section are removed. A line for a file that is not
  in /data/GoldHEN/plugins/ is dropped, so GoldHEN does not try to load missing files.
- The SmackdNotify toast helper is now OPT-IN. To get the PS4 toast
  "<Menu name>" Loaded By Smackd Mod Loader, create the empty file
  /data/SmackdModLoader/use_notify, then turn the menu OFF and ON.
  The toast needs GoldHEN v2.4b19.3 or newer (2.4b19/b19.2 fails to load a GTA V menu plus
  a second plugin). Without use_notify, only the menu loads. This is the safe default.
- The app still leaves one menu ON at a time.

WHAT IS NEW IN v01.14
- SmackdNotify.prx helper now matches the GoldHEN plugin template (g_pluginVersion is a
  number, plugin_load/plugin_unload signatures match). notify.log now logs module_start,
  plugin_load, the menu name and the toast result (rc=0x...).
- New safe switch: if the empty file /data/SmackdModLoader/no_notify exists, the app does
  NOT add SmackdNotify.prx to plugins.ini. The menu loads alone.
  Use it on GoldHEN 2.4b19 or 2.4b19.2. Those builds have a GoldHEN bug: a GTA V menu plus
  a second plugin fails to load. It is fixed in GoldHEN 2.4b19.3 ("Fixed Plugin Load crash").
  Best: update GoldHEN to 2.4b19.3 or newer, then delete no_notify to get the toast.

WHAT IS NEW IN v01.13
- plugins.ini now follows the GoldHEN setup guide exactly: every enabled line is
  /data/GoldHEN/plugins/<ExactName>.prx=true (or .sprx=true) under your game's title ID.
- The app now adds [settings] show_load_notification=true to plugins.ini if it is missing,
  so GoldHEN shows the plugin load popup.
- PACK FIX: the Explosive SPRX folder had no plugin file in v01.12. Added explosive_temp.sprx.
- PACK ADD: Expulsion V8.0 by Lush Modz (newest build, Story + Online PRX menu, US/EUR 1.57
  and US 1.56 / 1.00). Folder: CUSA00419/Expulsion/. Old V7.0 files were removed.
- GITHUB LINKS.txt files are now used. Added from OptiTronOffical/GTA-1.57-Mod-Menus:
  * 42 .csc menus: Crystalis scripts folder (36 new files) and LRS /data/LRS_csc (41 files).
  * 1144 XML vehicles: LRS /data/4vk2_menu/Modded_CARS_XML and Nova /data/raidougie_menu/Modded_CARS_XML.
- Kept from v01.12: clean plugins.ini (junk ".../plugins/" folder lines removed), one menu ON
  turns the others OFF, region fallback for EU (CUSA00411) and JP (CUSA00880) GTA, PS4 toast
  "<Menu name>" Loaded By Smackd Mod Loader, CONTROLS panel, #Get Smackd Story + Online.

WHAT IS NEW IN v01.12
- Fixed plugins.ini writing. Clean section for your game's real title ID.
- One menu at a time: turning a menu ON turns all other menus OFF, then saves plugins.ini.
- Region fix: mods in the CUSA00419 folder are listed for EU GTA (CUSA00411) too.
- SmackdNotify.prx helper (inside the PKG, auto-installed to /data/GoldHEN/plugins/).
- CONTROLS panel under the menu list (open buttons and in-menu controls from controls.txt).
- #Get Smackd v6.9.420 is a STORY + ONLINE menu (shown in ALL and ONLINE tabs).

INSTALL (same steps as the setup guide)
1. Install SmackdModLoader_v01.21.pkg with GoldHEN active (fake PKG).
2. GoldHEN Settings: turn Plugin Loader ON and FTP Server ON. GoldHEN v2.3 or newer.
   GoldHEN 2.4b19.3 or newer is best (older b19 / b19.2 has a plugin load crash).
   Optional: turn on "Show Title ID" and "App Version" to check your game on the home screen.
3. Copy the whole CUSA00419 folder from here into /data/SmackdModLoader/mods/ on the PS4
   with FTP (port 2121). Example final paths:
     /data/SmackdModLoader/mods/CUSA00419/GetSmackd/GetSmackd.prx
     /data/SmackdModLoader/mods/CUSA00419/Crystalis/Crystalis.sprx
     /data/SmackdModLoader/mods/CUSA00419/Crystalis/data/Crystalis/imgs/...
   Do not put a CUSA00419 folder inside another CUSA00419 folder.
4. Open Smackd Mod Loader, pick Grand Theft Auto V, press Cross on the game, select one
   menu and press Cross to turn it ON. The app then:
   - copies the plugin to /data/GoldHEN/plugins/<ExactName>.sprx (or .prx)
   - copies the menu's data/ folder into /data/ (for example /data/Crystalis, /data/Expulsion)
   - writes /data/GoldHEN/plugins.ini like this:
     [settings]
     show_load_notification=true

     [CUSA00419]
     /data/GoldHEN/plugins/Crystalis.sprx
   (CUSA00411 for EU, CUSA00880 for JP. All menus in this pack are for GTA V 1.57.)
   With the empty file /data/SmackdModLoader/use_notify there is one more line:
     /data/GoldHEN/plugins/SmackdNotify.prx
5. Fully close GTA V and start it again.
6. The menu should open in game with the combo shown in the app CONTROLS panel.
   The PS4 toast "<Menu name>" Loaded By Smackd Mod Loader shows only when the
   /data/SmackdModLoader/use_notify file exists (see above).
   If the menu does not open:
   - GoldHEN Settings > Plugin Loader must be ON.
   - Check /data/GoldHEN/plugins.ini has your game's title ID section with one plain
     path line, for example [CUSA00419] then /data/GoldHEN/plugins/Crystalis.sprx
   - Check the plugin file exists in /data/GoldHEN/plugins/ with the same name.
   - Check /data/SmackdModLoader/notify.log and /data/GetSmackd.log.
   - Use ONE menu at a time. The app now does this for you.
   - Your menu file must match your game update (1.57).
   - GoldHEN 2.4b19.3 or newer is best. Update from 2.4b19 or 2.4b19.2.
7. Load Story Mode and press the menu open combo (shown in the app CONTROLS panel).

#GET SMACKD v6.9.420 (STORY + ONLINE)
- Open in game with L1 + Circle.
- D-pad up/down: move. D-pad left/right: change value.
  Cross: select/toggle. Circle: back.
- Pages: Smackd Specials, Smackd Mods, Player, Network, Protections, Teleport, Weapon,
  Vehicle, Spawner, World, Miscellaneous, Settings, Smackd Style.
- Online pages: Player (Godmode, Disable Police, Disable Ragdoll, Off the Radar, Cops Turn
  Blind Eye, Reveal Hidden Players, ...), Network (Players, Session Info, Am I Host,
  Anti Attach, Clear Effect Spam, Clear Nearby Objects, Voice Chat Off, Off The Radar),
  Protections (Anti Fire, Anti Ragdoll, Explosion Proof), Weapon, Vehicle, Spawner.
- Smackd Specials: Super Jump, Explosive Melee, Auto Heal, Infinite Ability, Heal & Armor,
  Clear Wanted Level.
- "Smackd Mods" page: Smackd Specials, Self Tweaks, Vehicle Tweaks, Weapon Tweaks,
  World Tweaks, HUD Overlays.
- "Smackd Style" page: 6 themes, default "Pink & Blue".
- Config is saved in /data/GetSmackd/config.json, log in /data/GetSmackd.log.
- Online use carries account risk. It uses the same native features as OptiMenu Classic.
- Built by GitHub Actions only; not tested on a PS4 from the build machine.

ALL 24 MENUS IN THIS PACK
STORY MODE ONLY tab
- OptiMenu Classic        - original OptiMenu Classic 1.57. Open: L1 + Circle.
- WildeModz               - WildeModz 1.57 story menu. Data in /data/GTAVMenu. Open: L1 + R1.
- Orbitale                - Orbitale 1.3.0 solo story menu. Data in /data/orbitale. Open: R1 + Square.

ONLINE tab (STORY + ONLINE and ONLINE menus)
- #Get Smackd v6.9.420   - own pink/blue menu, Story + Online. Open: L1 + Circle.
- Crystalis               - 1.57 menu, scripts/outfits/online. Open: L1 + Circle.
                            42 CSC scripts in /data/Crystalis/scripts/ (CSC Script Runner page).
- Expulsion V8.0          - Lush Modz all-in-one menu (US/EUR 1.57, US 1.56, 1.00). Data in
                            /data/Expulsion (created by the menu). Open: Square + D-pad Right.
- Extortion Reborn        - ExtortionReborn.sprx. Data in /data/ExtortionRebornForGTAV. Open: R1 + Square.
- LRS                     - LRS 1.57. Data in /data/LRS_csc + 1144 XML cars in
                            /data/4vk2_menu/Modded_CARS_XML. Open: Square + D-pad Right.
- Nova Protocol           - Nova Protocol. Data in /data/raidougie_menu + 1144 XML cars in
                            /data/raidougie_menu/Modded_CARS_XML. Open: R1 + D-pad Right.
- Semjases Reborn         - SemjasesReborn.sprx. Data in /data/SemjasesRebornForGTAV. Open: R1 + Square.
- Velora                  - Velora 1.5 menu, Lua runtime, maps, outfits, vehicles, speedo, music.
                            Data in /data/Velora (includes VOID.lua). Open: R1 + D-pad Right.
- WZSoftware              - WZSoftware by Azix.cs, Story + Online. Open: L1 + Circle.
- Lexicon GTA V           - LexiconGTAV.prx (OTHER SPRX MENUS). Data in /data/LexiconGTAV. Open: Square + D-pad Right.
- Beach Menu 1.57         - BeachMenu157.prx (OTHER SPRX MENUS). Data in /data/BeachConf.ini. Open: R1 + Square.
- Discarded V3 Remake     - DiscardedV3Remake.prx (OTHER SPRX MENUS). Config in /data/NEXUS.
                            Open: shown on screen at start (Opening Bind).
- Freestyle Remake        - FreestyleRemake.prx (OTHER SPRX MENUS). Config in /data/NEXUS.
                            Open: shown on screen at start (Opening Bind).
- Se7enSins Remake        - Se7enSins_Remake.prx (OTHER SPRX MENUS). Config in /data/NEXUS.
                            Open: shown on screen at start (Opening Bind).
- ToxicWave Remake        - ToxicWaveRemake.prx (OTHER SPRX MENUS). Config in /data/NEXUS.
                            Open: shown on screen at start (Opening Bind).
- WhiteWater V5 Remake    - WhiteWaterV5Remake.prx (OTHER SPRX MENUS). Config in /data/NEXUS.
                            Open: shown on screen at start (Opening Bind).
- Explosive SPRX          - explosive_temp.sprx (OTHER SPRX MENUS), outfit manager. Open: R1 + D-pad Right.
- Synapse                 - synapse.sprx (extracted from synapse.rar). Open: not listed in file.
- XlesterX V6             - Lester SPRX V6, online player/garage menu. Data in /data/LesterSPRX.
                            Open: shown on screen at start (Settings > Open Bind).
- Ozark Reborn            - Ozark.sprx, GTA Reborn server only. Data in /data/ozark. Open: R1 + D-pad Right.
- Orbitale Coop           - orbitale-coop.prx online module. Shares /data/orbitale. Open: R1 + Square.

ALSO FROM THE GTA FOLDER AND GITHUB LINKS
- VOID.lua (VOID folder): a Lua menu for Velora (uses Velora.ReadFile / Velora.invoke_ptr).
  It is inside Velora/data/Velora/lua/VOID.lua. Turn Velora ON and open VOID from Velora's
  Lua list. It is not a standalone plugin, so it has no own menu row.
- Viegas and BAN BYPASS 1.57: source code only in the GTA folder. No compiled PRX exists.
  Ban Bypass is a kernel plugin, not a GTA menu. Not in this pack.
- Expulsion: CUSA00419/Expulsion/ has the NEW Expulsion V8.0 PRX
  (LushModz-Expulsion-1.57.prx, build 2026-11-30) from Desktop\AI\GTA\Expulsion.
  All old V7.0 files were removed. The same GTA folder also has eboot.bin + update2.rpf
  (511 MB game files). They are not menus and are not in this pack. V8.0 loads with
  GoldHEN like the other menus and hooks the normal GTA 1.57 eboot.
- Unknown Recovery.txt: not a Lua file for Velora. Not included.
- GITHUB LINk.txt (CSC MENUS): https://github.com/OptiTronOffical/GTA-1.57-Mod-Menus/tree/main/csc-menus
  All 41 .csc menus are in Crystalis/data/Crystalis/scripts/ and LRS/data/LRS_csc/.
- GITHUB LINK.txt (Modded Vehicals): https://github.com/OptiTronOffical/GTA-1.57-Mod-Menus/tree/main/xml-vehicles
  All 3 XML vehicle packs (1144 XML files) are in LRS/data/4vk2_menu/Modded_CARS_XML/ and
  Nova Protocol/data/raidougie_menu/Modded_CARS_XML/. Category names were added in front of
  file names so no file name repeats.

TIPS
- If a menu fails, turn it OFF, close GTA fully, turn another menu ON alone, start GTA again.
- The CONTROLS panel shows the exact buttons for each menu. If a line is cut off, shorten that
  menu's controls.txt (max about 4 lines).
- The pack is about 159 MB because of the XML cars. LRS and Nova data
  copy about 30 MB each when you turn them ON. Give FTP time to finish.
- 24 mod folders: 22 menu files from Desktop\AI\GTA + #Get Smackd + Expulsion V8.0.
