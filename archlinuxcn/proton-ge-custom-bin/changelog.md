## GE-Proton11-20

Merry Christmas!

Changes since GE-Proton11-19.

## Component Updates

- Updated Wine to Valve's latest bleeding-edge, and DXVK, VKD3D-Proton, DXVK-NVAPI, D7VK and FEX to latest git.
- Updated protonfixes and winetricks.
- Added [cnc-ddraw](https://github.com/FunkyFr3sh/cnc-ddraw) for 32-bit 2D DirectDraw games. It is used by default for Diablo (`umu-drtl`), Diablo: Hellfire (`umu-drtl2`), Warcraft II: Battle.net Edition (`umu-w2bn`) and Warcraft: Orcs & Humans (`umu-war1`). `PROTON_USE_CNC_DDRAW=1` turns it on for other games, `PROTON_USE_CNC_DDRAW=0` turns it off.

## Controllers

- DualSense and DualSense Edge: `PROTON_DUALSENSE_SPEAKER=0` mutes the controller's speaker over USB and Bluetooth, while haptics and headphones keep working ([#1148](https://github.com/GloriousEggroll/proton-ge-custom/issues/1148)). Headphones over USB need Linux 6.18 or newer.
- Max Payne and other games with old DirectInput versions: the mouse camera no longer gets stuck at the edge of the screen, a regression since 11-15 ([#1151](https://github.com/GloriousEggroll/proton-ge-custom/issues/1151)).

## Wayland and Windowing

- X11: fixed random freezes in programs with several window threads, a regression since 11-15 ([#1146](https://github.com/GloriousEggroll/proton-ge-custom/issues/1146)). This also fixes similar hangs on Wine-Wayland.
- X11: fixed the white window in NASCAR Team Racing, Need for Speed Carbon, Redline Rampage and Twisted: Nitro Stunt Racing (Global VR arcade versions), a regression since 11-15 ([#1139](https://github.com/GloriousEggroll/proton-ge-custom/pull/1139)).
- X11 on labwc and Wayfire: keyboard input no longer keeps going to the previous program, seen with the Battle.net login window.
- Hyprland: windows that can't be maximized no longer flicker endlessly, seen with EVE Online ([#1142](https://github.com/GloriousEggroll/proton-ge-custom/issues/1142)).
- Niri: The Finals is no longer limited to the refresh rate of a slower second monitor ([#1136](https://github.com/GloriousEggroll/proton-ge-custom/issues/1136)). `PROTON_WAYLAND_MONITOR` still sets the monitor by hand.
- Autodesk Fusion on Wine-Wayland: the Dynamic Input box in drawings no longer opens as a separate window that takes the focus ([#1137](https://github.com/GloriousEggroll/proton-ge-custom/issues/1137)). `WAYLANDDRV_COMPOSITE_OWNED_WINDOWS=0` restores the old behavior.
- Wine-Wayland: games with vsync no longer hang when their window is hidden or closed on compositors without `fifo-v1`, such as labwc. 
- Wine-Wayland: keys no longer stay pressed when a game replaces its window.
- Transparent parts of overlay windows let mouse clicks through, as on Windows. This affects Foundation: Galactic Frontier ([#1140](https://github.com/GloriousEggroll/proton-ge-custom/pull/1140)).
- Fixed a crash and a Wine-Wayland hang while the display mode changes.
- Fixed a wineserver loop at 100% CPU that froze every program in the prefix.
- Tray icons no longer crash budgie-panel ([#1174](https://github.com/GloriousEggroll/proton-ge-custom/issues/1174)).

## Video Playback

- VRChat and other games using the media engine: videos no longer stutter or stand still while the sound goes on, a regression since 11-2. Late video now also catches up with the sound ([#1166](https://github.com/GloriousEggroll/proton-ge-custom/issues/1166)).
- KID A MNESIA Exhibition: fixed slow video opening that could leave rooms lit by videos dark at random. 720p, 1440p and 4K H.264 MP4 files open faster ([#1134](https://github.com/GloriousEggroll/proton-ge-custom/issues/1134)).

## Rendering and HDR

- The Finals: no longer freezes and glitches when the lsfg-vk frame generation layer is active ([#1133](https://github.com/GloriousEggroll/proton-ge-custom/issues/1133)).
- ARC Raiders on Wine-Wayland: fixed a crash in `d3d12core.dll` ([#1141](https://github.com/GloriousEggroll/proton-ge-custom/issues/1141)).
- London Racer: Police Madness: the window no longer stays white for several seconds around the intro video ([umu-protonfixes #716](https://github.com/Open-Wine-Components/umu-protonfixes/issues/716)). Other games using WineD3D can also change the display mode faster.
- WineD3D: fixed a random crash while a game creates its graphics device, a regression since 11-15.
- Diablo and Diablo: Hellfire: menus are no longer white or flickering and stay fullscreen.
- Peggle Deluxe: fixed the enlarged picture on widescreen monitors and the black flicker with "Custom Cursors" on ([#1056](https://github.com/GloriousEggroll/proton-ge-custom/issues/1056)). The main fix is WinterSnowfall's [D7VK pull request 280](https://github.com/WinterSnowfall/d7vk/pull/280).
- DOSBox games start in fullscreen instead of a small window. `PROTON_DOSBOX_WINDOWED=1` keeps the window.

## Protonfixes

- Dungeon Keeper Gold (Steam and GOG): the game now runs in [KeeperFX](https://keeperfx.net) instead of DOSBox, including The Deeper Dungeons under "Free Play Levels". The first launch downloads about 375 MB. Existing DOSBox saves are not carried over, and KeeperFX saves are not synced by Steam Cloud. `PROTON_USE_KEEPERFX=0` starts the original game in DOSBox.
- Zenless Zone Zero (Steam): fixed the offset launcher ([#712](https://github.com/Open-Wine-Components/umu-protonfixes/pull/712)).
- Space Engineers 2: the game starts on NVIDIA GPUs; the GPU is hidden from it for this ([#713](https://github.com/Open-Wine-Components/umu-protonfixes/pull/713)).
- Assetto Corsa: Custom Shaders Patch can read the debug symbols it needs again ([#719](https://github.com/Open-Wine-Components/umu-protonfixes/pull/719)).
- Lara Croft GO (GOG): no longer uses the outdated `steam_api64.dll` that comes with the game ([#718](https://github.com/Open-Wine-Components/umu-protonfixes/pull/718)).
- Worms 2 (GOG): starts without the GOG launcher that hung, and uses cnc-ddraw ([#710](https://github.com/Open-Wine-Components/umu-protonfixes/pull/710)).
- Worms Forts: Under Siege (GOG): skips the intro videos that crashed the game. They are moved to `data/FMV/protonfixes-disabled` ([#710](https://github.com/Open-Wine-Components/umu-protonfixes/pull/710)).
- Local fixes in `~/.config/protonfixes/localfixes` are only loaded if you own the folder and other users can't write to it ([#708](https://github.com/Open-Wine-Components/umu-protonfixes/pull/708)). If yours stop working, run `chmod go-w ~/.config/protonfixes/localfixes`.

## Other Changes

- VR without SteamVR (WiVRn, Monado): D3D11 and D3D12 games no longer fail to create their graphics device, and OpenXR no longer fails at random during startup ([#1169](https://github.com/GloriousEggroll/proton-ge-custom/issues/1169)).
- Fixed a wineserver memory leak on every opened file, present in all earlier 11.x releases ([#1152](https://github.com/GloriousEggroll/proton-ge-custom/issues/1152)).
- Steam can move games to another library again. New prefixes had two copies of the driver store since 11-14, and existing prefixes are repaired ([#1163](https://github.com/GloriousEggroll/proton-ge-custom/issues/1163)).
- World of Warcraft: Windows text to speech works with Proton's voices ([#1167](https://github.com/GloriousEggroll/proton-ge-custom/pull/1167)).
- World of Warcraft: fixed a likely cause of the game staying open after its window is closed.
- Call of Duty: Modern Warfare 2 Campaign Remastered, Modern Warfare Remastered and Infinite Warfare: fixed broken audio and wrong game speed on some Ryzen laptops ([#1168](https://github.com/GloriousEggroll/proton-ge-custom/pull/1168)). `WINE_AVOID_UNSYNCED_TSC_CPUS=1` turns this on for other games.
- GTA V Enhanced: spatial audio plays on the right channels ([#1171](https://github.com/GloriousEggroll/proton-ge-custom/pull/1171)).
- Corporate Clash: added the pipe queries its Discord Rich Presence needs ([#1135](https://github.com/GloriousEggroll/proton-ge-custom/pull/1135)).
- umu: `steam2ea://` links are recognized as EA launcher links, like `link2ea://`.
- Added fixes for games with SoftDenchi copy protection ([#1147](https://github.com/GloriousEggroll/proton-ge-custom/pull/1147)).
- From Valve: heap workarounds for the Divinity: Original Sin games, UNO, King Arthur: Knight's Tale, Anno 1404 - History Edition and Trivia Tricks Friend Pass, and Wine workarounds for SlimeStorm, Star Mining Co. and the Mafia II Demo.
- Prefixes without a `tracked_files` list get updated built-in DLLs again ([#1154](https://github.com/GloriousEggroll/proton-ge-custom/pull/1154)).
- Batch files: `%TIME%` includes seconds and hundredths again ([#1157](https://github.com/GloriousEggroll/proton-ge-custom/pull/1157)).

## GE-Proton11-19

**Hotfix release.** GE-Proton11-18 was accidentally built without some of its patches applied: lsteamclient, the steam and umu helpers, the Wayland overlay's controller focus handling, and the NVIDIA descriptor heap default. This release has them applied again and adds the fixes made since. Entries marked "Restored" worked before or were announced for 11-18, and were missing from that build.

Changes since GE-Proton11-18.

## Controllers

- Restored: the Steam Input fallback, including the automatic PlayStation controller identity and prompts. On 11-18, God of War Ragnarök with a DualSense and Steam Input off showed Xbox prompts or took no input ([#1122](https://github.com/GloriousEggroll/proton-ge-custom/issues/1122)).

## Steam Overlay

- Wine-Wayland, OpenGL games started from Steam: the overlay is now drawn into the game's own frame instead of a separate window above the game, so it is in the right place over windowed games. The overlay and its mouse cursor are confirmed in a game. This should also let Steam's F12 screenshots capture the game. `PROTON_WAYLAND_GL_OVERLAY_WINDOW=1` goes back to the overlay window; umu launches keep that window.
- Wine-Wayland, OpenGL: the overlay and MangoHud stay at screen resolution when the game runs at a lower resolution, as with Vulkan since 11-18. `WINE_DISABLE_OPENGL_FULLSCREEN_HACK=1` restores the old scaling. 
- Wine-Wayland, 64-bit OpenGL games: the overlay has the game's size the first time it is opened. Not confirmed in a game yet.
- Restored: the controller focus handling for the Steam overlay on Wine-Wayland.

## Wayland and Windowing

- The Finals on Wine-Wayland: no longer crashes after about a minute while its window is hidden or on another workspace with vsync on, seen on Sway ([#1120](https://github.com/GloriousEggroll/proton-ge-custom/issues/1120)). Confirmed by the reporter.
- The Finals: no longer stays frozen for seconds after its window comes back with AMD Anti-Lag on RADV ([#1120](https://github.com/GloriousEggroll/proton-ge-custom/issues/1120)).
- The Finals: the main menu no longer ignores mouse clicks ([#1126](https://github.com/GloriousEggroll/proton-ge-custom/issues/1126)). Confirmed by the reporter.
- Autodesk Fusion on Wine-Wayland: the New Design dialog no longer opens behind a black window; Fusion is dimmed behind it instead ([#1129](https://github.com/GloriousEggroll/proton-ge-custom/issues/1129)). Confirmed by the reporter. Tooltips that are open while the dialog is up are not dimmed.
- Wine-Wayland: translucent windows with a constant alpha are no longer opaque on compositors with `wp_alpha_modifier_v1` ([#1129](https://github.com/GloriousEggroll/proton-ge-custom/issues/1129)).

## Video Playback

- VRChat video players ([#1119](https://github.com/GloriousEggroll/proton-ge-custom/issues/1119)), confirmed by the reporters:
  - Live HLS streams no longer hang while loading.
  - Live MPEG-TS streams over HTTP start playing.
  - AES-128 encrypted HLS streams play.
  - HLS streams with several qualities play the best one (1080p instead of 360p or 240p) and open in under a second instead of 5 to 10.
  - The Unity video player no longer stalls for about 15 seconds when a stream starts.
- RTMP streams play (`rtmp://`, `rtmps://`). Media Foundation on Windows has no RTMP support; this is an addition for VRChat stream players.

## Rendering and HDR

- Low latency layer (`LOW_LATENCY_LAYER=1`): fixed a GPU hang on AMD with RADV in Monster Hunter Wilds ([#1118](https://github.com/GloriousEggroll/proton-ge-custom/issues/1118), [low_latency_layer#39](https://github.com/Korthos-Software/low_latency_layer/issues/39)). The fix comes from oynqr's fork of the layer. Verified in Monster Hunter Wilds on an RX 9070 XT.
- Restored: `VK_EXT_descriptor_heap` is off on NVIDIA's proprietary driver, against black scenes with only the HUD visible in DX12 games ([#1075](https://github.com/GloriousEggroll/proton-ge-custom/issues/1075)). `PROTON_VKD3D_DESCRIPTOR_HEAP=1` keeps it on.

## Protonfixes

- VRChat: YouTube links play again in video players. When VRChat's own yt-dlp finds nothing playable, a fallback asks YouTube through another client. Verified with iwaSync3 and ProTV in their AVPro and Unity modes. `PROTON_VRCHAT_YOUTUBE_FALLBACK=0` turns it off.
- The "Installing Game-Specific fixes" dialog is only shown when the fixes take more than a second. This removes a stuck "Untitled" task bar entry on openbox with tint2 ([#1128](https://github.com/GloriousEggroll/proton-ge-custom/issues/1128)). 

## Other Changes

- Restored: programs start again when no Steam client is reachable (umu launchers such as Faugus). On 11-18 they stopped with a `steam.exe` assertion ([#1124](https://github.com/GloriousEggroll/proton-ge-custom/issues/1124)).
- Restored: Ubisoft Connect closes after the game exits ([#1083](https://github.com/GloriousEggroll/proton-ge-custom/issues/1083)), and the steam and umu helpers start the Discord RPC bridge.
- Folder selection dialogs: the Open button works again. It did nothing in 11-18, for example in Battle.net's "Change" and "Locate the game" dialogs ([#1130](https://github.com/GloriousEggroll/proton-ge-custom/issues/1130)).
- File dialogs remember the last view mode ([#1123](https://github.com/GloriousEggroll/proton-ge-custom/pull/1123)).
- Assetto Corsa: No Hesi Launcher updates no longer fail publisher verification. RFC 3161 signature timestamps are now recorded ([#1121](https://github.com/GloriousEggroll/proton-ge-custom/pull/1121)).
- Atelier Yumia: fixed the crash before the menu or when entering the game ([#1127](https://github.com/GloriousEggroll/proton-ge-custom/issues/1127)). Verified in the game.
- Rayman Legends Retold: starts again on CPUs with many cores; the game is limited to 16 logical CPUs ([#1107](https://github.com/GloriousEggroll/proton-ge-custom/issues/1107)).
- VR, with SteamVR installed: the first launch of a game after a Proton update no longer stays at "Running install script", and SteamVR's server is no longer started in the background by every game launch ([#942](https://github.com/GloriousEggroll/proton-ge-custom/issues/942)). 
- VR: games start again when xrizer is the OpenVR runtime and the headset software is not running (VRChat in desktop mode). Tested with a stand-in library, not with xrizer itself.

## GE-Proton11-18

Changes since GE-Proton11-17.

## Component Updates

- Wine updated to Valve's bleeding-edge of 2026-12-11. It includes a GStreamer caps leak fix and a Metro Redux shared fence workaround.
- DXVK updated to v3.2.1-8-g167f9de1, which includes the memory residency and budget changes and the release of v3.2.1.
- D7VK updated to v3.2.1-122-g74eb356e1. It includes many DirectDraw/D3D3-7 fixes: mode enumeration, viewports, gamma, color keying, R3G3B2 surfaces and new per-game workarounds.
- vkd3d-proton updated to v3.2-1-g91320c71, which disables UAV compression for 007 First Light.
- vkd3d updated to vkd3d-2.2-110-g3d463080.
- FEX updated to FEX-2612-49-g8d41b19f6.
- vrclient supports OpenVR SDK v2.18.4. VR games now set up correctly when the SteamVR compositor isn't running (Valve backports).

## Controllers

- DualShock 4 over Bluetooth: rumble no longer turns the lightbar off (Diablo IV, [#1106](https://github.com/GloriousEggroll/proton-ge-custom/issues/1106)). Confirmed by the reporter.
- DualSense USB haptics enabled for Resident Evil Requiem ([#1102](https://github.com/GloriousEggroll/proton-ge-custom/issues/1102)).
- XInput: fixed a stall when the game polls a controller that was reconnected ([#1109](https://github.com/GloriousEggroll/proton-ge-custom/pull/1109)).
- XInput: new opt-in `PROTON_XINPUT_ASYNC_POLL=1` for games that stutter when controllers are connected or disconnected. It can be combined with `PROTON_XINPUT_PERSISTENT_PLAYER1=1` ([#1110](https://github.com/GloriousEggroll/proton-ge-custom/pull/1110)).
- X11: lock key states are synced when a window gains focus. NumLock no longer breaks StarCraft II control group double-taps ([#1105](https://github.com/GloriousEggroll/proton-ge-custom/pull/1105)).

## Steam Overlay

- Wine-Wayland: the Steam overlay and MangoHud stay at screen resolution when a Vulkan game runs at a lower resolution, as on X11. Previously they were scaled up with the game (Gabriel Knight 3 at 640x480). OpenGL games are unchanged. `WINE_DISABLE_VULKAN_FULLSCREEN_HACK=1` restores the old behaviour.

## Wayland and Windowing

- Vermintide 2 launcher on Wine-Wayland ([#1098](https://github.com/GloriousEggroll/proton-ge-custom/issues/1098)), confirmed by the reporter on KWin:
  - The Play bar no longer stays above other applications or over the game.
  - The launcher minimizes properly and comes back in the same place.
  - The Play bar is no longer hidden until hovered.
- Fixed empty WPF launcher windows with GPU rendering (Vermintide 2 Play button and first-run dialog), via the DXVK update ([#1098](https://github.com/GloriousEggroll/proton-ge-custom/issues/1098)).
- Hybrid GPU laptops on Wine-Wayland: windows rendered on the discrete GPU no longer crash the compositor (GNOME crashed when Autodesk Fusion opened a drawing) ([#1112](https://github.com/GloriousEggroll/proton-ge-custom/pull/1112)).
- Embedded browsers under transparent windows are no longer painted over (Altium Designer's WebView2 page) ([#1099](https://github.com/GloriousEggroll/proton-ge-custom/pull/1099)).
- Gabriel Knight 3 with D7VK on X11: fixed black or flickering intro videos and menus.

## Video Playback

- Frosthaven: hero videos play their sound instead of white noise. 8, 24 and 32-bit PCM audio is now decoded correctly ([#1113](https://github.com/GloriousEggroll/proton-ge-custom/issues/1113)).
- Night Trap: 25th Anniversary Edition: videos play without the crash at Start Game, and the bonus HD videos no longer show a green band or crash.
- Fixed old frames showing after seeking in videos.
- Unity VideoPlayer games (e.g. Master Sniper): videos no longer stay black or stop after about 15 seconds ([#1116](https://github.com/GloriousEggroll/proton-ge-custom/pull/1116)).

## Rendering and HDR

- vkd3d-proton: `VK_EXT_descriptor_heap` is now off on NVIDIA's proprietary driver. It caused black scenes with only the HUD visible in DX12 games ([#1075](https://github.com/GloriousEggroll/proton-ge-custom/issues/1075), [vkd3d-proton#2872](https://github.com/HansKristian-Work/vkd3d-proton/issues/2872)). AMD, Intel and NVK are unchanged. `PROTON_VKD3D_DESCRIPTOR_HEAP=1` keeps it on NVIDIA for testing. We will re-enable it when the upstream vkd3d-proton issue is resolved.
- FSR 4 ML frame generation now works with the default Windows 10 prefix: only AMD's frame generation provider is told it runs on Windows 11 (The Witcher 3, Crimson Desert, [#1103](https://github.com/GloriousEggroll/proton-ge-custom/issues/1103)).
- `FSR4_MODEL=int8` no longer disables ML frame generation on GPUs that use the emulated FP8 path ([#1103](https://github.com/GloriousEggroll/proton-ge-custom/issues/1103)).
- Gabriel Knight 3 with D7VK: the software cursor no longer leaves trails in the main menu.
- Wine-Wayland: 16-bit Vulkan swapchain formats are hidden while games are scaled to the screen. D7VK's 16-bit mode no longer picks a format that crashed the GPU.

## Protonfixes

- Added a fix for STOVE Launcher.
- Faaast Penguin (Epic Games Store): EOS is installed.
- PKHeX: updated to .NET 10.
- `MLFG_UPGRADE` is only enabled when `mlfg` is set in the compat config.
- The EGS launcher registry key is skipped when it already exists.
- umu-database updated.

## Other Changes

- Ubisoft Connect started with `uplay://launch/<id>` (Lutris) now closes after the game exits, so the game no longer stays "running" ([#1083](https://github.com/GloriousEggroll/proton-ge-custom/issues/1083)).
- SteamVR no longer starts along with Steam when the Steam Linux Runtime imports the host's OpenXR runtime ([#1104](https://github.com/GloriousEggroll/proton-ge-custom/issues/1104)).
- File dialogs: the new-style file dialog gets an editable address box, New folder and View buttons, and a remembered size ([#1111](https://github.com/GloriousEggroll/proton-ge-custom/pull/1111)).
- File dialogs: new opt-in `PROTON_USE_VISTA_FILE_DIALOG=1` uses the new-style dialog for classic Open/Save dialogs ([#1115](https://github.com/GloriousEggroll/proton-ge-custom/pull/1115)).
- Fixed several file dialog crashes and leaks, including a crash creating a new folder in a read-only directory.
- Faster missing-file lookups in large directories on case-sensitive filesystems ([#1114](https://github.com/GloriousEggroll/proton-ge-custom/pull/1114)).
- WOW64 mode is enabled for Surgeon Simulator: Experience Reality and Surgeon Simulator VR: Meet The Medic (Valve backport).

## GE-Proton11-16

Changes since GE-Proton11-15.

## Component Updates

- DXVK updated to v3.2-11 (`a541938e`) and vkd3d-proton to `020fc944`. Both now carry the upstream dxbc-spirv fix for the shader miscompiles introduced in 11-15 (megathread: #1044); the affected games are listed under Rendering and HDR.
- vkd3d-proton also picks up upstream buffer and resource state fixes.
- The local dxbc-spirv cherry-picks from 11-15 are dropped in favour of the upstream commits.

## Controllers

- Fixed `winedevice.exe` crashing and no controller being detected in FINAL FANTASY XIV since 11-15 (#1053).
- Games notice a replugged controller again; this broke in 11-15 (#1053).
- FINAL FANTASY XIV: a DualSense was listed but gave no input in a prefix that had run with `PROTON_PREFER_SDL=1` before (#1055).
- The joystick that some keyboards with analog keys expose (for example Keychron HE boards) is now ignored. It took XInput slot 0, and games switched to it when the real controller was unplugged. Set `PROTON_ENABLE_KEYBOARD_GAMEPADS=1` to keep it.
- Fixed force feedback effect offsets in DirectInput: WRC 8 with Fanatec wheel bases (#928, by Matthias Gorzellik).

## Wayland and Windowing

- Wine-Wayland: NieR:Automata no longer minimizes itself in fullscreen mode on KDE; regression from 11-13 (#1035).
- Wine-Wayland: a fullscreen state chosen by the compositor (key binding, window menu) is no longer undone. Battle.net dropped out of fullscreen on the first Hyprland toggle (#1059).
- Wine-Wayland: a fullscreen window that is minimized and restored no longer comes back as a 160x31 strip on GNOME before 48.7 (#1041, by Jason Eggleston).
- Wine-Wayland: windows maximized by the compositor get the size of their configure; they were cut off on GNOME and Hyprland and not shown on cage (#1043, by Jason Eggleston).
- Wine-Wayland: the first OpenGL frame of a window is no longer black (#1042, by Jason Eggleston).
- Wine-Wayland: Age of Wonders no longer hides its window on Alt+Tab.
- Wine-Wayland: Return to Krondor shows its title screen and menu again, without the light strip below its videos (#1028).
- Assassin's Creed Odyssey on Wine-Wayland no longer creates a 300 MB window surface while switching modes, which ended the session on wlroots compositors using the Vulkan renderer.
- X11 on wlroots compositors (labwc, Sway and others): Assassin's Creed Odyssey now goes fullscreen instead of sitting under the panel, and programs can minimize and restore their own windows.
- X11: fixed the mouse cursor offset while the pointer is clipped on Xwayland; regression from 11-15 (#1039).

## Video Playback

- Return to Krondor: the intro videos play again instead of a black screen with audio; regression from 11-15 (#1028).

## Rendering and HDR

- Fixed the broken shaders from 11-15 (dxbc-spirv, #1044) in Direct3D 9/10/11 and Direct3D 12 games:
  - World of Warships: black water and ships (#1029)
  - Assassin's Creed Odyssey: broken character models (#1030)
  - World of Warcraft: broken fonts (#1032)
  - Death Stranding Director's Cut: black, unreadable scene (#1033)
  - Quake Champions: invisible rockets, trails and explosions (#1038)
  - Genshin Impact: flickering and misplaced bushes (#1040)
  - Sonic Racing CrossWorlds: missing images in game modes (#1048)
  - Deadlock: blue models (#1051)
  - The Talos Principle 2: partially black screen (#1054)
  - Elite Dangerous: graphical errors, flat screen and VR (#1058)
  - Warframe: items without textures or invisible (#1060)
  - Kingdom Come: Deliverance: purple colours (#1061)
  - Zenless Zone Zero: flickering environment (reported in #1044)
- If a game still looks wrong after updating, clear its shader caches once: the Steam shader cache for the game, the driver cache (`~/.cache/nvidia` on NVIDIA) and any `vkd3d-proton.cache` in the game folder.
- D7VK: Peggle Deluxe no longer shows an enlarged top-left part of the game on widescreen monitors; regression from 11-14, when D7VK became the default for 32-bit DirectDraw (#1056). Reported upstream as WinterSnowfall/d7vk#278.
- FSR 4: the model can be selected with `FSR4_MODEL` (or `PROTON_FSR4_MODEL`) set to `fp8`, `int8`, `int8_lite` or `int8_rdna2`, for example `PROTON_FSR4_UPGRADE=1 FSR4_MODEL=int8`. `int8_lite` needs an FSR 4.1.2 or newer `amdxcffx64.dll` (#874, patch by Noel Knubel from proton-cachyos).

## Protonfixes

- Black Desert (582660): with `NOSTEAM=1` the launcher's missing `PASupport.dll` is fetched so that auto-login and saved credentials work; without it the library is disabled.

## Other Changes

- AION 2 no longer exits after its splash screen on kernels that report breakpoint traps without a trap number (#1052).
- The EA app no longer hangs on "Connecting to the EA app"; regression from 11-15 (#1031).
- The FINAL FANTASY XIV launcher keeps the saved Square Enix ID between starts (cookies that only carry `Max-Age` were dropped).
- File dialogs suggest matching file names while typing in the File name box (#1045, by Vladyslav Karpenko).

## GE-Proton11-14

# HOTFIX RELEASE

# Changes since GE-Proton11-13.

## Component Updates

- D7VK updated to v2.5.
- D3D8 games now use DXVK's d8vk by default instead of wined3d. Use `PROTON_NO_D8VK=1` to switch back to wined3d (`PROTON_USE_WINED3D=1` also does). `PROTON_DXVK_D3D8` is no longer needed. D3D9 and newer games are not affected.
- 32-bit D3D7/6/5/3 games now use D7VK by default. DirectDraw-only (2D) calls are passed through to Wine's ddraw. Use `PROTON_NO_D7VK=1` to switch back to Wine's ddraw (`PROTON_USE_WINED3D=1` also does). `PROTON_USE_D7VK` is no longer needed.

## Wayland and Windowing

- GTA III (Wine-Wayland): the intro videos no longer start shifted left with the desktop showing on the right in its 4:3 fullscreen mode. More generally, older games that draw with GDI in a low-resolution fullscreen mode are now centered between black bars, on both Wine-Wayland and X11.
- RuneScape (Wine-Wayland): fixed a black screen in fullscreen and maximized windows, a regression in 11-13 from the GTA III intro video fix. [#995](https://github.com/GloriousEggroll/proton-ge-custom/issues/995)

## Rendering and HDR

- Wine-Wayland: 32-bit Vulkan applications no longer fail to start, including 32-bit DXVK games and Battle.net/Ubisoft Connect's embedded browser. This was a regression in 11-13: the HDR colorspace layer was only built as 64-bit. It is now built for 32-bit as well, and Wine retries without the layer if it can't be loaded. `DISABLE_WINE_HDR_COLORSPACE_LAYER=1` is no longer needed as a workaround. [#996](https://github.com/GloriousEggroll/proton-ge-custom/issues/996) [#997](https://github.com/GloriousEggroll/proton-ge-custom/issues/997)

## Known Issues

- Cyberpunk 2077 on NVIDIA: the game can exit shortly after launch. A shader added in a recent game patch crashes NVIDIA's shader compiler. The log shows `Unsupported: ... extractelement <8 x i4>` followed by `Exception 0xc000001d` in `vkCreateComputePipelines`. This is a driver bug, not specific to GE-Proton: it happens on Proton Experimental and other Proton builds too, on the 595, 615 and 620 driver branches. NVIDIA has confirmed it and is tracking a fix (NVIDIA bug 7014466). It needs a driver update. A newer Proton version can make it appear on a setup where it worked before, because the shader then has to be recompiled. [#998](https://github.com/GloriousEggroll/proton-ge-custom/issues/998), [vkd3d-proton#3405](https://github.com/HansKristian-Work/vkd3d-proton/issues/3405)

## GE-Proton11-13

# Changes since GE-Proton11-12:

## Component Updates

- Wine updated to Proton Experimental bleeding edge `experimental-wine-bleeding-edge-11.0-478690-20261121`.
- DXVK updated to v3.1.1-235-gf90f1bf1.
- vkd3d-proton updated to v3.1-83-gcae8353e.
- DXVK-NVAPI updated to v0.9.3-10-g51a0f79.
- vkd3d updated to vkd3d-2.1-271-g698cbfbd.
- FEX updated to FEX-2611-68-g490bb02f6.
- OpenXR SDK updated to release-1.1.63.
- Xalia updated to 0.5.1.
- Added the `sbc` and `piper-phonemize` submodules. piper now uses Valve's hosted onnxruntime, so the old workaround was removed.
- Upstream Proton changes:
  - Steam networking signaling wrappers.
  - vrclient D3D12 BGRA texture mapping and IVRMailbox passthrough.
  - wineopenxr pointer slot sizing.
  - igdext path casing fix.
  - Game settings for MONOMOON, Warhammer 40,000: Darktide and One Piece Pirate Warriors 3.

## Controllers

- **Bluetooth DualSense and DualSense Edge** are now presented to games as wired USB controllers by default when Steam Input is disabled for the game (`PROTON_DUALSENSE_BT_AS_USB`).
  - HD haptics and speaker audio are sent over Bluetooth (`PROTON_DUALSENSE_BT_HAPTICS`). Haptics and speaker audio were confirmed working in several games.
  - Output reports are coalesced, and state reports are capped at 33 ms (a Bluetooth airtime limit).
  - Compatible vibration uses the motor rumble.
- **Bluetooth DualShock 4** is presented as a wired USB controller with the USB report layout (`PROTON_DUALSHOCK4_BT_AS_USB`). Games get its speaker and headset microphone (`PROTON_DUALSHOCK4_BT_AUDIO`).
- Sony pads stay on SDL with the native Sony report layout when hidraw is disabled for them.
- Punishing: Gray Raven: disabled the automatic Sony XInput slot, so DualShock 4 and DualSense get Sony prompts and correct mappings with Steam Input off. [#616](https://github.com/GloriousEggroll/proton-ge-custom/issues/616)
- FlatOut 2: fixed a startup freeze caused by XInput waiting on its update thread while the loader lock was held. [#939](https://github.com/GloriousEggroll/proton-ge-custom/issues/939)
- Le Mans Ultimate: wheels are found again after reconnecting. [#944](https://github.com/GloriousEggroll/proton-ge-custom/issues/944)

## Steam Overlay

- The overlay focus proxy no longer takes focus from X11 apps, and keeps its focus target in a process Steam knows. [#950](https://github.com/GloriousEggroll/proton-ge-custom/issues/950)
- Rockstar's in-game overlay no longer hides the mouse pointer: resource cursors are shared when they are created.

## Wayland and Windowing

- Battle.net and other Chromium apps on Wine-Wayland: fixed NVIDIA Xid GPU faults and Vulkan threading errors from the cross-process swapchain path. Confirmed by the reporter. [#952](https://github.com/GloriousEggroll/proton-ge-custom/issues/952)
- GTA III, Vice City and San Andreas no longer look minimized during their intro videos on Wine-Wayland. [#958](https://github.com/GloriousEggroll/proton-ge-custom/issues/958)
- Battlefield 4 no longer crashes on alt-tab or when applying graphics settings with server-side decorations.
- Server-side decorations work with xdg-decoration version 1. [#955](https://github.com/GloriousEggroll/proton-ge-custom/issues/955)
- Balatro: the pointer no longer jumps to the window corner after an early cursor lock. [#957](https://github.com/GloriousEggroll/proton-ge-custom/issues/957)
- Enemy Territory: Quake Wars no longer crashes at startup from a spurious keyboard layout change message. [#629](https://github.com/GloriousEggroll/proton-ge-custom/issues/629)
- Presentation is handed back to a retired presenter once the window's owner stops presenting. This replaces the earlier background presenter approach. [#960](https://github.com/GloriousEggroll/proton-ge-custom/issues/960)
- winewayland uses `steam_app_<SteamAppId>` as the app ID, like winex11. [#937](https://github.com/GloriousEggroll/proton-ge-custom/issues/937)
- When `SteamAppId` is 0 or `default`, the exe name is used as the WM_CLASS/app ID.
- Windows are deactivated properly when the host focus loss can't change the foreground window (AION 2 mute on focus loss). [#877](https://github.com/GloriousEggroll/proton-ge-custom/issues/877)
- Layered overlay windows: [#752](https://github.com/GloriousEggroll/proton-ge-custom/issues/752)
  - The input shape is now sampled every 100 ms by default (`WINE_LAYERED_OVERLAY_SHAPE_INTERVAL`), which fixes stutter on large overlays.
  - With `WINE_LAYERED_OVERLAY_DIRECT=1`, the input shape now updates correctly for windows that reach past the screen edge (Birdwatching Notebook).
- `PROTON_NO_XIM=1` works again. Games get every key press, and dead keys combine like on Windows.
- Stronghold Crusader HD: fixed the too-fast cursor and scrolling and the tiny cursor.

## Video Playback

- Daemonica: fixed corrupted intro and outro videos. The WMV decoder can now convert to RGB565 and RGB555. Verified in-game. [#994](https://github.com/GloriousEggroll/proton-ge-custom/issues/994)
- Angel Wish no longer hangs at the logos, and needs no extra settings: [#982](https://github.com/GloriousEggroll/proton-ge-custom/issues/982)
  - WM reader restart fixes.
  - The reader's undocumented secure channel interface is now stubbed.
  - Confirmed by the reporter.
- Metro Awakening no longer hangs after its intro movies on first launch. [#993](https://github.com/GloriousEggroll/proton-ge-custom/issues/993)
- NAudio-based games (MP3 playback through MediaFoundationReader) no longer fail on the first sample. [#931](https://github.com/GloriousEggroll/proton-ge-custom/issues/931)
- Fixed movie playback in:
  - Veggie Blast: WPF MediaElement, with a new HEVC decoder, Windows Media Player and EVR fixes.
  - Big Foot Crush: looped Unity video under DXVK.
  - Hoshi to Tsubasa no Paradox: seeking movies.
  - Burning Striker: amstream DirectDraw streams, with a deadlock on stop and upside-down video.
  - Gunslinger Stratos 2: Sample Grabber ARGB32.
  - Hatsune Miku Project DIVA Arcade: separate output threads, with renderer pacing.
  - KanColle Arcade: DXVA2 callers.
  - Pokken Tournament: synchronous ANY_STREAM reads and demuxing without the source lock.
  - Looped MPEG-4 Part 2 video through the source reader under DXVK.
- Crimson Desert: video frames shared with D3D12 are now flushed promptly.
- VMR9's default presenter device is created multithreaded.
- Phantom Blade Zero: disabled `MF_SA_D3D11_AWARE` to avoid the cutscene freeze. Not yet run-tested on GE's decoder. [#903](https://github.com/GloriousEggroll/proton-ge-custom/issues/903)

## Rendering and HDR

- The native HDR colorspace is now opt-in with `WINE_WAYLAND_HDR_NATIVE=1`. The Windows image descriptions are back as the default. This avoids KWin crashes from invalid mastering primaries on some drivers. [#932](https://github.com/GloriousEggroll/proton-ge-custom/issues/932)
- Added the `VK_LAYER_GE_hdr_colorspace` layer, which corrects the colors of the Steam overlay and MangoHud in Windows HDR mode. [#932](https://github.com/GloriousEggroll/proton-ge-custom/issues/932)
- Arc Raiders: skip `vkSetLatencySleepModeNV` for managed swapchains, fixing a crash when the window is unfocused while a level loads. [#891](https://github.com/GloriousEggroll/proton-ge-custom/issues/891)
- Assetto Corsa Rally: triple-screen mode now works. Viewports not set by `RSSetViewports` are disabled, like D3D12 on Windows.
- `PROTON_STREAMLINE_UPGRADE` now also loads upgraded Streamline plugins the game doesn't ship (STAR WARS Jedi: Survivor frame generation). [#964](https://github.com/GloriousEggroll/proton-ge-custom/issues/964)
- `PROTON_ENABLE_NGX_UPDATER` (NVIDIA R620+) lets the driver's NGX updater provide newer DLSS versions, and sets `DXVK_NVAPI_DRS_SETTINGS` to match.

## Protonfixes

- Streamline upgrade exposed through `PROTON_STREAMLINE_UPGRADE`.
- New fixes: Wolfenstein: The New Order and The Old Blood, Cry of Fear, Kabounce and ElonaPlus (zh_Hans).
- Fixes and settings:
  - Le Mans Ultimate VR uses the builtin `d3dx11_43`.
  - Stronghold Crusader HD fixup.
- umu fixes:
  - User-changed umu mount drive letters are kept. [#498](https://github.com/GloriousEggroll/proton-ge-custom/issues/498)
  - Codenames are resolved from the local umu database.
  - Steam VDF parsing is more robust.
- The debug output shows the Proton build and the prefix version separately.
- Fixed broken protonfixes in the build, and cleaned up deprecated or upstreamed protonfixes patches.

## Other Changes

- **winepipewire.drv (by M0n7y5, from CachyOS):** added as an opt-in with `PROTON_USE_PIPEWIRE=1` or `PROTON_ENABLE_PIPEWIRE=1`. It supports audio device hotplug, and routes USB and Bluetooth DualSense and DualShock 4 audio. Controller output volume scales USB DualSense haptics. [#692](https://github.com/GloriousEggroll/proton-ge-custom/issues/692)
- **Built-in MIDI synth:** for games that expect one, such as RPG Maker titles. It uses FluidSynth with the bundled GeneralUser GS sound font. Disable it with `PROTON_NO_MIDI_SYNTH`, or use another font with `PROTON_MIDI_SOUNDFONT`. PipeWire's ALSA bridge ports are no longer mistaken for a host synth. [#949](https://github.com/GloriousEggroll/proton-ge-custom/issues/949)
- **Ubisoft Connect:** closes after the game exits, so Steam no longer shows the game as running. Set `PROTON_KEEP_UBISOFT_LAUNCHER` to keep it open. It also stays open when it was launched directly.
- **Battlefield 4:** PunkBuster's module scans no longer stall the game for 50-75 ms every few seconds. [#984](https://github.com/GloriousEggroll/proton-ge-custom/issues/984)
- **The Witcher 3:** fixed stutter by caching `InternetGetConnectedState`.
- **Le Mans Ultimate:** [#944](https://github.com/GloriousEggroll/proton-ge-custom/issues/944)
  - Online play: added `KDF_SECRET_APPEND` support in bcrypt.
  - CUR/ICO loading in d3dx for VR, with bounds checks and cursor transparency.
- **CSP online signing:** implemented `CryptSIPVerifyIndirectData` for PE files.
- **Ini and profile files:**
  - HORGIHUGH: kernel32 reads the `[]` ini section.
  - `WritePrivateProfileStringA` accepts values over 32766 characters.
- **TriggerHeart EXELICA ENHANCED:** no longer aborts from exhausted user handles. `LoadAccelerators` tables are now cached.
- **Fonts:** backported the upstream fix for lost Fonts registry keys.
- **SteamVR and OpenXR:**
  - SteamVR is no longer started by background OpenXR probes, such as Steam's startup driver query. [#942](https://github.com/GloriousEggroll/proton-ge-custom/issues/942)
  - 32-bit wineopenxr now actually ships. [#906](https://github.com/GloriousEggroll/proton-ge-custom/issues/906)
- **ntdll and wineserver:** fixes for threads that are created and killed in quick succession.
- **Prefixes:** a game or Steam drive entry that isn't a symlink (for example, after a backup restore) is now repaired instead of aborting the launch. [#991](https://github.com/GloriousEggroll/proton-ge-custom/issues/991)
- **ARM64 (FEX):** full x87 precision is used for Inno Setup (GOG) installers, fixing corrupted install paths.
- **README:** fixed the install scripts with single-line GitHub API JSON.

## GE-Proton11-12

# GE-Proton11-12

Changes since GE-Proton11-11.

## Component Updates

- Wine: Valve bleeding-edge 2026-10-31, plus newer bleeding-edge commits:
  - XInput now rescans controllers only when a device could have changed. This replaces the Far Cry 4 and Witcher 3 rescan hacks.
  - The thread pool worker timeout is now 60 seconds.
  - Voice Capture DSP (`mfwmaaec`) supports audio capture.
  - HID input reports are cut to their declared length.
  - The Radeon Software version is now set in the registry.
  - nvapi is disabled for every game when the NVIDIA driver isn't loaded.
  - Xalia was updated to 0.5.0.1.
  - wineopenxr was updated to OpenXR 1.1.65, adds initial support for D3D-consumed swapchains and fixes extension string lengths.
  - lsteamclient: better path resolution for `ISteamApps::GetFileDetails()`, and matchmaking request handles are now validated.
- DXVK: v3.1.1-174:
  - Command submission throttling and memory eviction rework.
  - Present timing fixes, including an NVIDIA fence workaround.
  - D3D9 YUV conversion fix and D3D11 `ForcedSampleCount` fix.
- D7VK: large DirectDraw/D3D7 and older rework:
  - Viewport, material and texture objects are shared between interface versions.
  - Gamma, display mode and present handling fixes.
  - New legacy aspect-ratio and overlay options.
- VKD3D-Proton: v3.1:
  - Arc Raiders wave32 workaround.
  - UE4 ray tracing glitch fix on AMD.
  - Memory allocation fallback across memory types.
  - Fence event and present timing fixes.
- VKD3D: shader compiler updates (HLSL namespaces, `.mips[][]`, d3dbc parsing).
- DXVK-NVAPI: v0.9.3. Available video memory now matches `nvidia-smi`.
- FEX: FEX-2610-116. Adds AVX-NE-CONVERT and x87 FIP, plus decoder fixes.
- DXVK, D7VK and VKD3D-Proton built from a GE-patched tree now carry `-GE-Proton(dirty)` in their version string. This lets upstream developers see in bug reports that the build is modified.

## Controllers

- Final Fantasy VII Rebirth, Horizon Forbidden West and Horizon Zero Dawn Remastered: DualSense haptics and adaptive triggers now work together over USB. These games now default to `PROTON_SONY_WINDOWS_DEVICE_NAMES=1` ([#860](https://github.com/GloriousEggroll/proton-ge-custom/issues/860)).
- Armored Core VI: controllers now work through the Steam Input fallback with Steam Input disabled. Previously the game received no input.
- The automatic Sony Steam Input fallback is kept when Steam Input is disabled for one game but enabled globally for PlayStation controllers.
- Added `PROTON_STEAM_INPUT_XBOX_PROMPTS`. It reports the Steam Deck and Steam Controller as an Xbox controller, so games show controller prompts instead of keyboard prompts. Enabled by default for Rune Factory 5 ([#841](https://github.com/GloriousEggroll/proton-ge-custom/issues/841)).
- Where Winds Meet now defaults to `PROTON_SONY_AUTO_XINPUT=0`, which fixes the DualSense touchpad not working until replugged ([#829](https://github.com/GloriousEggroll/proton-ge-custom/issues/829)).
- The Forest: fixed a crash when joining a dedicated server from the in-game browser.

## Steam Overlay

- Wine-Wayland on niri and other Smithay compositors: fixed the overlay cursor drifting or staying in place, and the overlay responding late to input ([#904](https://github.com/GloriousEggroll/proton-ge-custom/pull/904), thanks @yahya637).
- Fixed the overlay cursor freezing in pointer-locked games on compositors that skip `wl_pointer.frame`.

## Wayland and Windowing

- Hyprland: fixed fullscreen games dropping to a tiled or maximized window. Examples are UT2004 rendering into a tile-sized viewport and UT4 losing fullscreen at the menu. This was a regression since GE-Proton11-7 ([#871](https://github.com/GloriousEggroll/proton-ge-custom/issues/871)).
- Fixed IME input (Fcitx5) freezing games with `PROTON_ENABLE_WAYLAND=1` ([#798](https://github.com/GloriousEggroll/proton-ge-custom/issues/798)).
- Fixed a Wine-Wayland deadlock during present and focus changes, and a hang on exit, in Galaxy Idle Clicker ([#908](https://github.com/GloriousEggroll/proton-ge-custom/issues/908)).
- GNOME: fixed tray icons of Wine-Wayland applications not appearing. This was a regression in GE-Proton11-11 ([#872](https://github.com/GloriousEggroll/proton-ge-custom/issues/872)).
- Wine-Wayland: animated game cursors now animate ([#919](https://github.com/GloriousEggroll/proton-ge-custom/issues/919)).
- RuneScape (Vulkan beta): fixed the game window never appearing on Wine-Wayland with NVIDIA and antialiasing enabled ([#837](https://github.com/GloriousEggroll/proton-ge-custom/issues/837)).
- Cinnamon: windows keep their title bars and borders again. GE-Proton now treats Muffin as its own window manager, like Valve's Proton does ([#767](https://github.com/GloriousEggroll/proton-ge-custom/issues/767)).
- X11: games no longer hang waiting for a pointer grab on focus changes ([#920](https://github.com/GloriousEggroll/proton-ge-custom/pull/920), thanks @Syrupdesu).
- Layered overlay windows such as Desktop Mate ([#897](https://github.com/GloriousEggroll/proton-ge-custom/pull/897), thanks @Mihnea8848):
  - Fast readback is now kept for windows larger than the screen.
  - New opt-in `WINE_LAYERED_OVERLAY_DIRECT=1` presents directly, which avoids duplicated or skipped frames.
- Fixed DXVK and VKD3D-Proton device creation failing on Wayland when an OpenXR runtime is installed. This affected DayZ ([#852](https://github.com/GloriousEggroll/proton-ge-custom/issues/852)).

## Video Playback

- MSFS 2024: 4K intro videos no longer play in slow motion. The faster GPU conversion path is enabled again ([#389](https://github.com/GloriousEggroll/proton-ge-custom/issues/389)).
- Warrior Cats: Clans of the Forest: intro videos with AAC audio no longer stop playback before the main menu ([#882](https://github.com/GloriousEggroll/proton-ge-custom/issues/882)).
- VRChat TopazPlayer: RTSP streams are now reported as live, so AVPro Video no longer reloads them as stalled. Patch by @l12436 ([#896](https://github.com/GloriousEggroll/proton-ge-custom/issues/896)).
- The Godfather: FMVs no longer flicker or flash at the edges ([#909](https://github.com/GloriousEggroll/proton-ge-custom/pull/909), thanks @AITUS95).
- Arcade and Konami movie fixes, thanks @aderumier ([#880](https://github.com/GloriousEggroll/proton-ge-custom/pull/880), [#884](https://github.com/GloriousEggroll/proton-ge-custom/pull/884), [#894](https://github.com/GloriousEggroll/proton-ge-custom/pull/894), [#895](https://github.com/GloriousEggroll/proton-ge-custom/pull/895), [#905](https://github.com/GloriousEggroll/proton-ge-custom/pull/905), [#915](https://github.com/GloriousEggroll/proton-ge-custom/pull/915), [#918](https://github.com/GloriousEggroll/proton-ge-custom/pull/918)):
  - Silent Hill: The Arcade: movies no longer stay black.
  - Cooper's 9: MP42 movies play.
  - Yu-Gi-Oh! 5D's Duel Terminal 6: mode previews no longer turn grey.
  - Wangan Midnight Maximum Tune 5: WMV movies play.
  - Need for Speed Underground (Global VR): no longer crashes at the first movie frame.
  - Madden NFL Football Season 2 (Global VR): no longer crashes at the end of attract movies.
  - PGA TOUR Golf Championship Edition III: gray blocks after fades are gone.
- khdays-port: the game now gets past the first cutscene. Fixes a work queue shutdown deadlock ([#899](https://github.com/GloriousEggroll/proton-ge-custom/issues/899)).

## Rendering and HDR

- RuneScape: colors no longer look washed out. Swapchains now report the same first surface format as Windows ([#837](https://github.com/GloriousEggroll/proton-ge-custom/issues/837)).
- KDE Plasma 6.8: MangoHud and the Steam overlay no longer look oversaturated in HDR10 games on Wine-Wayland. `WINE_WAYLAND_HDR_PASSTHROUGH=1` restores the previous behavior ([#898](https://github.com/GloriousEggroll/proton-ge-custom/issues/898), [#916](https://github.com/GloriousEggroll/proton-ge-custom/issues/916)).
- HDR detection on KDE no longer uses KWin's private protocol and now uses the same standard check as other compositors ([#838](https://github.com/GloriousEggroll/proton-ge-custom/issues/838)).
  - Added `PROTON_FORCE_HDR=1`. It reports HDR when KDE's SDR brightness is set to the monitor's peak, and on compositors that switch to HDR only for fullscreen HDR clients, such as Hyprland's `cm_auto_hdr`.
- Star Citizen: DLSS works on NVIDIA again without disabling bottom-up allocation. GE-Proton now keeps free the address range the NVIDIA driver reserves for DLSS.
- Titanfall 2 and the EA app on Wine-Wayland with NVIDIA: fixed the EA app crashing at startup. This works around an NVIDIA driver bug when Vulkan instances are destroyed ([#881](https://github.com/GloriousEggroll/proton-ge-custom/issues/881)).
- Arc Raiders: fixed an NVIDIA crash when the window is unfocused while a level loads ([#891](https://github.com/GloriousEggroll/proton-ge-custom/issues/891)).
- StarCraft II: the GPU hang workaround now applies only to Navi 10 (RX 5000) GPUs. Other GPUs keep constant buffer streaming ([#845](https://github.com/GloriousEggroll/proton-ge-custom/issues/845)).
- Warhammer 40,000: Darktide: on AMD-only systems the game now uses its native AGS library without `amdxc64`, restoring the FSR 4 option on RDNA3. This is skipped when `PROTON_FSR4_UPGRADE` is set or `amdxc64` is overridden ([#869](https://github.com/GloriousEggroll/proton-ge-custom/issues/869)).

## Protonfixes

- Added `PROTON_STREAMLINE_UPGRADE`. It downloads a current NVIDIA Streamline so the DLSS frame generation override works in games that ship an old one ([#875](https://github.com/GloriousEggroll/proton-ge-custom/issues/875)).
- Upscalers:
  - User-defined DLLs can now be passed.
  - `PROTON_FSR4_UPGRADE` and `PROTON_MLFG_UPGRADE` are now passed through.
  - The FFX4 version is controlled through the FSR4 version when OptiScaler is used.
  - Setup is skipped when the fix's conditions aren't met.
- The Witcher 3: the Wine version is hidden for the other store versions too ([#879](https://github.com/GloriousEggroll/proton-ge-custom/issues/879)).
- Kingdoms of Amalur: Re-Reckoning: installs `d3dcompiler_43` and `d3dcompiler_47` ([umu-database#159](https://github.com/Open-Wine-Components/umu-database/issues/159)).
- Star Citizen:
  - The libcuda workaround was replaced by the DLSS address-range fix above.
  - `PROTON_DLL_COPY` is applied early for the .NET install.
- Added a fix for Ultima Online (ClassicUO Launcher).
- Removed the Gray Zone Warfare EAC hash fix.
- Updated the umu database.
- The protonfixes debug output now shows the Proton build and the prefix version.

## Other Changes

- Helldivers 2:
  - Fixed a memory leak of about 34 GiB of address space and 360 MiB of RAM per hour ([#917](https://github.com/GloriousEggroll/proton-ge-custom/pull/917), thanks @jegglest).
  - Fixed threads and file descriptors piling up during a session ([#921](https://github.com/GloriousEggroll/proton-ge-custom/pull/921), thanks @jegglest).
  - Both leaks come from killed threads not being cleaned up.
- Fixed unbounded heap growth. In EVE Online with 5 clients, memory growth went from 292 MiB/h to 28.5 MiB/h ([#907](https://github.com/GloriousEggroll/proton-ge-custom/pull/907), thanks @greg2010).
- Space Marine 2: fixed crashes after long play sessions. This is Proton-JE's `RtlWaitOnAddress()` fix.
- ntsync: a mutex whose owner dies is now abandoned even after its handles were closed, as on Windows. Waiters no longer block forever.
- Persona 5 Royal: fixed crashes with Reloaded-II mods ([#873](https://github.com/GloriousEggroll/proton-ge-custom/issues/873)).
- The Last of Us Part II: daily-run leaderboards work again ([#463](https://github.com/GloriousEggroll/proton-ge-custom/issues/463)).
- NCSOFT PURPLE launcher ([#870](https://github.com/GloriousEggroll/proton-ge-custom/issues/870)):
  - Runs in WoW64 mode.
  - No longer stays closed after restarting itself for an update, which fixes `cmd /C choice /T` timeouts.
- EA app: fixed installs failing with INST-14-1603. New prefixes include the Wine Mono support package again ([#857](https://github.com/GloriousEggroll/proton-ge-custom/issues/857), [#881](https://github.com/GloriousEggroll/proton-ge-custom/issues/881)).
- Prefixes moved from Valve's Proton to GE-Proton no longer fail .NET 4.0 and 4.8 installs. Leftover read-only links to the other install are replaced.
- Prefix upgrades:
  - Prefix upgrade and downgrade logic runs again ([#900](https://github.com/GloriousEggroll/proton-ge-custom/issues/900)).
  - The prefix version now follows Valve's (`11.0-100`). The log shows the GE build name.
- 32-bit OpenXR applications are now supported ([#906](https://github.com/GloriousEggroll/proton-ge-custom/issues/906)).
- Liarsoft games (codeX RScript): reduced audio crackling. The high-quality resampler is kept for any number of sound buffers ([#521](https://github.com/GloriousEggroll/proton-ge-custom/issues/521)).
- Fixed WoW64 processes crashing on exit with the Wayland driver.
- The compatibility report template now asks for Wine-Wayland and launcher details, and suggests `PROTON_LOG` channel presets for common problem areas.
- Release workflow: an already uploaded release build is never replaced.

## GE-Proton11-11

# GE-Proton11-11

Hotfix Release

Changes since GE-Proton11-10.

## Video Playback

- Fixed games freezing when a video is skipped or closed while MPEG-1 audio is playing through
DirectShow (deadlock in the MPEG audio decoder, a regression since GE-Proton11-8)
([#865](https://github.com/GloriousEggroll/proton-ge-custom/issues/865)).
- Fixed MPEG-1 videos played through AMStream showing upside down (a regression since GE-Proton11-1)
([#863](https://github.com/GloriousEggroll/proton-ge-custom/issues/863)).
- Fixed heap corruption and crashes from video frames that are converted or scaled, e.g. Target Bravo:
Operation G.H.O.S.T. crashing when entering stage select
([#864](https://github.com/GloriousEggroll/proton-ge-custom/pull/864), thanks @aderumier).

## Rendering and HDR

- Fixed Easy Anti-Cheat kicking Star Citizen with "Violation 8 - Untrusted system file"
(`StarCitizen_Launcher.exe`, error 30033) since GE-Proton11-7. The same issue affects Hunt: Showdown
(`hunt.exe`) when launched outside Steam. VKD3D-Proton no longer reads the parent process's executable
to detect Unreal Engine games ([#858](https://github.com/GloriousEggroll/proton-ge-custom/issues/858),
[vkd3d-proton#3348](https://github.com/HansKristian-Work/vkd3d-proton/issues/3348)).
- Removed the Star Citizen native AMD AGS override added in GE-Proton11-10. It was not the cause of the
EAC violation.
- Space Marine 2 was also reported broken in 11-10, but worked when tested with the above mentioned changes.

## Protonfixes

- Star Citizen: install .NET 4.8 for the new RSI Launcher.
- Windows version fixes (`win10`, `win7`, etc.) are now re-applied when a later winetricks install
changes the Windows version. Previously a failed or partial .NET install could leave a prefix on
Windows XP.
- Added fixes for the BepInEx, MelonLoader and FrostyModManager mod loaders.
- Call of Duty (2003): fixed the game fix not running.
- Ceville: respect `PROTON_USE_XALIA` if it is already set.
- Removed the unused `amdxcffx64` winetricks verb and updated the umu database.


## GE-Proton11-9

# Hotfix release:

# GE-Proton11-9

  ## Video Playback
  - Added a fix for Crimson Desert getting stuck after selecting Play or starting a new game due to
  looping menu-video playback. Affects both Wine-Wayland and XWayland.

  ## Rendering and HDR
  - Added automatic HDR detection for DX11/DXVK and DX12/VKD3D-Proton with Wine-Wayland or Gamescope.
  - `PROTON_ENABLE_HDR=1` and `PROTON_USE_HDR=1` are no longer required. HDR must still be enabled in
  the desktop or Gamescope.
  - Corrected a Wine-Wayland detection regression that incorrectly reported HDR displays as SDR,
  affecting Dragon's Dogma 2 and other games on compositors without optional Windows-specific color-
  management extensions.
  - Preserved SDR fallback when HDR is unavailable or disabled.
  - Retained legacy HDR overrides. Use `DXVK_NO_HDR=1` to disable HDR reporting.
  - Updated the README with automatic HDR setup instructions.

# Pre-hotfix changelog:

# GE-Proton11-8

  Changes since GE-Proton11-7.

  ## Component Updates
  - Updated Wine bleeding-edge, DXVK, VKD3D-Proton, VKD3D, D7VK, DXVK-NVAPI, DXVK-IGDext, FEX,
  lsteamclient, wineopenxr and protonfixes.
  - Rebased the downstream patch stack and removed patches superseded upstream.

  ## Controllers
  - Added automatic PlayStation-to-XInput fallback when Steam Input is disabled, including
  appropriate controller identity and button origins for supported games. Native controller
  handling and real Steam Input take priority.
  - Removed most (now obsolete) game-specific Sony fallback overrides; improved compatibility with Grandia I/
  II, Lunar, Sky, God of War Ragnarok and Horizon Zero Dawn.
  - Fixed Diablo IV's startup DualSense detection and added DualSense Edge compatibility.
  - Fixed Castlevania Anniversary Collection controller replacement and late connection.
  - Improved DS4 speaker audio, Sony controller hotplugging, Death Stranding speaker switching
  and Monster Hunter Wilds haptics. Addressed audio initialization races and expensive
  controller polling.
  - Added Switch Pro/compatible controller XInput support and corrected Dynasty Warriors 8
  DualSense mappings.

  ## Steam Overlay
  - Fixed Guide-button overlay not closing under Wine-Wayland, including Labwc and Warframe.
  - Improved overlay cursor ownership and visibility; fixed a Wine-Wayland clipboard-related
  World of Warcraft crash.

  ## Wayland and Windowing
  - Fixed fullscreen Alt+Tab restoration in Guild Wars Reforged
  - Fixed startup/minimize recovery for Deadlock on Niri. Added cross-driver suppression of the 
  transient minimized-window white rectangle. ([#781](https://github.com/GloriousEggroll/proton-ge-custom/issues/781), [#762]
  (https://github.com/GloriousEggroll/proton-ge-custom/issues/762))
  - Improved Battle.net tray-menu rendering, positioning, keyboard focus, cursor handling and
  tray recovery.
  - Fixed Warframe's missing launcher settings dialog and disappearing cursor.
  - Fixed Touhou 11's unwanted fixed-window resizing 
  - Fixed Zenless Zone Zero launcher window being mistaken for a tray menu.
  - Improved GNOME direct-scanout compatibility, Vulkan surface opacity metadata and cursor
  confinement updates.
  - Preserved Assassin's Creed DX10 fullscreen mode across Alt+Tab.

  ## Video Playback
  - Improved VRChat YouTube, HTTP MP4, HLS, MPEG-TS and RTSP playback, including URL
  compatibility, playlists, seeking, pause/resume, audio synchronization and periodic
  streaming stalls.
  - Enabled AV1 decoding through dav1d.
  - Fixed Resident Evil 4 video corruption and improved intro playback performance
  - Fixed WUCHANG skill-preview videos. ([#775](https://github.com/GloriousEggroll/proton-ge-custom/
  issues/775), [#787](https://github.com/GloriousEggroll/proton-ge-custom/issues/787))
  - Added playback fixes for Borderlands 3, Saku Saku, Fairy Fencer F Advent Dark Force,
  SHUFFLE! Essence+, Hatsumira, Colin McRae Rally 3 and One Piece: Pirate Warriors 4.
  - Fixed interrupted music in T4C Neerya and an audio-sample memory leak affecting Apple
  Jack.
  - Fixed Way of the Samurai 4 movie-skipping crashes.
  - Improved King of Fighters XIII and Taito Type X2 movie compatibility, added DirectDraw
  video-overlay emulation, and fixed a seeking deadlock affecting SNK Heroines.

  ## Rendering and HDR
  - Added reported-working StarCraft II GPU-hang workaround. ([#790](https://github.com/
  GloriousEggroll/proton-ge-custom/issues/790))
  - Fixed Meridian: New World's dark lighting and scrolling flicker through Wine-Mono/FNA
  stencil-state fixes.
  - Fixed Le Mans Ultimate initialization and HUD/text rendering through Direct2D
  improvements. ([#777](https://github.com/GloriousEggroll/proton-ge-custom/issues/777))
  - Enabled Warframe's DX11 HDR detection and added SDR fallback when HDR is requested but
  unavailable on the output.

  ## Protonfixes
  - Project Torque: corrected .NET dependencies and disabled Xalia to prevent startup
  problems.
  - The Witcher 3: hid Wine exports to restore graphics features disabled by the game's Wine
  detection.
  - Added or updated fixes for A Way Out, Way of the Samurai 4, Ceville, Kanvas Launcher and
  the original Call of Duty's non-Steam release.
  - Updated the UMU database and fixed the unzip dependency URL.

  ## Other Changes
  - Added opt-in Bluetooth LE support for applications such as Zwift and Rouvy using
  `PROTON_ENABLE_WINEBTH=1`.
  - Fixed unsafe timing-source selection, process-exit hangs, Richard Burns Rally's exit
  crash, and serial-port probing that disrupted Sinden lightguns.
  - Added SHA-256 certificate-property support for MTA and corrected incomplete TLS-record
  handling.
  - Restored ARM64 DXVK-NVAPI builds, enabled FEX disk caching by default, and updated
  upstream game/launcher compatibility fixes.
  - Expanded controller documentation and replaced obsolete RDNA3-specific FSR4 guidance with
  `PROTON_FSR4_UPGRADE`.

## GE-Proton11-8

# GE-Proton11-8

  Changes since GE-Proton11-7.

  ## Component Updates
  - Updated Wine bleeding-edge, DXVK, VKD3D-Proton, VKD3D, D7VK, DXVK-NVAPI, DXVK-IGDext, FEX,
  lsteamclient, wineopenxr and protonfixes.
  - Rebased the downstream patch stack and removed patches superseded upstream.

  ## Controllers
  - Added automatic PlayStation-to-XInput fallback when Steam Input is disabled, including
  appropriate controller identity and button origins for supported games. Native controller
  handling and real Steam Input take priority.
  - Removed most (now obsolete) game-specific Sony fallback overrides; improved compatibility with Grandia I/
  II, Lunar, Sky, God of War Ragnarok and Horizon Zero Dawn.
  - Fixed Diablo IV's startup DualSense detection and added DualSense Edge compatibility.
  - Fixed Castlevania Anniversary Collection controller replacement and late connection.
  - Improved DS4 speaker audio, Sony controller hotplugging, Death Stranding speaker switching
  and Monster Hunter Wilds haptics. Addressed audio initialization races and expensive
  controller polling.
  - Added Switch Pro/compatible controller XInput support and corrected Dynasty Warriors 8
  DualSense mappings.

  ## Steam Overlay
  - Fixed Guide-button overlay not closing under Wine-Wayland, including Labwc and Warframe.
  - Improved overlay cursor ownership and visibility; fixed a Wine-Wayland clipboard-related
  World of Warcraft crash.

  ## Wayland and Windowing
  - Fixed fullscreen Alt+Tab restoration in Guild Wars Reforged
  - Fixed startup/minimize recovery for Deadlock on Niri. Added cross-driver suppression of the 
  transient minimized-window white rectangle. ([#781](https://github.com/GloriousEggroll/proton-ge-custom/issues/781), [#762]
  (https://github.com/GloriousEggroll/proton-ge-custom/issues/762))
  - Improved Battle.net tray-menu rendering, positioning, keyboard focus, cursor handling and
  tray recovery.
  - Fixed Warframe's missing launcher settings dialog and disappearing cursor.
  - Fixed Touhou 11's unwanted fixed-window resizing 
  - Fixed Zenless Zone Zero launcher window being mistaken for a tray menu.
  - Improved GNOME direct-scanout compatibility, Vulkan surface opacity metadata and cursor
  confinement updates.
  - Preserved Assassin's Creed DX10 fullscreen mode across Alt+Tab.

  ## Video Playback
  - Improved VRChat YouTube, HTTP MP4, HLS, MPEG-TS and RTSP playback, including URL
  compatibility, playlists, seeking, pause/resume, audio synchronization and periodic
  streaming stalls.
  - Enabled AV1 decoding through dav1d.
  - Fixed Resident Evil 4 video corruption and improved intro playback performance
  - Fixed WUCHANG skill-preview videos. ([#775](https://github.com/GloriousEggroll/proton-ge-custom/
  issues/775), [#787](https://github.com/GloriousEggroll/proton-ge-custom/issues/787))
  - Added playback fixes for Borderlands 3, Saku Saku, Fairy Fencer F Advent Dark Force,
  SHUFFLE! Essence+, Hatsumira, Colin McRae Rally 3 and One Piece: Pirate Warriors 4.
  - Fixed interrupted music in T4C Neerya and an audio-sample memory leak affecting Apple
  Jack.
  - Fixed Way of the Samurai 4 movie-skipping crashes.
  - Improved King of Fighters XIII and Taito Type X2 movie compatibility, added DirectDraw
  video-overlay emulation, and fixed a seeking deadlock affecting SNK Heroines.

  ## Rendering and HDR
  - Added reported-working StarCraft II GPU-hang workaround. ([#790](https://github.com/
  GloriousEggroll/proton-ge-custom/issues/790))
  - Fixed Meridian: New World's dark lighting and scrolling flicker through Wine-Mono/FNA
  stencil-state fixes.
  - Fixed Le Mans Ultimate initialization and HUD/text rendering through Direct2D
  improvements. ([#777](https://github.com/GloriousEggroll/proton-ge-custom/issues/777))
  - Enabled Warframe's DX11 HDR detection and added SDR fallback when HDR is requested but
  unavailable on the output.

  ## Protonfixes
  - Project Torque: corrected .NET dependencies and disabled Xalia to prevent startup
  problems.
  - The Witcher 3: hid Wine exports to restore graphics features disabled by the game's Wine
  detection.
  - Added or updated fixes for A Way Out, Way of the Samurai 4, Ceville, Kanvas Launcher and
  the original Call of Duty's non-Steam release.
  - Updated the UMU database and fixed the unzip dependency URL.

  ## Other Changes
  - Added opt-in Bluetooth LE support for applications such as Zwift and Rouvy using
  `PROTON_ENABLE_WINEBTH=1`.
  - Fixed unsafe timing-source selection, process-exit hangs, Richard Burns Rally's exit
  crash, and serial-port probing that disrupted Sinden lightguns.
  - Added SHA-256 certificate-property support for MTA and corrected incomplete TLS-record
  handling.
  - Restored ARM64 DXVK-NVAPI builds, enabled FEX disk caching by default, and updated
  upstream game/launcher compatibility fixes.
  - Expanded controller documentation and replaced obsolete RDNA3-specific FSR4 guidance with
  `PROTON_FSR4_UPGRADE`.



  --edit-- 
  
  marking pre-release -- need to fix aarch64 build

## GE-Proton11-7

## 1. Wine-Wayland Child-Process Rendering

### Expanded and Rebased Wine-Wineland Integration

Imported additional cross-process DMA-BUF, Vulkan, EGL/OpenGL, and child-window composition fixes from **Erhan Bilgili / nanomatters**, preserving author headers and source references. This extends the child-process rendering already present in 11-6; it is not its initial introduction.

The additions cover producer/consumer lifecycle management, attachment and replacement ordering, presentation geometry, linear DMA-BUF fallback, configure completion, popup handling, minimized/hidden windows, and toplevel sizing. The resulting child-rendering series contains 85 numbered patches, including GE follow-ups and adaptations from other authors. [Import/rebase commit](https://github.com/GloriousEggroll/proton-ge-custom/commit/45ec34f4), [source and integration notes](https://github.com/GloriousEggroll/proton-ge-custom/blob/GE-Proton11-7/patches/wine-hotfixes/wineland-child-rendering/README.md).

Specific EGL fixes retire stale frame callbacks after detach/reattach, defer ordinary swaps without a live toplevel, avoid applying both native EGL throttling and Wine's manual throttling, recreate EGL surfaces after role transitions, and supply a fallback context when applications release their WGL context before `SwapBuffers`. The fallback-context adaptation credits **Paul Gofman**.

### Purple Launcher and Embedded Games

- **NCSOFT Purple navigation/render stalls:** fixed the class of failures where login or game-selection content appeared only after maximizing, restoring, or moving the window. The final work coordinates native presenters per HWND, retires background Vulkan probe presenters locally, and preserves GDI content over native rendering. This avoids letting an unrelated probe take over or stall the actual display surface. Earlier unsuccessful iterations were superseded. [Final rendering fix](https://github.com/GloriousEggroll/proton-ge-custom/commit/b4f64ae9), [preceding integration](https://github.com/GloriousEggroll/proton-ge-custom/commit/6bf1e672). The user confirmed the launcher-rendering fix.
- **Lineage II game running without a visible window:** added presenter coordination and changed the Wayland event dispatcher to use a system-thread lifecycle. System-thread support includes work credited to **Alexandre Julliard** and **M0n7y5**, with GE integration and follow-ups. [Commit](https://github.com/GloriousEggroll/proton-ge-custom/commit/6bc30234). Later fixes ensure system threads do not keep a process alive after its last user thread exits.
- **Forza Horizon 5 login and black-screen failures:** restored the cross-process rendering path needed by its WebView2 login UI, kept unwanted background windows unmapped on wlroots/X11, and added cross-process selected-cursor handling for child login windows. The old FH5 `noopwr` exception was removed. [Commit](https://github.com/GloriousEggroll/proton-ge-custom/commit/16a62e92), [issue #459](https://github.com/GloriousEggroll/proton-ge-custom/issues/459). The session confirmed the menu and login window displaying; the commit also addresses the subsequently reported missing cursor.
- **Marvel Rivals launcher flicker:** DXVK now retains its swapchain and last frame on transient `VK_NOT_READY` / `VK_TIMEOUT`, retrying on a later acquire rather than continually recreating the swapchain. This accommodates the managed child producer's nonblocking backpressure. It also fixes fresh-swapchain pending-state and fence bookkeeping. [Commit](https://github.com/GloriousEggroll/proton-ge-custom/commit/433e61b8). **Included, but the patch notes still require runtime retesting.**

### Black Screens, Workspaces, and Surface Lifetime

- Fixed opaque child surfaces being obscured by their backing windows, distinguished actual GDI overlays from backing SHM, and corrected opaque-content geometry classification. This addresses Hyprland black screens and the related workspace-following behavior. [Initial fix](https://github.com/GloriousEggroll/proton-ge-custom/commit/2ffdc134), [workspace fix](https://github.com/GloriousEggroll/proton-ge-custom/commit/6816728c), [follow-up](https://github.com/GloriousEggroll/proton-ge-custom/commit/aac9f925), [issue #725](https://github.com/GloriousEggroll/proton-ge-custom/issues/725). The issue includes later NVIDIA/Hyprland confirmation, not just AMD reports.
- Improved opaque carrier surfaces to permit direct scanout. [Issue #734](https://github.com/GloriousEggroll/proton-ge-custom/issues/734) contains positive testing in Dead by Daylight and Lethal Company, but also a subsequent disappearing-window report. Do not describe every direct-scanout configuration as conclusively verified.
- Fixed output-removal locking/lifetime behavior that could deadlock the event thread after a monitor power cycle. [Commit](https://github.com/GloriousEggroll/proton-ge-custom/commit/53ed6068), [issue #731](https://github.com/GloriousEggroll/proton-ge-custom/issues/731).
- Removed user-lock/surface-update inversions, recovered presentation after surface transitions, and prevented background or replacement swapchains from prematurely destroying the selected presentation owner. These changes are shared infrastructure, not launcher-specific environment-variable workarounds.

## 2. Windowed, Fullscreen, Resize, and Cursor Fixes

| Game / behavior | Change and references |
| --- | --- |
| **Black Desert Online** | Multiple fixes for fullscreen, borderless, windowed transitions, transient hiding, sizing, and focus-loss behavior. The final focus-loss work includes DXVK and Wine game-specific handling; the generic DXGI option alone did not solve BDO. [#721](https://github.com/GloriousEggroll/proton-ge-custom/issues/721), [e99a95ca](https://github.com/GloriousEggroll/proton-ge-custom/commit/e99a95ca), [93a5b551](https://github.com/GloriousEggroll/proton-ge-custom/commit/93a5b551), [682c0499](https://github.com/GloriousEggroll/proton-ge-custom/commit/682c0499), [db69568d](https://github.com/GloriousEggroll/proton-ge-custom/commit/db69568d). |
| **Final Fantasy XIV** | Preserve fullscreen on focus loss instead of shrinking the game to its lower render resolution when clicking another monitor or Alt+Tabbing. Added DXGI `dxgi.keepFullscreenOnFocusLoss` behavior and appropriate compatibility handling. [#639](https://github.com/GloriousEggroll/proton-ge-custom/issues/639), [db69568d](https://github.com/GloriousEggroll/proton-ge-custom/commit/db69568d). |
| **Lineage II** | Corrected tiny/titlebar-only windows and fullscreen/windowed transitions, including Wayland's invisible-fullscreen failure. DXVK defers initial fullscreen for probe swapchains so launcher graphics probes do not resize/activate the wrong window. [d442b416](https://github.com/GloriousEggroll/proton-ge-custom/commit/d442b416). |
| **Lineage II splash and exit** | Clean up windows belonging to terminated threads so the splash closes; prevent waiting indefinitely on contended SRW locks during process exit so the game does not remain running. User confirmed both fixes. [8e700a08](https://github.com/GloriousEggroll/proton-ge-custom/commit/8e700a08), [663d91c6](https://github.com/GloriousEggroll/proton-ge-custom/commit/663d91c6). |
| **Aion** | Correct native resize/maximize notifications and presentation sizing, fixing drag-resize cursor mismatch and black rendering. Follow-up uses surface-local coordinates for pointer warps, fixing right-button camera movement resetting toward a top-down view. User confirmed resize and camera fixes. [80365ed3](https://github.com/GloriousEggroll/proton-ge-custom/commit/80365ed3). |
| **Civilization VI / D3D12** | Follow fullscreen client resizes in DXGI so mouse coordinates track resolution changes rather than retaining the previous fullscreen geometry. Reported on both XWayland and Wayland. [f9d23919](https://github.com/GloriousEggroll/proton-ge-custom/commit/f9d23919). |
| **Dragon Age: Inquisition** | Correct thin-border fullscreen geometry to remove the offset white border around the borderless window. [#570](https://github.com/GloriousEggroll/proton-ge-custom/issues/570), [8eaaed67](https://github.com/GloriousEggroll/proton-ge-custom/commit/8eaaed67). |
| **Painkiller Black Edition** | Refresh the D3D9 device-window handle on reset, fixing a tiny game window inside a black rectangle. Initially carried locally, then removed because the updated DXVK includes the fix. [#579](https://github.com/GloriousEggroll/proton-ge-custom/issues/579), [initial patch](https://github.com/GloriousEggroll/proton-ge-custom/commit/4bfa5a97), [local patch removal](https://github.com/GloriousEggroll/proton-ge-custom/commit/a8c3f806). Upstream implementation: **WinterSnowfall**, [DXVK 6bc6d9ec](https://github.com/doitsujin/dxvk/commit/6bc6d9ec). |

## 3. DS5 / DualSense and Other Controller Fixes

- **New Sony-to-XInput game defaults:** Capcom Fighting Collection, Capcom Fighting Collection 2, MARVEL vs. CAPCOM Fighting Collection: Arcade Classics, Street Fighter 30th Anniversary Collection, and Tetris Effect: Connected. **btegs**, [PR #726](https://github.com/GloriousEggroll/proton-ge-custom/pull/726), [merge](https://github.com/GloriousEggroll/proton-ge-custom/commit/27c6b8d3). Tetris's earlier DS4-spoof change was superseded by the final XInput setting.
- **eFootball:** enable the Sony HIDRAW XInput compatibility path for DS4/DS5. [5991b9be](https://github.com/GloriousEggroll/proton-ge-custom/commit/5991b9be), [#756](https://github.com/GloriousEggroll/proton-ge-custom/issues/756).
- **Dragon Age: Inquisition:** enable the same XInput path and remove the older game patch it replaces. [57cfd72c](https://github.com/GloriousEggroll/proton-ge-custom/commit/57cfd72c).
- **Grandia, Grandia II, and Lunar:** replace DS4 identity-generation spoofing with Sony XInput plus the Steam Input fallback. [cb77b502](https://github.com/GloriousEggroll/proton-ge-custom/commit/cb77b502).
- **VitaPad:** wired VitaPad is exposed as a DS4 by default, not through a new opt-in. Translate its actual seven-byte input report, including sticks, face buttons, D-pad, digital triggers, and rear-touch button mappings. Unsupported rumble/gyro/touch features are not invented. Requires host HIDRAW access; the distributed VitaPad v2.0.0 protocol is the supported mapping. [197f299d](https://github.com/GloriousEggroll/proton-ge-custom/commit/197f299d), [#691](https://github.com/GloriousEggroll/proton-ge-custom/issues/691). Protocol credit: **carlelieser**, with mapping corroboration from **deadbeef7**.
- Rebased the existing Sony audio/haptics/hotplug stack against current Wine, retaining behavior and removing an overlapping hotplug patch already supplied upstream. [2bad9078](https://github.com/GloriousEggroll/proton-ge-custom/commit/2bad9078), [rebase notes](https://github.com/GloriousEggroll/proton-ge-custom/blob/GE-Proton11-7/patches/wine-hotfixes/wine-wayland/README.md).

## 4. Video Playback Fixes

| Area | Fix, attribution, and tracking |
| --- | --- |
| **Source Reader premature EOF** | Drain Media Foundation transforms on demand before reporting end-of-stream; retain buffered output and respect downstream backpressure, including final WMA samples. Patch author **atty303**, integrated and subsequently rebased by GE. [35b03da1](https://github.com/GloriousEggroll/proton-ge-custom/commit/35b03da1), [#719](https://github.com/GloriousEggroll/proton-ge-custom/issues/719). |
| **Grandia II resurrection freeze** | Preserve natural presentation completion and serialize a replay request against the previous presentation's sink/source drain. This fixes a successful-but-no-op replay at EOF after the resurrection clip, rather than adding a game timer or skipping the movie. [cb77b502](https://github.com/GloriousEggroll/proton-ge-custom/commit/cb77b502), [#739](https://github.com/GloriousEggroll/proton-ge-custom/issues/739). |
| **The Witch's Love Diary opening** | Implement Quartz's RGB Color Space Converter and allow QASF to negotiate compressed ASF audio/video with downstream WMA/WMV decoder DMOs. Includes format validation and regression coverage; decoded formats remain preferred for existing automatic graphs. [3f1fa725](https://github.com/GloriousEggroll/proton-ge-custom/commit/3f1fa725), [#755](https://github.com/GloriousEggroll/proton-ge-custom/issues/755). |
| **Call of Duty: Black Ops III cutscenes** | Negotiate coded H.264 NV12 dimensions consistently, including 1920x1088 backing storage for a 1920x1080 visible frame. Corrects chroma offsets/sample lengths implicated in the green strip and corrupted picture, while preserving the visible aperture. [4459c577](https://github.com/GloriousEggroll/proton-ge-custom/commit/4459c577), [#771](https://github.com/GloriousEggroll/proton-ge-custom/issues/771). |
| **Media stack maintenance** | Rebase the existing FFmpeg/winedmo, Media Foundation, DirectShow, audio, and HLS work against updated Wine without reinstating Wine-GStreamer. [aab64e71](https://github.com/GloriousEggroll/proton-ge-custom/commit/aab64e71). |

## 5. Steam Overlay

- **Cursor restoration after closing:** refresh the game's cursor state when leaving the overlay instead of leaving an unwanted desktop cursor over gameplay until an Alt+Tab. Reproduced with Marvel Rivals. [55957c05](https://github.com/GloriousEggroll/proton-ge-custom/commit/55957c05), [#724](https://github.com/GloriousEggroll/proton-ge-custom/issues/724). The user confirmed it after selecting the correct test build.
- **Fractional-scaling coordinates:** add fractional-scale protocol handling and translate between Wayland logical coordinates and the overlay's pixel coordinates. This fixes the mismatch where the overlay looked scaled correctly but its mouse hit targets still behaved as though the desktop were unscaled 2160p. [8ba3d8e9](https://github.com/GloriousEggroll/proton-ge-custom/commit/8ba3d8e9), [#717](https://github.com/GloriousEggroll/proton-ge-custom/issues/717); #728 was a duplicate.
- **Focus restoration and Steam Input identity:** use a separate root-level X11 `InputOnly` focus window instead of focusing the renderer's `InputOutput` drawable, which could cause Mutter to deactivate the native Wayland game. On seats with a keyboard, keyboard focus now governs bridge focus rather than mouse hover keeping an inactive game marked focused. Shared by the Vulkan and native EGL paths. [fb769bc5](https://github.com/GloriousEggroll/proton-ge-custom/commit/fb769bc5), [#754](https://github.com/GloriousEggroll/proton-ge-custom/issues/754).
- **VRR and flickering:** retain the presentation owner between swapchains rather than tearing it down during transient replacements. This complements the focus fix. [cf707135](https://github.com/GloriousEggroll/proton-ge-custom/commit/cf707135), [#753](https://github.com/GloriousEggroll/proton-ge-custom/issues/753), [#754](https://github.com/GloriousEggroll/proton-ge-custom/issues/754). Both discussions contain successful retests, including after the component rebase.
- **Related layered-overlay fix, not exclusively Steam:** make `WINE_LAYERED_OVERLAY_INPUT_SHAPE=0` genuinely click-through for transparent ALPHA-mode windows rather than leaving a full-window input sink. SHAPE mode is unchanged. **Thaylor Santos / thaylorz**, [PR #760](https://github.com/GloriousEggroll/proton-ge-custom/pull/760), [d6a21ffd](https://github.com/GloriousEggroll/proton-ge-custom/commit/d6a21ffd); addresses symptoms reported in [#752](https://github.com/GloriousEggroll/proton-ge-custom/issues/752).
- **Screenshot/focus crash report:** #749's null-output-pointer Wayland window-state callback fault was identified as covered by the earlier state-update fix, [2ffdc134](https://github.com/GloriousEggroll/proton-ge-custom/commit/2ffdc134). The report also contained `VK_ERROR_DEVICE_LOST`; closing it does not prove every possible screenshot-related GPU fault fixed. [#749](https://github.com/GloriousEggroll/proton-ge-custom/issues/749).

## 6. Protonfixes and UMU Database

| Change | Author | Commit / merged PR |
| --- | --- | --- |
| **Dark Souls: Prepare to Die Edition:** stop unconditionally installing/forcing native `dinput8`. Use native,builtin only when a game-local DSfix `dinput8.dll` actually exists; otherwise prefer builtin, including repairing the saved override. Resolves the confirmed cause of [GE #737](https://github.com/GloriousEggroll/proton-ge-custom/issues/737). | GloriousEggroll | [19cbf11](https://github.com/Open-Wine-Components/umu-protonfixes/commit/19cbf11), direct commit. |
| **Tom Clancy's Rainbow Six, GOG:** set the required Windows 98 version behavior and native,builtin `winmm` for music; account for 64-bit prefixes. | JellyDude / SinnohConfirmed | [PR #627](https://github.com/Open-Wine-Components/umu-protonfixes/pull/627), [merge 0e14fd8](https://github.com/Open-Wine-Components/umu-protonfixes/commit/0e14fd8). |
| **SP-Tushonka:** install the .NET Desktop 9 runtime for the mod launchers, configure `winhttp` and `version` overrides, and disable X11 TakeFocus to address keyboard focus after Alt+Tab. Includes the SPT 5 follow-up. | MadByte / MadByteDE | [PR #629](https://github.com/Open-Wine-Components/umu-protonfixes/pull/629), [merge 2059601](https://github.com/Open-Wine-Components/umu-protonfixes/commit/2059601). |
| **Winetricks subproject:** `5a59ea0` to `f3890f6`. | dependabot | [PR #630](https://github.com/Open-Wine-Components/umu-protonfixes/pull/630), [merge 7735822](https://github.com/Open-Wine-Components/umu-protonfixes/commit/7735822). |
| **procps-ng subproject:** `66b48a3` to `9b60249`. | dependabot | [PR #633](https://github.com/Open-Wine-Components/umu-protonfixes/pull/633), [merge 070f05e](https://github.com/Open-Wine-Components/umu-protonfixes/commit/070f05e). |
| **UMU database:** updated `8297d420` to `f7229bcf`, including the corresponding Rainbow Six and SP-Tushonka identifiers. | JellyDude / SinnohConfirmed; MadByte / MadByteDE; integration by GloriousEggroll | [database PR #152](https://github.com/Open-Wine-Components/umu-database/pull/152), [database PR #154](https://github.com/Open-Wine-Components/umu-database/pull/154), [protonfixes update 27f5c70](https://github.com/Open-Wine-Components/umu-protonfixes/commit/27f5c70). |

## 7. Additional Fixes and Integration

### Mono, Launchers, Authentication, and Installers

- **Purple without Winetricks .NET 4.8:** teach Mono to distinguish explicit zero FieldRVA entries from missing field data and preserve by-reference TypeSpec signatures in reflection. Add Wine's missing SQM machine identifier while ensuring fresh prefixes receive distinct values. These address separate startup exceptions rather than suppressing them. [e5d50b87](https://github.com/GloriousEggroll/proton-ge-custom/commit/e5d50b87). Wine-Mono preparation/build integration now extracts a clean source tree, applies patches, and rebuilds the affected runtimes; cached source archives are reused without a checksum pass, as requested. Historical README validation notes are not a claim that every WPF feature is supported.
- **SP Football Life / eFootball Settings.exe:** resolve unspecified icon dimensions before choosing an icon frame, avoiding `System.Drawing.Icon` selecting a malformed large frame and aborting startup. Rebuild and package the affected `System.Drawing` class library. [9acec1ec](https://github.com/GloriousEggroll/proton-ge-custom/commit/9acec1ec), [build integration](https://github.com/GloriousEggroll/proton-ge-custom/commit/3d6a8897), [#675](https://github.com/GloriousEggroll/proton-ge-custom/issues/675). The patch includes regression fixtures; the source notes do not establish a completed end-to-end runtime test for every Settings.exe variant.
- **Purple authentication / SWTOR launcher and installer:** correct PFX machine-keyset/provider information, choose the actual container key spec, reject unsupported NCRYPT-only private-key acquisition, and pump thread user messages during synchronous URLMon binding. Restore these patches to prep after they were accidentally omitted during a rebase. [f4f8507c](https://github.com/GloriousEggroll/proton-ge-custom/commit/f4f8507c), [dde9418a](https://github.com/GloriousEggroll/proton-ge-custom/commit/dde9418a), [f0c72c6e](https://github.com/GloriousEggroll/proton-ge-custom/commit/f0c72c6e), [#722](https://github.com/GloriousEggroll/proton-ge-custom/issues/722).
- **VC++ 2005/2008 runtime installation:** make the relevant WinSxS runtime DLLs replaceable instead of leaving them as read-only linked files. Addresses `vcrun2008` installation, not an unsupported claim that every redistributable problem has the same cause. [152c53f5](https://github.com/GloriousEggroll/proton-ge-custom/commit/152c53f5), [#705](https://github.com/GloriousEggroll/proton-ge-custom/issues/705).
- **Warcraft III: Reforged authentication:** support modern and legacy `CERT_CHAIN_ENGINE_CONFIG` layouts without dropping existing exclusive-root semantics. Addresses the misleading "check your VPN" login error. **Stathis Papadopoulos / Statharas**, [PR #765](https://github.com/GloriousEggroll/proton-ge-custom/pull/765), [507af3e4](https://github.com/GloriousEggroll/proton-ge-custom/commit/507af3e4), [#763](https://github.com/GloriousEggroll/proton-ge-custom/issues/763). Backports credit **Hans Leidekker** and **Yuxuan Shui**; the additional compatibility/test patch records **Codex** as its author. The submitted PR's documentation reports a completed build, ABI probes, trust-regression checks, and successful user authentication; those were not rerun for this summary.

### Game Compatibility and Stability

- **Diablo IV periodic freezes:** refresh cached power status asynchronously so battery monitoring cannot repeatedly block game threads. [421391b7](https://github.com/GloriousEggroll/proton-ge-custom/commit/421391b7).
- **Hades native Vulkan:** restrict the extra-swapchain-image workaround to DOOM, then use supported per-present-mode three-image capabilities on Wayland instead of incompatible legacy limits. [798d767f](https://github.com/GloriousEggroll/proton-ge-custom/commit/798d767f), [2e7dfa89](https://github.com/GloriousEggroll/proton-ge-custom/commit/2e7dfa89).
- **Path of Exile / Path of Exile 2 native Vulkan:** extend that gated three-image compatibility path to avoid the startup "unsupported backbuffer image count" failure. Uses actual host capabilities, excludes DXVK/VKD3D instances, and does not hide real swapchain images. [d8522c3c](https://github.com/GloriousEggroll/proton-ge-custom/commit/d8522c3c).
- **DOOM Eternal HDR flicker:** allow safe reuse of an idle cached Vulkan client surface even while the application retains references to old VkSurfaces. Keep the attachment stable unless the actual role/parent changes, preserving DMA-BUF feedback and avoiding repeated surface replacement. Retain isolation for other applications' probe surfaces. [1c5199e7](https://github.com/GloriousEggroll/proton-ge-custom/commit/1c5199e7), adapting **Etaash Mathamsetty's** caching work. The patch explicitly calls for runtime retesting.
- **Forza Horizon 6 startup:** keep builtin `amd_ags_x64` selection ahead of the native-version heuristic. [910e88f7](https://github.com/GloriousEggroll/proton-ge-custom/commit/910e88f7), [d80450dc](https://github.com/GloriousEggroll/proton-ge-custom/commit/d80450dc), [#730](https://github.com/GloriousEggroll/proton-ge-custom/issues/730). Its child-window black-screen work is covered above.
- **The Witcher 3 DX12 startup:** temporarily patched the VKD3D-Proton optimized raw-buffer UAV clear regression, then removed the local patch after updating to an upstream fixed version. [62fce828](https://github.com/GloriousEggroll/proton-ge-custom/commit/62fce828), [removal 145bfdee](https://github.com/GloriousEggroll/proton-ge-custom/commit/145bfdee), [#720](https://github.com/GloriousEggroll/proton-ge-custom/issues/720).
- **AI LIMIT DX12 black screen:** narrowly scoped compatibility handling lets the inspected UnityPlayer build reuse existing DXBC compute variants when the game has no DX12 variant. Keeps the DX12 device and does not modify installed game files; unknown module versions are left untouched. [12450e41](https://github.com/GloriousEggroll/proton-ge-custom/commit/12450e41), [#736](https://github.com/GloriousEggroll/proton-ge-custom/issues/736). Rendering restoration was demonstrated during diagnosis; the Wine-hook patch itself notes further validation with original assets.
- **Max Payne new-game crash:** add CPU-detection compatibility handling. [f44cb95e](https://github.com/GloriousEggroll/proton-ge-custom/commit/f44cb95e). Distinct from the already-upstreamed intro-video issue [#607](https://github.com/GloriousEggroll/proton-ge-custom/issues/607).
- **Return to Krondor text:** correct text bitmap readback. [072d46e7](https://github.com/GloriousEggroll/proton-ge-custom/commit/072d46e7), [#587](https://github.com/GloriousEggroll/proton-ge-custom/issues/587). Its intro-video fix was June's `658ac276`, before this range.
- **NASCAR 25:** add compatibility changes for the updated game's startup/protector failure. **619 Motorsports**, [3333403d](https://github.com/GloriousEggroll/proton-ge-custom/commit/3333403d), [PR #747](https://github.com/GloriousEggroll/proton-ge-custom/pull/747).
- **Space Marine 2 EAC startup:** recognize EOS/EAC launcher executable names properly. [c678c99d](https://github.com/GloriousEggroll/proton-ge-custom/commit/c678c99d), related [#740](https://github.com/GloriousEggroll/proton-ge-custom/issues/740). This is launcher compatibility, not disabling anti-cheat.

### General Wine, Input, and Launcher Behavior

- **Clipboard:** backport **Aaron Yourk's** OLE32 stale-handle fix and tests, addressing long-standing copy/paste failures including Space Engineers. [7d669f75](https://github.com/GloriousEggroll/proton-ge-custom/commit/7d669f75), [GE #531](https://github.com/GloriousEggroll/proton-ge-custom/issues/531), [Wine MR !10889](https://gitlab.winehq.org/wine/wine/-/merge_requests/10889).
- **Wayland keyboard layout:** follow the compositor-provided keymap rather than using an incorrect inferred layout. Reporter confirmed the fix with Wayland enabled. [1e1016bf](https://github.com/GloriousEggroll/proton-ge-custom/commit/1e1016bf), [#309](https://github.com/GloriousEggroll/proton-ge-custom/issues/309).
- **UMU / lsteamclient:** disable `lsteamclient` for UMU launches unless `UMU_USE_STEAM=1` is explicitly set; correct the earlier inverted behavior. [facd70e7](https://github.com/GloriousEggroll/proton-ge-custom/commit/facd70e7). Also return a normal initialization failure if native steamclient cannot be loaded rather than asserting, including affected Faugus/Winetricks prefix-creation paths. [7e719edb](https://github.com/GloriousEggroll/proton-ge-custom/commit/7e719edb), reported separately in the [#721 discussion](https://github.com/GloriousEggroll/proton-ge-custom/issues/721#issuecomment-5636768298).
- **QueryPerformanceCounter:** add a user-mode TSC fast path. **Haeris31**, [PR #759](https://github.com/GloriousEggroll/proton-ge-custom/pull/759), [d3642203](https://github.com/GloriousEggroll/proton-ge-custom/commit/d3642203). GE's [7a3a89fe](https://github.com/GloriousEggroll/proton-ge-custom/commit/7a3a89fe) excludes ARM64EC from x86-only code, fixing the reported ARM build failure. Do not generalize an individual benchmark to all games.
- **Serial devices:** implement `IOCTL_SERIAL_GET_DTRRTS`. **Haeris31**, [PR #761](https://github.com/GloriousEggroll/proton-ge-custom/pull/761), [077ee215](https://github.com/GloriousEggroll/proton-ge-custom/commit/077ee215).
- **Low-latency layer packaging:** use a relative library path, integrate reset/patch preparation, and document `LOW_LATENCY_LAYER`. **Tariq Alashaikh / sleepytariq**, [PR #742](https://github.com/GloriousEggroll/proton-ge-custom/pull/742), [PR #758](https://github.com/GloriousEggroll/proton-ge-custom/pull/758).

### Rebase and Upstream Proton Integration

Updated Wine bleeding-edge and rebased EM-11, child rendering, video, controller, staging, game, Steam client, WineOpenXR, and OptiScaler patches. New EM-11 imports include output enter/leave positioning, image-description lifetime/color handling, size hints, wl_output v4, activation tokens, owner hints, and Vulkan structure-generation corrections. [5b5dd445](https://github.com/GloriousEggroll/proton-ge-custom/commit/5b5dd445), [integration notes](https://github.com/GloriousEggroll/proton-ge-custom/blob/GE-Proton11-7/patches/wine-hotfixes/wine-wayland/README.md).

Additional Valve Proton cherry-picks:

| Change | Author | Reference |
| --- | --- | --- |
| Recognize `steam2ea://` launches | Paul Gofman | [e715b7a4](https://github.com/GloriousEggroll/proton-ge-custom/commit/e715b7a4) |
| Link host Steam `appcache` into the prefix | Paul Gofman | [ce2316af](https://github.com/GloriousEggroll/proton-ge-custom/commit/ce2316af) |
| Limit address space for Ragnarok: The New World | Paul Gofman | [6a2b700c](https://github.com/GloriousEggroll/proton-ge-custom/commit/6a2b700c) |
| Add `dxvk-igdext` and install `igdext64.dll` | Damian Tomczak | [aacc7084](https://github.com/GloriousEggroll/proton-ge-custom/commit/aacc7084) |
| Clarify host/prefix Steam path variable names | Arkadiusz Hiler | [f1fa7f70](https://github.com/GloriousEggroll/proton-ge-custom/commit/f1fa7f70) |
| Wine-Mono 11.2.0 to 11.3.0, via 11.2.1 | Esme Povirk | [ed769973](https://github.com/GloriousEggroll/proton-ge-custom/commit/ed769973), [b8686367](https://github.com/GloriousEggroll/proton-ge-custom/commit/b8686367) |
| Xalia 0.4.9 to 0.5.0; use Mono SDL3; ARM64 package selection | Esme Povirk | [932f43f6](https://github.com/GloriousEggroll/proton-ge-custom/commit/932f43f6), [8325d91a](https://github.com/GloriousEggroll/proton-ge-custom/commit/8325d91a), [279e8c57](https://github.com/GloriousEggroll/proton-ge-custom/commit/279e8c57) |
| Follow-up Xalia build integration repair | GloriousEggroll | [75d3ee48](https://github.com/GloriousEggroll/proton-ge-custom/commit/75d3ee48) |
| Lucida Console replacement font | Bernhard Kölbl | [7eb004f8](https://github.com/GloriousEggroll/proton-ge-custom/commit/7eb004f8) |
| Source Han Sans 2.005, directory reorganization, Microsoft YaHei Bold replacement | Zhiyi Zhang | [82d92555](https://github.com/GloriousEggroll/proton-ge-custom/commit/82d92555), [99f48c37](https://github.com/GloriousEggroll/proton-ge-custom/commit/99f48c37), [4558106a](https://github.com/GloriousEggroll/proton-ge-custom/commit/4558106a) |

Dependency updates:

| Component | 11-6 | Current / 11-7 | Upstream history |
| --- | --- | --- | --- |
| Wine | `9358696f` | `46b29104` | [Compare](https://github.com/ValveSoftware/wine/compare/9358696fe9a2261329f4a83aa6a65fd436106154...46b29104e3741fe23bf5e2547196a253aab88c89) |
| DXVK | `70d7508c` | `60193094` | [Compare](https://github.com/doitsujin/dxvk/compare/70d7508c01201ed3d4bfb33da42ba834eafe3857...601930949d111edbbcf9dd463948426d9f8f6ddd) |
| VKD3D-Proton | `c9c6bf2e` | `af89350c` | [Compare](https://github.com/HansKristian-Work/vkd3d-proton/compare/c9c6bf2e9c18252dce304272e7ea47d524287b6c...af89350cc2eacd9da2293fbae96bd9ab4987c9bb) |
| VKD3D | `5c7c68ba` | `84a77b43` | [Repository](https://gitlab.winehq.org/wine/vkd3d) |
| DXVK-NVAPI | `d102231d` | `fd105c0d` | [Compare](https://github.com/jp7677/dxvk-nvapi/compare/d102231de42d64fe914f99a9a55a66029902cb59...fd105c0d07f4531169eba4d1d1eaa25f78a416a2) |
| D7VK | `ce4a3494` | `d6faa064` | [Compare](https://github.com/WinterSnowfall/d7vk/compare/ce4a34948b72b1c6b27576e04a0f22ae155d674c...d6faa06439eb097783dee27fb2b5d1cf3bb1b335) |
| FEX | `fd180a16` | `82510eb4` | [Compare](https://github.com/FEX-Emu/FEX/compare/fd180a16d325dda21a04164f0664a0d177729810...82510eb452b258959ef982be58a9c3c1bafc82a4) |
| DXVK-IGD Extension | Not bundled | `a2aa5a2e` | [Repository](https://github.com/GameTechDev/dxvk-igdext) |

## 8. Merged GE Pull Requests

| PR | Contributor | Change | Merge commit |
| --- | --- | --- | --- |
| [#726](https://github.com/GloriousEggroll/proton-ge-custom/pull/726) | btegs | Sony XInput game defaults | [27c6b8d3](https://github.com/GloriousEggroll/proton-ge-custom/commit/27c6b8d3) |
| [#742](https://github.com/GloriousEggroll/proton-ge-custom/pull/742) | Tariq Alashaikh / sleepytariq | Low-latency layer path/prep integration | [dd925347](https://github.com/GloriousEggroll/proton-ge-custom/commit/dd925347) |
| [#747](https://github.com/GloriousEggroll/proton-ge-custom/pull/747) | 619 Motorsports | NASCAR 25 compatibility | [ad03b477](https://github.com/GloriousEggroll/proton-ge-custom/commit/ad03b477) |
| [#758](https://github.com/GloriousEggroll/proton-ge-custom/pull/758) | Tariq Alashaikh / sleepytariq | LOW_LATENCY_LAYER documentation | [37ad64b5](https://github.com/GloriousEggroll/proton-ge-custom/commit/37ad64b5) |
| [#759](https://github.com/GloriousEggroll/proton-ge-custom/pull/759) | Haeris31 | User-mode QPC | [e4ea41aa](https://github.com/GloriousEggroll/proton-ge-custom/commit/e4ea41aa) |
| [#760](https://github.com/GloriousEggroll/proton-ge-custom/pull/760) | Thaylor Santos / thaylorz | Layered-overlay click-through | [aca3f59b](https://github.com/GloriousEggroll/proton-ge-custom/commit/aca3f59b) |
| [#761](https://github.com/GloriousEggroll/proton-ge-custom/pull/761) | Haeris31 | Serial DTR/RTS ioctl | [0b8c4d30](https://github.com/GloriousEggroll/proton-ge-custom/commit/0b8c4d30) |
| [#765](https://github.com/GloriousEggroll/proton-ge-custom/pull/765) | Stathis Papadopoulos / Statharas | Warcraft III certificate-chain compatibility | [a16b25e5](https://github.com/GloriousEggroll/proton-ge-custom/commit/a16b25e5) |


## GE-Proton11-6

  Wine-Wayland Changes

  - Updated the Wine bleeding-edge base twice and imported/rebased the latest EM11 Wine-Wayland series: 3e5f91eb
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/3e5f91eb114f17d81eef001d3bcee0e69243bb00), 0c63e181
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/0c63e18158bb5316c2b7eec210b7c85157870920), 061e2df3
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/061e2df331dc1e035ecc62d0ea5ad0aec90ee6e1), 09b1a374
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/09b1a3747e3f6ad0b32d6de676a1aa1c804fe237). Original EM11/Wine authorship remains preserved in each patch.

  - Imported Wine-Wineland’s 58-patch cross-process DMA-BUF child-rendering series in eb556a34
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/eb556a3470b02a8c2745abf167dd0601a8d3e89a). This covers GDI, OpenGL and Vulkan child windows, CEF launchers, popups, menus,
    clipping, shaped windows, frame throttling and producer lifecycle.

  - That series is primarily by Erhan Bilgili (nanomatters). It includes a present-wait follow-up by Etaash Mathamsetty, a fallback-context change based on work by Paul Gofman, and final
    integration fixes by Thomas Crider (GloriousEggroll).

  - Added StatusNotifierItem tray icons and native context menus from Erhan Bilgili, plus host desktop notifications and edge placement: f6424475
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/f64244754aa0c0e1830f046282b9a098617e1289), with corrected credit in 4334eeec
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/4334eeeca8fb44d4850320d70a99c41285f0a802).

  - Enabled simultaneous availability of winewayland.drv and winex11.drv, selected per process through WINE_GRAPHICS_DRIVER. Added PROTON_USE_X11_EXCLUSIVE for user-selected X11 executables.
    Native child rendering later superseded the broad launcher fallback and removed obsolete --in-process-gpu workarounds in 326b36f3
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/326b36f3b422a3e145c2fb602c4cddbf2f97d053).

  - Fixed unsupported DDB cursor conversion and Steam desktop virtual-controller filtering in 0a9c71a0
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/0a9c71a0635b4ce9c84e1c630bacfc620554093b).

  - Removed a redundant packed-code split lock that delayed Ubisoft Connect startup by minutes: 80261c9d
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/80261c9d617391a33eec877b93353db54b933d9e).

  - Closed: #696 Deadlock cursor (https://github.com/GloriousEggroll/proton-ge-custom/issues/696) via 0a9c71a0; #706 launcher rendering
    (https://github.com/GloriousEggroll/proton-ge-custom/issues/706) via f6424475, subsequently replaced by native child rendering in eb556a34.

  PS5 Controller Changes

  - Reworked DualShock 4, DualSense and DualSense Edge audio/haptic routing, endpoint identity, profile switching and hotplug lifecycle.
  - Added reliable Death Stranding Director’s Cut BB audio, haptics, adaptive triggers and environmental controller effects, then extended the path to Death Stranding 2: deddac88
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/deddac88465a7ce94af17bfe2e70718ac040764e), ce9e5f73
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/ce9e5f739400e2e1e58d4eec1a58212d2ac45d0c), a8c99cea
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/a8c99cea57d2b8181b14a094f9bc4808b6e1fbd6).

  - Fixed controller audio and haptics across Direct/Default profile transitions and prevented Wine from forcing a profile after reconnect: 8acb1f8d
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/8acb1f8d3f64062055b5ec78879d5f369892a409), 196d71dc
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/196d71dce8e4f82835b27979aff19333a7e071e9) for #697 (https://github.com/GloriousEggroll/proton-ge-custom/issues/697).

  - Fixed simultaneous-controller publication and routed speaker effects to the physical controller generating the action: 35298cb1
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/35298cb1fd1376ca96430c52d53b965da842dacb), 241ad98c
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/241ad98c33281257d8f179754727f7f2addd7680). This closed #702 (https://github.com/GloriousEggroll/proton-ge-custom/issues/702).

  - Added DS4-v2-to-DS4-v1 spoofing, including direct DS5/Edge-to-DS4-v1 behavior: 251f376c (https://github.com/GloriousEggroll/proton-ge-custom/commit/251f376cc735db513fe1b541f36d772c93ca879f),
    resolving #699 (https://github.com/GloriousEggroll/proton-ge-custom/issues/699).

  - Generalized hatswitch and XInput translation based on foriequal0’s #700 proposal (https://github.com/GloriousEggroll/proton-ge-custom/issues/700): 0fdd9b74
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/0fdd9b74b7fad38fb1c483d74efc738bb02c9e59).

  - Expanded standalone Steam Input fallback support for Horizon Zero Dawn and God of War Ragnarok, including native-Steam-Input gating, controller-profile detection and hotplug updates: 45fd5aff
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/45fd5affd90d6c38c860a8f2fad9b27e07fc53fc).

  - Added/fixed presets for Detroit, RDR2, Death Stranding, God of War, HZD, Dune Awakening, Grandia I/II, Lunar, Crash, A Hat in Time, Yakuza 0, Wolfenstein II, Batman Arkham Knight, Little
    Nightmares, Spyro, Greedfall, Dark Souls Remastered, Sekiro, RE Revelations 2, SF6, Monster Hunter Rise and Lightning Returns.

  - Closed: #689 Sekiro (https://github.com/GloriousEggroll/proton-ge-custom/issues/689) via 6b00f049
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/6b00f049dd6ae94f60b9364fe1557a59a0eaf458); #704 Lightning Returns (https://github.com/GloriousEggroll/proton-ge-custom/issues/704)
    via 6efe1e2e (https://github.com/GloriousEggroll/proton-ge-custom/commit/6efe1e2ed5ef48d20bfb4c563b439baee5bc4046); #714 Dark Souls Remastered
    (https://github.com/GloriousEggroll/proton-ge-custom/issues/714) via bf13e556 (https://github.com/GloriousEggroll/proton-ge-custom/commit/bf13e556a1d54c9469b9badfd7ef670301576ff2).

  - Controller preset contributors: Ritaku02 through PR #701 (https://github.com/GloriousEggroll/proton-ge-custom/pull/701), and cocsolvi for RDR2 through PR #688
    (https://github.com/GloriousEggroll/proton-ge-custom/pull/688).

  Video Rework Changes

  - Added correct MFT drain completion, callbacks outside the sink lock, fragmented Annex-B H.264 assembly, allocator orientation handling and safe allocator shutdown.
  - Fixed #662 Lords of the Fallen (https://github.com/GloriousEggroll/proton-ge-custom/issues/662) via 00eb0cc3
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/00eb0cc3b697e65574eac6a5d1bb5bd8cf2bef60), #646 Grandia II (https://github.com/GloriousEggroll/proton-ge-custom/issues/646) via
    cf9d278e (https://github.com/GloriousEggroll/proton-ge-custom/commit/cf9d278eb38f45bc7bb0f6fd89393a55d538526e), #653 Girls’ Frontline 2
    (https://github.com/GloriousEggroll/proton-ge-custom/issues/653) via d2e8cc0c (https://github.com/GloriousEggroll/proton-ge-custom/commit/d2e8cc0c6bf6af0eda87365cf62d4968b13a4f85), and #606
    Ys: Memories of Celceta (https://github.com/GloriousEggroll/proton-ge-custom/issues/606) via e6e49177
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/e6e49177273ad6f97e1a7461e85ec51e63328992).

  - Fixed Grandia’s Sult Ruins video through H.264 display-dimension probing and discard-packet handling: 0cec7112
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/0cec711257644f796b820bd31d690ec5197cd9de).

  - Added progressive Googlevideo URL handling, live-HLS timestamp/range semantics, autoplay, scrub/pause correction, RGB32 alpha filling, cross-device frame transfer and system-memory live-video
    delivery for VRChat.

  - Final AVPro finite-video and livestream fix closed #682 (https://github.com/GloriousEggroll/proton-ge-custom/issues/682): 88af6673
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/88af667340f311b380357da1f46bb25e1ec30938). Earlier foundation: db7964a2
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/db7964a286f07c9fb9fdfee2d8265c7f931a554c), 966ad8be
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/966ad8be364a757dd9ba9c2c88c733e42091c84d).

  - Fixed the serial rtworkq item leak reported in #715 (https://github.com/GloriousEggroll/proton-ge-custom/issues/715): 96ff006b
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/96ff006b1f55aeac1e678955fcef6cb7b835af9e).

  - #703 Atomic Heart (https://github.com/GloriousEggroll/proton-ge-custom/issues/703) and #713 RoboCop (https://github.com/GloriousEggroll/proton-ge-custom/issues/713) were closed after
    latest-git validation; GitHub does not record narrower one-to-one commits. Their relevant generic fixes are the fragmented-H.264 work in d2e8cc0c and RGB32-alpha work introduced in db7964a2.

  Overlay Changes

  - Added Steam overlay support under Wine-Wayland, then moved Vulkan interception into a standalone vkroots implicit Vulkan layer: 2f8d3d2c
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/2f8d3d2c4489bdd8ae9c4d034b2a7ec52801c01f), 439a9368
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/439a9368dec9dbb2735b878de27223ea5332fca8).

  - Removed overlay-specific code from winewayland.drv and moved the shared focus/input bridge into lsteamclient, supporting both native Vulkan and native OpenGL without Zink: 9f394d23
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/9f394d2393521155e0109bc5de7e520cd425c75d), f5549ef1
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/f5549ef16e1c172585092216c7007de5bf3dee41).

  - Added launcher controller support, mouse capture, relative pointer handling, keyboard/text input, controller navigation, overlay focus, cursor forwarding and suppression of game input while
    the overlay is active.

  - Added OpenGL overlay support under both Wine-X11 and Wine-Wayland: 185681b4 (https://github.com/GloriousEggroll/proton-ge-custom/commit/185681b42d9758b572852f7aa66fa186d5e6b1b1), f5549ef1.
  - Fixed overlay text fields and input pass-through, closing #709 (https://github.com/GloriousEggroll/proton-ge-custom/issues/709): e9dc5298
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/e9dc52989147636daa7827c1a9f80dd893c1bf08).

  - Thaylor Santos moved layered-overlay shape readback off the present path, added MIT-SHM/direct scans and configurable sampling, fixing #712
    (https://github.com/GloriousEggroll/proton-ge-custom/issues/712): a21fac45 (https://github.com/GloriousEggroll/proton-ge-custom/commit/a21fac45a2d10d98dece7ace8321795a61def861), merged as PR
    #716 (https://github.com/GloriousEggroll/proton-ge-custom/pull/716).

  Miscellaneous Changes

  - Corrected Wine syscall-dispatch address gating for Marvel Rivals and related EAC/EOS launch failures: 157acdc0
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/157acdc085825d5f8934d79f782a3740e929c163). This fixed #686 (https://github.com/GloriousEggroll/proton-ge-custom/issues/686) and
    duplicate reports #694 (https://github.com/GloriousEggroll/proton-ge-custom/issues/694), #698 (https://github.com/GloriousEggroll/proton-ge-custom/issues/698), #707
    (https://github.com/GloriousEggroll/proton-ge-custom/issues/707), plus #710 (https://github.com/GloriousEggroll/proton-ge-custom/issues/710).

  - Fixed FreeArc installers with effective-range allocation retry and WoW64 top-down reservation: 9c5aac7f
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/9c5aac7fe834ee236502a81397112355a2e3cae3), 09aa68c1
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/09aa68c1f0da95d47929cd5528cd3ebcc48372f9). The reservation backport is authored by Alexandre Julliard.

  - Added a prefix-directory repair for KDE Ark bug 524702 (https://bugs.kde.org/show_bug.cgi?id=524702): 37b3e449
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/37b3e449ab15c296412e8193a1b0586f38e6219b).

  - Added native-DLL preference based on version resources, authored upstream by Alexandre Julliard: 02d368d2
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/02d368d2a2d3deecaebbb078db124466b3f0f20c).

  - Added missing NtGdiDdDDIQueryAdapterInfo cases by Marcos Vega through PR #690 (https://github.com/GloriousEggroll/proton-ge-custom/pull/690): 20087755
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/20087755ce2df45840958eb82fe9f3947361ecfb).

  - Fixed PROTON_NVIDIA_LIBS NVAPI path handling for #673 (https://github.com/GloriousEggroll/proton-ge-custom/issues/673): c0f82381
    (https://github.com/GloriousEggroll/proton-ge-custom/commit/c0f82381d38054d8329fab51612b458a3603c0a4).

  - Added bounded VKD3D present waits during swapchain teardown, Hero Plus WoW64 handling and a minor pso2_hack correction.
  - Updated Wine, DXVK to 3.1, VKD3D, VKD3D-Proton, D7VK, DXVK-NVAPI, FEX and protonfixes.
  - Improved AArch64 builds: Steam support in FEX by Arkadiusz Hiler, CPU-topology derivation from process affinity by Paul Gofman, plus GE integration fixes.
  - Corrected x86_64 release tarball matching by feelbadinc through PR #685 (https://github.com/GloriousEggroll/proton-ge-custom/pull/685).
  - Corrected the README’s HDR/Wayland guidance and documented the Sony-controller, Steam Input fallback, DS4-v1 spoofing, X11-exclusive and ASLR options.

  Merged Pull Requests

  - #685 (https://github.com/GloriousEggroll/proton-ge-custom/pull/685), x86_64 installer matching, by feelbadinc.
  - #688 (https://github.com/GloriousEggroll/proton-ge-custom/pull/688), RDR2 DualSense-to-DS4 preset, by cocsolvi.
  - #690 (https://github.com/GloriousEggroll/proton-ge-custom/pull/690), adapter-query implementations, by Marcos Vega.
  - #701 (https://github.com/GloriousEggroll/proton-ge-custom/pull/701), expanded Sony spoofing presets, by Ritaku02.
  - #716 (https://github.com/GloriousEggroll/proton-ge-custom/pull/716), layered-overlay performance fix, by Thaylor Santos.

## GE-Proton11-3

GE-Proton11-3:

This is a hotfix release:

- Fixes a bug where the steam desktop global virtual device would still be recognized in-game when wine-wayland was enabled, causing incorrect mappings and double input. Steam Overlay does not work in wine-wayland and subsequently neither does Steam Input since it requires the overlay for profile assignment. (It has always been this way since wine-wayland was added), but now with the desktop profile out of the way the controller input should behave the same as native wine expects it to when wine-wayland is enabled.  This does not appear to be a problem with wine-wayland disabled even if steam input is disabled.

- Fixes compilation failure on aarch64 due to an architecture specific code difference in the wineopenxr decoupling patch (this patch allows VR to work outside of steam)

- Fixes compilation failure on aarch64 due to the new nvidia libraries only being buildable on x86_64 -- they've been disabled on aarch64.


GE-Proton11-2:

Note:

I did not have enough time to do thorough regression testing for video playback after making recent changes, however several games that had video playback issues in 11-1 have since been fixed. Many of the VR related issues have also been fixed. I wanted to get this release out because it contains important fixes for allowing Marvel Rivals and Diablo IV to run correctly.

• Scope

  Game Fixes

  - Star Citizen: repaired WineOpenXR Vulkan integration and external VR support.
  - VRChat: fixed remote HLS/YouTube playback, audio, seeking, reloading, and consecutive queued videos.
  - Witch on the Holy Night: fixed embedded bytestream video playback.
  - FAVORITE visual novels: fixed black-screen video with audio.
  - Deadly Premonition: fixed hanging, timing, and allocator-backed video output.
  - GTA San Andreas: fixed MPEG videos displaying black and corrected audio/video synchronization.
  - Yakuza 5 Remastered: fixed startup video crashes and ignored no-op decoder format changes.
  - Riddle Joker: fixed green padding bars in video output.
  - Dragon’s Dogma 2: fixed green video padding bars.
  - Cyberpunk 2077 / issues #567 and #588: reduced audio delays and fixed a null-handling failure.
  - Killing Floor 3: added real decoder format propagation and Winsock address validation.
  - MapleStory: fixed startup failures involving accessibility settings and CharPrevA/CharPrevExA null pointers.
  - LimeLight Lemonade Jam: added the missing GetFileVersionInfoByHandle compatibility stub.
  - Gears 2 Hollow installer: added ICU forwarding DLL support.
  - Battle.net and Warframe: added --in-process-gpu handling for Wine Wayland launchers.
  - Battle.net: fixed Wine Wayland white-screen behavior.
  - Issue #551: preserved the real OpenGL GPU/device description reported by wined3d.
  - Issue #610: added a secur32 fallback for the older GnuTLS shipped by SteamRT4.
  - Issue #638: added layered-window extended-style handling.
  - Issue #605: added long-running PulseAudio timestamp-wrap and starvation recovery. 
  - Imported upstream fix for Diablo IV
  - Imported upstream fix for Marvel Rivals

  Media Rework

  - Rebased the FFmpeg/winedmo video stack onto newer Wine.
  - Added remote HLS URL support.
  - Improved media-session state transitions, seeking, replay, stream completion, and decoder format changes.
  - Added codec-aligned padding initialization and legacy Quartz output handling.
  - Improved audio clock recovery, starvation handling, and long-running stream timing.
  - Removed duplicate or obsolete media patches after upstream changes.

  Controller Support

  - Added wired USB haptics for:
      - DualShock 4
      - DualSense
      - DualSense Edge
    , tested confirmed working in stellar blade and spider-man remastered

  - Added controller mono-speaker/effect-audio output., tested confirmed working in spider-man remastered
  - Added PulseAudio routing to the correct Sony controller speaker profile., tested confirmed working in spider-man remastered
  - Fixed hotplugging and switching among DS4, DualSense, and DualSense Edge., tested confirmed working in spider-man remastered
  - Added fresh endpoint registration, stale endpoint cleanup, stream retargeting, stable endpoint IDs, and
    duplicate udev-device filtering.

  - Fixed controller speaker routing after repeated disconnects, reconnects, and model changes., tested confirmed working in spider-man remastered
  - Standardized the controller implementation on PulseAudio instead of direct ALSA endpoint exposure.

  Graphics And Scaling

  - Added complete OptiScaler download, injection, and Protonfixes integration.
  - Added FSR4/FFX4 version selection and updated AMD scaler support.
  - Updated AMD amdxc/FSR4 support through the newer EM-11 patchset.
  - Added NVIDIA compatibility libraries:
      - NVAPI
      - CUDA
      - NVENC
      - NVML
      - OptiX

  - Added Vulkan layers and corrected their missing submodule definitions.
  - Updated DXVK, DXVK-NVAPI, VKD3D-Proton, D7VK, Vulkan headers, and FEX.

  Wine And Wayland

  - Updated to newer bleeding-edge Wine revisions.
  - Rebased the EM-11 Wine Wayland patchset.
  - Improved layered windows, fractional scaling, pointer warping, keyboard mappings, IME handling, popup windows,
    exclusive fullscreen, monitor placement, surface caching, and window restoration.

  - Removed deprecated dw-proton patches already superseded by EM-11 or upstream Wine.

  Build And Release

  - Fixed AArch64 builds by packaging missing SteamRT4 libraries, including bzip2.
  - Fixed README download scripts to select the correct x86_64 or AArch64 archive and checksum.
  - Fixed the AArch64 archive-name regular expression.
  - Imported newer upstream Proton build, Docker, and launcher-script changes.
  - Restored prefix creation after an imported Proton-script regression.
  - Fixed missing NVIDIA and Vulkan-layer submodule URLs.
  - Prevented release automation from failing when a release already exists.
  - Expanded the compatibility-report issue template.
  - Cleaned duplicate scaler, hotfix, and obsolete patch references.

## GE-Proton11-2

Note:

I did not have enough time to do thorough regression testing for video playback after making recent changes, however several games that had video playback issues in 11-1 have since been fixed. Many of the VR related issues have also been fixed. I wanted to get this release out because it contains important fixes for allowing Marvel Rivals and Diablo IV to run correctly.

• Scope

  Game Fixes

  - Star Citizen: repaired WineOpenXR Vulkan integration and external VR support.
  - VRChat: fixed remote HLS/YouTube playback, audio, seeking, reloading, and consecutive queued videos.
  - Witch on the Holy Night: fixed embedded bytestream video playback.
  - FAVORITE visual novels: fixed black-screen video with audio.
  - Deadly Premonition: fixed hanging, timing, and allocator-backed video output.
  - GTA San Andreas: fixed MPEG videos displaying black and corrected audio/video synchronization.
  - Yakuza 5 Remastered: fixed startup video crashes and ignored no-op decoder format changes.
  - Riddle Joker: fixed green padding bars in video output.
  - Dragon’s Dogma 2: fixed green video padding bars.
  - Cyberpunk 2077 / issues #567 and #588: reduced audio delays and fixed a null-handling failure.
  - Killing Floor 3: added real decoder format propagation and Winsock address validation.
  - MapleStory: fixed startup failures involving accessibility settings and CharPrevA/CharPrevExA null pointers.
  - LimeLight Lemonade Jam: added the missing GetFileVersionInfoByHandle compatibility stub.
  - Gears 2 Hollow installer: added ICU forwarding DLL support.
  - Battle.net and Warframe: added --in-process-gpu handling for Wine Wayland launchers.
  - Battle.net: fixed Wine Wayland white-screen behavior.
  - Issue #551: preserved the real OpenGL GPU/device description reported by wined3d.
  - Issue #610: added a secur32 fallback for the older GnuTLS shipped by SteamRT4.
  - Issue #638: added layered-window extended-style handling.
  - Issue #605: added long-running PulseAudio timestamp-wrap and starvation recovery. 
  - Imported upstream fix for Diablo IV
  - Imported upstream fix for Marvel Rivals

  Media Rework

  - Rebased the FFmpeg/winedmo video stack onto newer Wine.
  - Added remote HLS URL support.
  - Improved media-session state transitions, seeking, replay, stream completion, and decoder format changes.
  - Added codec-aligned padding initialization and legacy Quartz output handling.
  - Improved audio clock recovery, starvation handling, and long-running stream timing.
  - Removed duplicate or obsolete media patches after upstream changes.

  Controller Support

  - Added wired USB haptics for:
      - DualShock 4
      - DualSense
      - DualSense Edge
    , tested confirmed working in stellar blade and spider-man remastered

  - Added controller mono-speaker/effect-audio output., tested confirmed working in spider-man remastered
  - Added PulseAudio routing to the correct Sony controller speaker profile., tested confirmed working in spider-man remastered
  - Fixed hotplugging and switching among DS4, DualSense, and DualSense Edge., tested confirmed working in spider-man remastered
  - Added fresh endpoint registration, stale endpoint cleanup, stream retargeting, stable endpoint IDs, and
    duplicate udev-device filtering.

  - Fixed controller speaker routing after repeated disconnects, reconnects, and model changes., tested confirmed working in spider-man remastered
  - Standardized the controller implementation on PulseAudio instead of direct ALSA endpoint exposure.

  Graphics And Scaling

  - Added complete OptiScaler download, injection, and Protonfixes integration.
  - Added FSR4/FFX4 version selection and updated AMD scaler support.
  - Updated AMD amdxc/FSR4 support through the newer EM-11 patchset.
  - Added NVIDIA compatibility libraries:
      - NVAPI
      - CUDA
      - NVENC
      - NVML
      - OptiX

  - Added Vulkan layers and corrected their missing submodule definitions.
  - Updated DXVK, DXVK-NVAPI, VKD3D-Proton, D7VK, Vulkan headers, and FEX.

  Wine And Wayland

  - Updated to newer bleeding-edge Wine revisions.
  - Rebased the EM-11 Wine Wayland patchset.
  - Improved layered windows, fractional scaling, pointer warping, keyboard mappings, IME handling, popup windows,
    exclusive fullscreen, monitor placement, surface caching, and window restoration.

  - Removed deprecated dw-proton patches already superseded by EM-11 or upstream Wine.

  Build And Release

  - Fixed AArch64 builds by packaging missing SteamRT4 libraries, including bzip2.
  - Fixed README download scripts to select the correct x86_64 or AArch64 archive and checksum.
  - Fixed the AArch64 archive-name regular expression.
  - Imported newer upstream Proton build, Docker, and launcher-script changes.
  - Restored prefix creation after an imported Proton-script regression.
  - Fixed missing NVIDIA and Vulkan-layer submodule URLs.
  - Prevented release automation from failing when a release already exists.
  - Expanded the compatibility-report issue template.
  - Cleaned duplicate scaler, hotfix, and obsolete patch references.

## GE-Proton11-1

The long awaited video rework and Proton 11 rebase is finally done! GE-Proton11-1 is now available!

Proton updates:

- d7vk added (not enabled by default). Use PROTON_USE_D7VK=1 to enable. It is enabled via protonfix on Tex Murphy: Overseer
- discord bridge added. (not enabled by default). Use PROTON_DISCORD_BRIDGE=1 to enable. (proton-cachyos)
- optiscaler support added. (not enabled by default). Use PROTON_USE_OPTISCALER=1 to enable' (proton-cachyos)
- winealsa channel count override option added. (not enabled by default). Use WINEALSA_CHANNELS to tune. Possible values is the number of speakers, such as `2` (to disable spatial audio), such as `4` (2 front, 2 rear), `6` (5.1) or `8` (7.1). (Vyrolian)
- winealsa spacial downmix override option added. (not enabled by default). Use WINEALSA_SPACIAL=1 to enable. (Vyrolian)
- xrandr added to build so that auto-detection of default monitor can work without relying on host xrandr when a default monitor is not set for wine-wayland. This means if you accidentally forget to set a monitor for wine-wayland it should display on the default one found by xrandr now instead of just defaulting to the far left.
- updated star citizen patches
- added patches for Task Bar Hero (thaylorz)
- added patches for VRChat webcam face tracking (LilFishyChan)
- Entire build rebased onto latest proton 11 bleeding-edge
- Standalone patches for VR rebased onto proton 11 (so you can use with umu outside of steam on non-steam VR games)
- wine-native rsx3d library created to for older games (games like Tex Murphy no longer need 3rd party rsx3d winetricks)
- Enable .exe dynamic relocation and only relocate files which have relocations. For XIV specifically, this fixes issues with low address space being filled up by everyone and everything and, as a result, some plugins failing to apply their hooks and leaving the game in an unstable state. (0x0ade)

--The video playback rework--

Q. What was the problem?

A. Originally, proton uses two methods for video playback with two different backends. The first is typically winedmo->ffmpeg. The second is typically quartz->gstreamer. For most games, especially older games, the quartz->gstreamer path was the default. winedmo was introduced recently (as of either proton 9 or 10, I don't remember which) as a modern approach to fixing video playback. The problem is the inner workings of the quartz->gstreamer path were complicated, to convert, thus two paths were used. 

Seeing as both ffmpeg and gstreamer effectively do the same thing and can handle the same codecs -- it does not make sense to use both, especially when gstreamer is split into several different libraries that need to be built independently (gst-base, gst-good, gst-bad, gst-ugly, gst-orc, gst-libav, etc), and gstreamer also has surface display problems such as X11 vs Wayland vs Surfaceless.

Q. How did I "fix" it?

A. As many of you know, the last GE-Proton release was in March. It is now June. That is a 4 month gap, which is most definitely not the norm for GE Releases. Why is that? It's because I spent the last 4 months converting the quartz->gstreamer path to instead use quartz->winedmo->ffmpeg, and completely gutted all gstreamer libraries from the proton build.

Yes, I used AI for this work. No, it likely unfortunately will not be able to be upstreamed because CodeWeavers policy does not accept AI generated code. You might be asking "how the hell did you use AI for this?" -- the same way I would without it, the only difference is AI was used to compare code logic when things were failing or incorrect. So how does that work?

First, I did a base rework. I completely removed winegstreamer from wine, and had the AI agent look at the current code and convert what it could so that quartz used winedmo instead.
Next, about 80% of the games in the video rework list used the quartz path and relied on protonfixes with winedll overrides for quartz, lavfilters, amstream, dshow, wmp9, wmp11, and so on. This was GREAT because it meant I was able to get winedebug logs with valid, working instances. Once I gathered those logs for each game, I them removed the protonfixes, created a clean prefix, then ran and logged the broken instance.  After that I fed a working log and a broken log into the AI agent for comparison to see what WINE was doing when the overrides were in place and working, versus when it was broken natively. I found that in pretty much every instance the agent was quickly able to identify the difference and either correct or implement the missing native code needed to make the videos work as if the overrides were in place, given a small amount of trial and failure retries. Additionally if the game provided the video files I would point the AI agent to those files so that it could properly analyze what kind of files they were in order to implement into wine the ability to play them. There were very very few games that needed fixing "from scratch" and needed a lot more trials and failures before getting a successful fix -- examples being Darksiders Warmastered Edition and Nukitashi 2. I also in the process managed to get rid of a few game-specific hacks that were used and implement solutions that did not break other games -- such as audio fixes that were previously in place for The Medium and Metal Gear Solid V. You will also see a lot of VN (Visual Novel) games have been fixed, as many of those games use the same few engines and fixing one or two fixed the rest of the games that used the same engine. In fact, we even found a bug with steam runtime 4 missing some required libraries for 32 bit video playback that we were able to report upstream to get fixed (you will see liblzma and xz added to the build for this reason).

Here is a detailed breakdown of old quartz behavior versus new:

• Current Quartz Flow
  For a game using quartz / DirectShow now:

  1. Game calls IGraphBuilder::RenderFile() or manually builds a graph.
  2. quartz/filesource.c identifies the media:
      - Extension/registry if available.
      - ASF header sniffing for extensionless ASF files, e.g. Persona 4 Arena Ultimax.

  3. For ASF files, RenderFile() now tries:
      - AsyncReader first.
      - Falls back to WMAsfReader if async rendering fails.

  4. FilterGraph2_Render() autoplugs the graph.
  5. Before generic filtermapper enumeration, Quartz now explicitly tries known-good paths:
      - MPEG stream -> MPEG-I Stream Splitter
      - MPEG video -> Wine MPEG video decoder
      - AC3 audio -> winedmo AC3 decoder
      - WMA audio -> DMOWrapperFilter around winedmo WMA decoder

  6. If none of those apply, it falls back to normal IFilterMapper2_EnumMatchingFilters().
  7. Decoding is now mostly routed through winedmo, backed by FFmpeg, instead of winegstreamer.
  8. Audio renderer now rejects compressed audio and only accepts PCM / float PCM, forcing the graph to insert a decoder first.
  9. DirectSound buffer creation is delayed until stream start instead of happening at connect/filter creation time.
  10. Video output still lands in the normal Quartz video renderer path: DDraw / VMR-style surfaces depending on what the graph builds.

  Previously
  Before the rework, Quartz relied much more on the stock Wine DirectShow path:

  - Source filter selection was mostly extension/registry driven.
  - ASF files generally went straight to WMAsfReader.
  - Filter insertion relied more heavily on generic filtermapper enumeration.
  - Some compressed audio could incorrectly reach DSoundRender, causing failed buffer creation or partial render failures.
  - A lot of media handling still depended on winegstreamer / GStreamer behavior.
  - Game-specific workarounds and external overrides were needed more often: lavfilters, quartz, wmp11, dgvoodoo2, etc.

  Practical Difference
  The new flow is more deterministic:

  Game -> Quartz RenderFile
       -> source detection / ASF sniffing
       -> AsyncReader or WMAsfReader
       -> explicit known decoder/splitter choices
       -> winedmo/FFmpeg decode
       -> PCM audio to DSoundRender
       -> decoded video to Quartz video renderer

  Previously it was closer to:

  Game -> Quartz RenderFile
       -> registry-selected source
       -> generic filtermapper search
       -> Wine/GStreamer/native override behavior
       -> renderer

  So the current design tries to keep legacy DirectShow games inside Wine’s own Quartz graph while using winedmo/FFmpeg for the media formats that Wine’s older Quartz
  path handled poorly.

Q. Are there currently any known issues?

A. Some older WMV videos can occasionally start playback distorted/pixelated, but they will correct themselves after a few seconds. This is most noticeable in the skill videos in Ghosts N' Goblins Resurrection. WRC 4 Also has some intro logo videos that have a weird frame-splitting issue. Apart from that most games should work, especially if they are in the Verified working test list below:

Godfall
Akiba's Trip: Undead & Undressed
Nukitashi
Nukitashi 2
Ys Origin
Darksiders Warmastered Edition
Breath of Fire IV
Watch Dogs
Dark Souls: Prepare to Die Edition
Silent Hill 3
Full Metal Daemon Muramasa
Bloodstained: Ritual of the Night
Blops 3
Final Fantasy XIV
RE 0
RE1 Remaster
RE2 Remake
RE3 Remake
RE4 Remake
RE4
RE7
RE8
Nioh 2
Nioh 3
Ninja Gaiden Sigma
Ultimate Marvel Vs. Capcom 3
Ghosts 'n Goblins Resurrection
Halo Infinite
soul calibur vi
age of empires II: Definitive edition
age of empires III
age of empires IV: Anniversary Edition
The Great Ace Attorney Chronicles
Memento Mori
Devil May Cry HD Remaster
Mortal Kombat 11
Injustice
Injustice 2
Endless Space 2
oddworld: munch's oddysee
Oddworld: Abe's Oddysee
Fable - The Lost Chapters
tokyo xanadu ex+
Ghostwire tokyo
Tokyo Necro
Order of Battle: World War II
Not For Broadcast
Blue Protocol: Star Resonance
Ryse: Son of Rome
Life Makeover
Street Racing Syndicate
Juarez: Gunslinger
BlazBlue Centralfiction
BlazBlue Chronophantasma Extend
Tree Of Savior
Record of Agarest War Mariage
Agarest: Generations of War 2
Agarest: Generations of War
Agarest Zero
Atelier Ryza 3: Alchemist of the End & the Secret Key DX
Atelier Ryza 2: Lost Legends & the Secret Fairy
Atelier Ryza: Ever Darkness & the Secret Hideout
Atelier Rorona The Alchemist of Arland DX
Atelier Marie Remake: The Alchemist of Salburg
Riddle Joker (should also fix other NekoNyan VNs: Senren*Banka, Sanoba Witch FHD Edition, Sabbat of the Witch, Cafe Stella, Dracu-riot, Parquet, Angelic Chaos: RE-BOOT!)
Seven: Enhanced Edition
Catherine Classic
Spyro Reignited Trilogy
Borderlands 3
Ceville
Grandia HD
Grandia II HD
Sky: Children of the Light
Trials of Mana
Secret of Mana
Legend of Mana
ARK: Survival Evolved
Power Rangers: Battle for the Grid
Persona 3 Reload
Persona 4 Golden
Persona 4 Arena Ultimax
Persona 5 Royal
Persona 5 Strikers
WRC 4
Nekopara Vol.1 (KiriKiri engine games)
Guilty Gear Accent Core Plus R
我打不过漂亮的她们 I Can't Win Against Those Pretty Girls
神都不良探 Underdog Detective
UberSoldier
The Medium
Liminal Border Part III
YOU and ME and HER: A Love Story
Mojika - Truth Rears Its Ugly Head
Moero Chronicle
Megadimension Neptunia VII
BLUE REFLECTION
Hell Yeah!
Bully: Scholarship Edition
Nine Witches: Family Disruption
Gabriel Knight 3: Blood of the Sacred, Blood of the Damned
ONE PIECE: PIRATE WARRIORS 4
Alternativa
Arcania (Gothic 4)
Arcania: Fall of Setarrif
Legend of Heroes: Trails in the Sky
Legend of Heroes: Trails in the Sky SC
Legend of Heroes: Trails in the Sky the 3rd
Umineko: Golden Fantasia
Tex Murphy: Overseer

With all of that work done, I am happy to say all of the games listed above now have functional video playback with NO winetricks needed and NO dll overrides needed. No quartz,no dshow, no amstream, no lavfilters, no klite, no rsx3d, no wmp9, no wmp11, etc. -- All the functionality previously needed from those overrides is now patched directly into wine for the listed games that needed them, and the protonfixes that were previously added have now been removed since they are no longer needed.

Many of these games I did not originally own and did have to purchase in order to get working correctly -- so I would like to send a very big thank you to my patreon/ko-fi supporters for helping me every month with things like this. Of course the patreon/ko-fi is not limited to games, many times it also goes to hardware for Nobara as well, but in this case there were a lot of game purchases made to get this working.

If a game you play has video that is not playing, please open a GE-Proton issue.


Protonfixes updates:

- d7vk protonfix added for tex murphy overseer
- d7vk protonfix added but temporarily disabled for Gabriel Knight 3 (d7vk has a flicker problem with this game)
- font fix for Ground Control 2 (CommandMC)
- protonfix added for Senren * Banka (R1kaB3rn)
- protonfixes added for several older ID tech games: Medal of Honor: Allied Assault War Chest, Soldier of Fortune: Platinum Edition, Quake, Hexen II, Star Wars Jedi Knight/Jedi Knight II, Return to Castle Wolfenstein (SinnohConfirmed)
- protonfix added for The Fruit of Grisaia (R1kaB3rn)
- protonfix added for Need for Speed Underground 2 (MatthiasDillen)
- protonfix added for GOG version of Quake II (SinnohConfirmed)
- protonfix added for Zero Zone (XargonWan)
- protonfix added for Gray Zone Warfare (ProjectSynchro)
- protonfix added for Persona 5: The Phantom X (NelloKudo)
- protonfix added for MONGI: Star Drive (NelloKudo)
- protonfix added for cxbx-reloaded (BlueInterlude)
- protonfix added for Assassin's Creed 1 (CommandMC)

## GE-Proton10-34

Proton:
- update latest wine bleeding-edge
- update latest dxvk
- update latest dxvk-nvapi
- update latest vkd3d-proton
- update latest vkd3d
- update latest FEX
- import proton script game fixes from upstream
- import aarch64 build changes from upstream

Protonfixes:
- added protonfix for god of war ragnarok playstation sdk error
- added protonfix to disable hidraw and enable sdl for gta v
- added protonfix for GOG version of Oddworld: Stranger's Wrath HD
- added protonfix for cpu topology for Assassin's Creed 1

Patches:
-  [patches: Enable .exe dynamic relocation](https://github.com/GloriousEggroll/proton-ge-custom/commit/860ddcbc565d64690b167bf1589d3b5db3e78d70). For XIV specifically, this fixes issues with low address space being filled up by everyone and everything and, as a result, some plugins failing to apply their hooks and leaving the game in an unstable state.

New Features:
- [add new PROTON_WAYLAND_MONITOR to allow easier setting of WAYLANDDRV_PRIMARY_MONITOR](https://github.com/GloriousEggroll/proton-ge-custom/commit/d59cc0ef7a4d0e5ff1acf94bd1de2c1f4b8ea12b)
- [attempt to detect and set primary monitor if wayland is enabled and no primary is set](https://github.com/GloriousEggroll/proton-ge-custom/commit/77e95deba45fb9c08a61196a372e5a8f3b9ac080)

  How these work:
  You can now specify something like PROTON_WAYLAND_MONITOR=HDMI-A-1 to specify which monitor the wine-wayland driver uses when enabling wayland. Previously you could already do this using WAYLANDDRV_PRIMARY_MONITOR, but it wasn't documented. PROTON_WAYLAND_MONITOR is now an easier to remember envvar for setting that value. Additionally by default if no WAYLANDDRV_PRIMARY_MONITOR is set when enabling wine-wayland, GE-Proton will now attempt to use xrandr to detect the default primary monitor set by the desktop environment, and if found, display on that monitor, just like xwayland does.
  
  

## GE-Proton10-33

Proton:
- wine bleeding-edge updated
- dxvk updated
- vkd3d-proton updated
- vkd3d updated
- dxvk-nvapi updated
- fex updated
- pulled in upstream misc proton script fixes
- pulled in upstream steam_helper fixes

Patches:
- **NEW:** Added new wineopenvr patches to allow VR to work outside of steam for non-steam games (examples such as GOG version of ProjectWingman, Overload, Star Citizen). Compatibility tested using Meta Quest 3 with WiVRn. To use, setup WiVRn, then launch games with the additional environment variables WiVRn instructs. Tested flatpak system and user modes as well as standalone package install.
- **NEW:** Rebased em10/wine-wayland patches, should have some new dead-key fixes.
- Patch added to fix Star Citizen EAC warning popup
- More winepulse patches from Vyrolian
- **NEW:** Added new umu.exe that works the same way steam.exe does -- this is used now instead of the standard wine start.exe, it should help some 3rd party launchers work better by making them run the same way steam runs them.

Protonfixes:
- [add vcrun2022 to fix star citizen 3221225477 code error](https://github.com/Open-Wine-Components/umu-protonfixes/commit/b99bf1cff471afeed8243b409e8bf29d5b246217)
- [upscalers: add version 4.0.3 of amdxcffx64.dll](https://github.com/Open-Wine-Components/umu-protonfixes/commit/39beb967188c7340fe04eb583fbf6a154a9d2732)
- [upscalers: add v4.1.0 amdxcffx64.dll](https://github.com/Open-Wine-Components/umu-protonfixes/commit/472788398c45054921ce61036c70bf675d500078)
- [fix: Assetto Corsa CM missing dotnet 4.8 prompts](https://github.com/Open-Wine-Components/umu-protonfixes/commit/cddcb606e2b64fa6842eec17b030a7a3773656f8)
- [utilities: keep DXVK_FRAME_RATE and VKD3D_FRAME_RATE in the proton environment](https://github.com/Open-Wine-Components/umu-protonfixes/commit/f46cb38dd344899857531749e4d8d1b3d7be398f)
- [upscalers: add url check and automatic fallback for amdxcffx64.dll](https://github.com/Open-Wine-Components/umu-protonfixes/commit/3cf49178e9187c8fa536a062024d6d8ab3a2d3f1)
- [Do not show the zenity dialog when running the winetricks gui](https://github.com/Open-Wine-Components/umu-protonfixes/commit/82058b41327a5fa8931d901d7b94315c6addbcdb)
- [Add demo save import for Planet Crafter](https://github.com/Open-Wine-Components/umu-protonfixes/commit/144dc40240af2877dcb1e466821ec332491815df)
- [fix: add early stage fixes to run when the module is imported](https://github.com/Open-Wine-Components/umu-protonfixes/commit/eee5639f89578c165669ce226a9f906695e3242e)
- [utils: do not try to access g_session when in {del,set}_environment if it's not instantiated](https://github.com/Open-Wine-Components/umu-protonfixes/commit/ba466c91e2aee6060799912c40ac43c631bae203)
- [gamefix: set gamedrive early for Duet Night Abyss](https://github.com/Open-Wine-Components/umu-protonfixes/commit/b637cbc3e9adbbd1754152a3a7cdaa057b9a6b63)
- [gamefixes: set game drive for Zenless Zone Zero early](https://github.com/Open-Wine-Components/umu-protonfixes/commit/41d641542e502134e1eefee93e4548c5c5f30139)

## GE-Proton10-32

HOTFIX:
 - Forgot to update protonfix to enable gstreamer for Akiba's Trip (Undead & Undressed) -- fixed now so voice and background music actually work (as well as video playback and menu sounds which worked in the previous fix). As mentioned in 10-31 game should be fully functional now.

## GE-Proton10-31

HOTFIX:
- reverted/disabled winewayland systray icon patch introduced in 10-30 (it caused a lot of breakage in multiple games, as well as breaking in gamescope session on steam deck. no bueno.)
- fixed video playback regression introduced in 10-29 (fixes video playback in Nioh 3 and a few other games)
- fixed Warhammer 40k Darktide crashing on opening (issue introduced in 10-29)
 
Fixes:
- fixed Arknights Endfield anti-cheat triggering if wayland wasn't enabled
- fixed Duet Night Abyss launch crash & login window not showing on new install
- fixed Akiba's trip cutscenes + audio + voice audio (game fully works now)
- fixed Warhammer 40k Vermintide 2 EAC failing file validation when running the game from the launcher (holy butts 6+ year old bug)
- added protonfix for Warhammer 40k Darktide to skip the launcher -- this prevents a bug where sometimes the game would launch as an audio-only background process when run from the launcher.

## GE-Proton10-30

- add upstream patches for Arknights Endfield
- add pending upstream patch to allow proper placement of systray icons when winewayland is enabled
- import upstream changes to fix EA games
- updated em10/wine-wayland patches
- add changes to allow compiling on aarch64 (yes, proton-ge works on aarch64/ARM! -- still very WIP, YMMV)

Notes regarding aarch64(ARM):
- currently needs unreleased version of umu-launcher in order to use, as currently there is no aarch64 version of steam client. the umu-launcher changes will be pushed soon.
- 32 bit games are hit or miss from my limited testing
- gog installers need X87ReducedPrecision changed to 0 in Config.json for FEX (inside the Proton version's folder) to allow them to run
- must stress/reiterate YMMV -- your mileage may vary. The upstream work with proton/fex is NOT something we are involved in. If it works then great, if it doesn't -- don't ask us. It's WIP on Valve's side.

## GE-Proton10-29

Proton:
- wine updated to latest bleeding edge
- dxvk updated to latest git
- dxvk-nvapi updated to latest git
- vkd3d updated to latest git
- vkd3d-proton updated to latest git
- FEX updated to upstream version
- vrclient upstream changes imported
- wineopenxr upstream changes imported
- make + Makefile upstream changes imported
- zst build result removed as it is no longer used/needed (originally built for umu)

Protonfixes:
- build fixed to allow aarch64 compilation
- controller fix for ds4 in bioshock 2 remastered/classic
- controller fix for ds4 in dragons dogma: dark arisen
- gamedrive option enabled and libglesv2 disabled under wayland for duet night abyss
- [upscalers: add support for upgrading libxess_dx11.dll](https://github.com/Open-Wine-Components/umu-protonfixes/commit/10a391844dad175b50a1f1140aa5f4882951b5f8)
- fix added for Dark Earth save game error
- remove incorrect GTA IV fix for Independence FM.  Game works fine without it when using supported audio formats. https://github.com/Open-Wine-Components/umu-protonfixes/commit/2a348a2ed328221a22a143b72e9d4da0267356c8

Patches:
- em-10/wine-wayland patches updated

## GE-Proton10-28

proton:

- import upstream changes to proton
- update wine bleeding edge
- update dxvk latest git
- update vkd3d-proton latest git
- update vkd3d latest git
- update dxvk-nvapi latest git
- rebase em10/wine-wayland patches
- fixed World of Tanks mods not loading
- fixed World of Tanks language change causing loading hang/crash
- fixed Blade & Soul Neo crash
- Added patch for Winealsa fix for games that only allow spatial audio (thanks Vyroliean):

```
Problem:

Wine converts spatial and serves it as channel-based stream of 12 channels (in case of GTA and Forza), and then winepulse sends enough metadata for the sound server to apply downmixing. In case of winealsa, it doesn't send the metadata, and in case of stereo, only provides audio to front left and front right skipping FC/LFE/etc. Because of that, the audio is incomplete. As we can't force the correct amount of channels with WINEALSA_CHANNELS variable, I had to code a downmixer.

Patched resolution:

I have implemented the downmixer in the driver itself, and I fully adhered to pipewire downmixer's logic, so the formulas are the same as in pipewire. Pipewire does not downmix top speaker and instead discards them, so this is what I also did in my downmixer. In-game testing shows that the top channels are indeed discarded, because when I tried adding them to winealsa, I could hear more audio coming out compared to winepulse (such as a helicopter above of me).

Because the downmixer made winealsa sound identical to winepulse in these spatial scenarios I even considered even turning it on by default, whether you have WINEALSA_CHANNELS in use or not, and to not block creating a stream with more channels than imposed by the variable. However, more testing had shown that the best way to approach it would likely be to give the user more choice, even if it requires more manual setup.

If we compare sound from downmixed GTA (does not matter winepulse or winealsa, both sound the same, it's related to spatial translation in wine) to Windows, there are noticeable differences. If you were to honk in a car in first person, the audio comes out dominantly out of the left channel on Linux, while it's properly centered on Windows. Because of that, I think it makes more sense to default to channel-based whenever possible so the game can give properly mixed audio, and fall back to downmixing spatial externally if that fails. Though in the case of GTA setting the game flag for disabling spatial results in much worse results than downmixing, I believe it would be the opposite for games that explicitly allow channel-based audio and don't throw errors (like Forza).

This is why I created another variable WINEALSA_SPATIAL, which allows stream creation with more channels than WINEALSA_CHANNELS cap, and then these channels are downmixed.

The behavior of the driver only changes if the variables are active.

Usage:

Put these arguments in steam launch options with %command% at the end, or use your game launcher's method of adding new env vars:

WINEDLLOVERRIDES="winepulse.drv=d" WINEALSA_CHANNELS=2
For Stereo: Use 2

For 5.1 Surround: Use 6

For 7.1 Surround: Use 8

UPDATE: since version 10-28, if you get a spatial audio initialization error, you can add the third variable:

WINEALSA_SPATIAL=1

Latency can be controlled with a combination of editing quant in pipewire-pulse (it still uses pipewire-pulse because it loads as a pulseaudio alsa plug-in) and using PULSE_LATENCY_MSEC variable. You can check if winealsa and selected quant works in pw-top, it shows as ALSA plug-in [wine64-preloader].
```

Reddit post for more details:
https://www.reddit.com/r/linux_gaming/comments/1pt63sb/psa_geproton_1027_added_winealsa_channels_env/

protonfixes:

- added fixes for ghostwire tokyo video playback + egs version
- added fixes for Duet Night Abyss egs version (game anticheat still seems problematic)
- added fixes for Duet Night Abyss steam version (game anticheat still seems problematic)
- added fixes for Duet Night Abyss standalone version (game anticheat still seems problematic)
- added fixes for broken textures in Legendary
- added fixes for Fallen Enchantress: Legendary Heroes
- added fixes for Sorcerer King
- added fixes for PAIcom
- removed disabling of uplay overlay on previous existing protonfixes (it works now)

## GE-Proton10-27

- wine updated to latest bleeding-edge
- dxvk updated to latest git
- dxvk-nvapi updated to latest git
- vkd3d-proton updated to latest git
- vkd3d updated to latest git
- winewayland/em-10 patches updated + rebased
- wine staging patches rebased
- a status window has been added which now shows when protonfixes are being applied
- a protonfix has been added that allows heroes of newerth reborn to work again using GAMEID=umu-heroesofnewerthreborn
- starcitizen protonfixes updated
- Update fix for Angelic Chaos: RE-BOOT!
- added protonfix for rocket league in-game voice
- added protonfix for sword of the stars
- added eac workaround so the first descendant no longer requires disconnecting network
- added winetricks patch so xalia temporarily disables while dotnet installers are running, preventing popup spam
- updated protonfix for space engineers
- updated protonfix for Full Metal Daemon Muramasa
- added protonfix for escape from tarkov (game still does not allow online play)
- added NOSTEAM=1 capability for escape from tarkov so users who own the steam version can also use it for the non-steam version.

Known issue: Blade & Soul NEO no longer launches (it's also broken in upstream proton-experimental)

## GE-Proton10-26

Github workflows:

- fixup automatic building and attachment of GE-Proton release tarballs.

Proton:

- changes imported for upstream proton
- changes imported for upstream build environment
- changes imported for upstream lsteamclient
- changes imported for upstream steamvr
- FEX now builds as part of proton as per upstream changes
- wine-wayland/em-10 patches rebased
- wine-staging patches rebased
- SDL dummy controller will no longer be active when steam input is inactive (such as when wine-wayland is enabled, in which case steam input doesn't work)
- ffxvi (16) crash with wayland enabled fixed
- DLSS Scaling now available
- add PROTON_DLSS_INDICATOR to enable DLSS hud
- add PROTON_FSR4_INDICATOR to show FSR4 watermark
- docs: Update Readme for scaling _UPGRADE variables:

```
fsr4	PROTON_FSR4_UPGRADE	Automatically download amdxcffx64.dll and upgrade games with FSR 3.1 to use FSR 4. Version to download can be specified by supplying it as a value, like so PROTON_FSR4_UPGRADE="4.0.1", instead of 1. Downloads version 4.0.2 of the required DLL by default. This option also disables AMD Anti-Lag 2 currently due to various issues.

fsr4hud	PROTON_FSR4_INDICATOR	Enable the FSR4 watermark at the top left portion of the screen.

fsr4rdna3	PROTON_FSR4_RDNA3_UPGRADE	Identical to PROTON_FSR4_UPGRADE but for RDNA3 GPUs. Enables some required compatibility options and downloads version 4.0.0 of the DLL by default.

fsr3	PROTON_FSR3_UPGRADE

dlss	PROTON_DLSS_UPGRADE	Automatically download and use newer versions of nvngx_dlss(d|g).dll DLLs. Version to download can be specified by supplying it as a value, like so PROTON_DLSS_UPGRADE="310.2", instead of 1, to download version 310.2.1.0. This option also sets DXVK_NVAPI_DRS_SETTINGS to use the latest preset. If you provide your own config for it through this environment variable, your configuration is going to be applied..

dlsshud	PROTON_DLSS_INDICATOR	Enable the DLSS overlay at the bottom left portion of the screen. This is exactly the same as FSR4_WATERMARK=1

xess	PROTON_XESS_UPGRADE
```

Protonfixes:

- yet another fix for space engineers
- fix for the outer worlds 2
- ntsync disabled for SOMA
- upscaler download handler utility added
- Check if a directory is readable before attempting to map it.
- fix for Zeit 2 added
- fixes added for Death end re;Quest series from GOG
- Add fix for "They Are Billions" crash when using Russian localization
- Add fix for "Not For Broadcast" and "Not For Broadcast: Prologue"
- Fix CEF issues in Duet Night Abyss

## GE-Proton10-25

- fixed video playback in nioh 2
- fixed broken texture regression in older WoW clients (used in private servers) + rockster launcher
- fixed broken video playback regression in some visual novels
- fixed wrong version number in proton script
- protonfix added for ff14 launcher not working with winewayland
- protonfix added for genshin impact non-steam version game open crash
- protonfix added for soulbringer (all versions)
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- em-10/wine-wayland patches updated

## GE-Proton10-24

HOTFIX:

- fix for Space Engineers launch crash
- fix for Blade & Soul NEO in-game options crash
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- vkd3d updated to latest git

## GE-Proton10-23

HOTFIX:

- import upstream fix for Killer Instinct crashing after match end
- added fix for Heroes of Newerth Reborn not running after Juvio client closes
- added protonfix for Ghosts n' Goblins Resurrection skill videos not playing
- rebased patches to work with -Werror build option to match upstream proton's build options.

## GE-Proton10-22

- fixed regression with several games/launchers failing to run due to bad ntdll patch #323 #324 #325 #326 #329
- Added protonfix for Richard Burns Rally (Open-Wine-Components/umu-protonfixes#400)
- Added a fix for Persona 5 Strikers that works around Intel CPU crashing
- updated em-10/wine-wayland patches to latest
- updated dxvk to latest git
- updated vkd3d-proton to latest git
- updated wine to latest bleeding edge

## GE-Proton10-21

- wine updated to bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- wine-wayland/em-10 patches updated
- fixed news not loading in black desert online (revert GL/VK patch in em-10)
- hotfix added for blue protocol player count crash (https://gitlab.winehq.org/wine/wine/-/merge_requests/9218)
- re-added accidentally removed wine writecopy options for battlenet. uplay, ea app

## GE-Proton10-20

HOTFIX:

- removed unnecessary webview2 patch (fixes Forza Horizon 5 login never opening)
- added workaround to allow darkwinter software region version of Girls Frontline 2: Exilium to work

About webview2 patches:

Originally in wine 9 a stub was introduced which fixes/allows webview2 to install properly. This fixed webview2 installation for vermintide 2 as well as the Haoplay version of Girls Frontline 2: Exilium. Unfortunately the Haoplay version requires additional missing functionality in wine to work properly (it currently is still broken), so supplementary webview2 patches were added which were proposed to upstream wine for a merge request (separate from the original stub that was accepted). The additional patches were not accepted, and in addition, broke the login prompt for Forza Horizon 5. Additionally they did not help with getting the Haoplay version of Girls frontline 2: Exilium to work, therefore there is no point in keeping them.

As of now without the supplemental patches FH5 login and the Darkwinter Software version of Girls Frontline 2: Exilium are working. The difference between the Darkwinter Software version and the Haoplay version is only in region coverage. Darkwinter Software covers North America, Australia, New Zealand, and Ireland, while Haoplay covers most European countries and the United Kingdom, Japan, South Korea, and Taiwan

## GE-Proton10-19

HOTFIX:

- Added missing quotation in build patch script that caused patches to not apply properly (or at all.. oops)
- Added quartz patch to allow clannad opening movie to play (untested) #283
- Reverted commits 582a46656d04cbefd4eb60b9eda9d263315377d5 and c771b8b6f01c2f3b1f88cf1ceb0ed8802a79e98a from em-10 to allow Warhammer Darktide launcher to work again (#305)

## GE-Proton10-18

Proton (upstream):

- dxvk updated to latest git
- vkd3d-proton/vkd3d updated to latest git
- wine updated to latest bleeding-edge
- dxvk-nvapi updated to latest git
- proton script game fixes imported from upstream
- vrclient fixes imported from upstream
- wineopenxr fixes imported from upstream
- makefile.in build fixes imported from upstream

Proton(em-10/wine-wayland)

- imported fsr4 fixes/updates from em-10
- imported wine-wayland (and additional) patches from em-10
- imported imported ntsync ubisoft connect fix from em-10
- imported x11 locale enablement patches/files
- fixed issue with Wine-wayland driver causes the game screen to not fit the screen size when size chosen larger than screen size.

Proton(GE):

- enabled wine writecopy option for ea/ubisoft/battlenet launchers

Protonfixes:

- fixed issue with wine mono not getting removed fully (dotnet40+ should install now via winetricks)
- fixed protonfix issue where it would quit instead of trying to create parent directory for config if it doesnt exist.
- reverted a change that made vcrun2022 install instead of vcrun2019, which can lead to some games breaking
-added fix for blue protocol star resonance videos to work
- Fix Battle Engine Aquila overlapping sound
Company of Heroes 2 and Company of Heroes 3 Mp Desync fix

## GE-Proton10-17

- Just a hotfix/refresh release, updates dxvk and other main components, fixes warframe crash and probably a few others.

## GE-Proton10-16

- wine updated to latest bleeding-edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- vkd3d updated to latest git
- dxvk-nvapi updated to latest git
- proton build updated to use latest sdk (steam runtime)
- protonfixes: fix added for ue4ss mod for stellar blade
- added patch to workaround star citizen "unsupported os" popup
- etaash (em-10/wine-wayland) patches updated and rebased

Nothing major this release, just the regular updating + rebasing ontop of upstream.

## GE-Proton10-15

- fixed opening hang in crosscode
- fixed video playback in fable: the lost chapters

## GE-Proton10-14

- fixed launch crash regression in Age of Empires 4
- fixed UE4SS mod failure regression in Wuchang: Fallen Feathers
- fixed Impetus Repository menu video playback crash in Wuchang: Fallen Feathers
- fixed Black Desert settings not saving regression
- fixed menu and mouse focus regression in Dead by Daylight with wine-wayland
- fixed wine-wayland crashes in Warhammer 40k: Darktide
- fixed lost mouse focus in Teardown with wine-wayland
- fixed broken menus in Outer-wilds with wine-wayland
- fixed mouse click crash in Halo:MCC with wine-wayland
- fixed broken raw input in Overkill withn wine-wayland
- fixed system mouse cursor shape crash in wine-wayland in multiple games -- fixes P-Organ crash in Lies of P
- fixed WAYLANDDRV_PRIMARY_MONITOR not being respected withn wine-wayland
- fixed controller input in Dragon Age Inquisition (NOTE: YOU HAVE TO GO IN-GAME AND CHANGE CONTROLS FROM M+K TO CONTROLLER)
- fixed video playback intro crash in Assassin's Creed Syndicate
- fixed video playback in Life Makover
- fixed video playback in Ark: Survival Evolved
- removed no longer required cursor force grab protonfix for helldivers 2
- add protonfix for Two Worlds: Epic Edition
- add protonfix for GOG Two Worlds: Epic Edition
- add protonfix for ubisoft assassins creed syndicate
- fixed github actions release build not providing .tar.zst file.

## GE-Proton10-13

- intro video playback fixed in Resident Evil 7
- intro video playback fixed in Resident Evil 8
- Upside down cinema video playback fixed in Sky: Children of the Light
- Upside down video playback fixed in Akiba's Trip: Undead & Undressed
- protonfix added to restore sound in One Piece Pirate Warriors
- protonfix added to fix 40k Dawn of War Definitive Edition multiplayer
- protonfix added for GOG version of 40k Dawn of War Definitive Edition
- wine-wayland em-10 patches updated and rebased
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- upstream proton fixes imported
- Two new environment variable options added:

1. PROTON_MEDIA_USE_GST=1 will tell proton to use the winegstreamer backend instead of the default winedmo backend (the winedmo backend was introduced in Proton 10 and is the current preferred video playback method). This can be useful for games with videos that may have worked in Proton 9 but regressed in Proton 10.
2. PROTON_GST_VIDEO_ORIENTATION=<orientation> can be any of the following: vertical-flip, horizontal-flip, rotate-180, automatic. This is useful if some games have videos that are upside down or otherwise not oriented correctly.

    Example usage: PROTON_GST_VIDEO_ORIENTATION=vertical-flip. If you set PROTON_GST_VIDEO_ORIENTATION it will also automatically force the winegstreamer backend to be used, as manual orientation is not possible with winedmo.

## GE-Proton10-12

Hotfix:

- Fixed video playback in Ghostwire Tokyo
- Fixed video playback in Castlevania Dominus Collection
- Possibly other games fixed that use webm/vp8/vp9 video

## GE-Proton10-11

- Fixed videos having wrong audio language in Back 4 Blood
- Fixed Devil May Cry HD collection wmv playback not working when proton wine compiled with ffmpeg
- Fixed video playback in Injustice 2
- Possible other video playback regressions fixed that happened since proton 9->10 update.
- farlight 84 patch added (yes, another one)
- patch added that may give minor CPU performance improvement [Etaash-mathamsetty/wine-valve@6559c43](https://github.com/Etaash-mathamsetty/wine-valve/commit/6559c43fe15e55749aa1f39df98e97c24835b012)
- patch added that may help with denuvo being triggered when changing proton versions [Etaash-mathamsetty/wine-valve@cd3efb2](https://github.com/Etaash-mathamsetty/wine-valve/commit/cd3efb2ade393776b40a5731eb8a81dec46e8b30)
- protonfixes proton script import location moved to beginning of the protron script, should fix a bug with dll overrides not working properly (it was affecting things such as winetricks dotnet installs)
- protonfixes added for EGS and standalone versions of guild wars 2 (thanks tvgold42)
- protonfix added for EGS version of MudRunner (thanks loathingKernel)
- wine updated to latest bleeding edge
- vkd3d-proton updated to latest git
- dxvk updated to latest git
- build and proton changes imported from upstream

## GE-Proton10-10

- fixed issue with 32 bit applications needing wow64 when using ntsync, no longer need to enable wow64 for ntsync
- ntsync now enabled by default, will be used if kernel supports it
- sdl will automatically be used when wine-wayland is used (this is because steam input does not work yet on wine-wayland)
- JacKeTUs gameinput stub patch added for for Le Mans Ultimate (https://github.com/JacKeTUs/wine/tree/lmu-d2d1-gameinput)
- SteamDeck=0 input fix added for warframe, smite 2, summoner's war, summoner's war chronicles
- SteamDeck=1 fix added for Mortal Kombat 1
- dotnet8 protonfix added for Voice Attack 2
- Removed deprecated core count limit for New World
- Multiple fixes added for Darksiders
- Darksiders GOG, EGS, and Amazon versions added to protonfixes
- Protonfix added for Chronology
- Protonfix added for Blood & Bacon
- Protonfix added for JR East Train Simulator
- Protonfix added for GOG version of DOOM 2016 (fixes black screen)
- dxvk updated to latest git
- dxvk-nvapi updated to latest git
- vkd3d updated to latest git
- vkd3d-proton updated to latest git
- wine updated to latest bleeding edge
- changes imported from upstream proton

## GE-Proton10-9

- Added ntsync support:
```
Enable with PROTON_USE_NTSYNC=1

NOTES:
1. Your kernel must be patched with ntsync patches. If your system does not have /dev/ntsync then your kernel does not have the patches required to use ntsync.
2. Some applications, mostly 32 bit, may also need PROTON_USE_WOW64=1 when using ntsync
```

- Added FSR4 upgrade support via PROTON_FSR4_UPGRADE=1 (auto upgrades from amd directly https://download.amd.com/dir/bin/amdxcffx64.dll)
- Added fixes from upstream for flicker/rendering issue when using wine-wayland
- Refactored a lot of the patches section and cleaned up outdated or merged patches
- Update wine-wayland patches
- Updated wine to latest bleeding edge
- Updated dxvk to latest git
- Updated vkd3d-proton to latest git
- Imported all upstream proton changes
- protonfixes: added a fix for winetricks wget gnutls failing inside fex
- protonfixes: add fix for sifu freeze (thanks UsernamesAreNotMyThing)

## GE-Proton10-8

- Fix doom eternel black screen regression when using wine-wayland
- disable steam input and xalia in wine-wayland (they dont work with it) and enable sdl instead
- add protonfixes for Blade & Soul NEO -- game is now playable but there is a known crash in-game when you open the settings. Opening the settings at character select works fine
- add protonfix to set SteamOS=1 for Wuthering Waves --game is now playable

## GE-Proton10-7

- Re-added the PROTON_PREFER_SDL option. When this envvar is set steam input and hidraw are disabled so that SDL takes priority over controller support.

## GE-Proton10-6

The wine-wayland patches needed rebasing and needed force pushing due to a problem with a few commits in them noted by the author that can cause some crashing, making GE-Proton10-5 version invalid.

The 10-5 release was reverted due to the force push per the request of the wine-wayland patch set author, thus the version bumped to 10-6. It's one of those view weird instances where you will see a version missing in the releases. (This also happened in the past with media foundation stuff that Valve yelled at me about). Oopsie.

## GE-Proton10-5

Nothing too major here, mostly just an update to upstream's code since it's been about 30 days.

- Wine-wayland patches have been updated/rebased, should fix some nvidia crashes, and no longer need this mesa patch: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/34918
- patches added to help with Wuthering Waves.
- protonfixes updated
- protonfix added for Artificial Academy 2
- protonfix added for Persona 4 Arena Ultimax
- protonfix added for Anno 1800 from Ubisoft Store
- protonfix added for Anno 1800

## GE-Proton10-4

Proton:
- Fixed broken cursor issue with DOOM Eternal, DOOM Dark Ages, and Rocket League in winewayland (Thanks OOOOOF123/Etaash)
- Added a stub implementation for amdxc64.dll to enable FSR4. Use FSR4_UPGRADE=1 to upgrade FSR3.1 games to FSR4. Again thanks to Thanks OOOOOF123/Etaash. Instructions: https://github.com/Etaash-mathamsetty/wine-builds/releases/tag/fsr4
- import upstream proton changes

Protonfixes:
- fix libcuda for star citizen
- remove deprecated fixes for daedalic games
- remove deprecated fix for Once human
- add fix for The Chronicles of Myrtana: Archolos
- add fix for Colin McRaie: DiRT
- add quartz protonfix for Tree of Savior
- remove deprecated fix for LOTRO

## GE-Proton10-3

Hotfix release:
- added envvar needed for winewayland patch fixes to work (automatically set when PROTON_ENABLE_WAYLAND is set)
- added patch so that PROTON_ENABLE/DISABLE_HIDRAW works as expected.

Important note:
PLEASE do NOT manually set `DISPLAY=` when trying to enable winewayland. ALL that is needed is PROTON_ENABLE_WAYLAND=1. When you manually disable DISPLAY= it can break many applications that need to render natively, in particular things like launchers or things that need to render with OpenGL or Vulkan directly. (not via dxvk/vkd3d).

## GE-Proton10-2

Hotfix release:
- Fixes missing comma in proton script causing prefix issues (this was also a valve upstream issue)
- Fixes accidental import of the steam ffmpeg libraries instead of the ones we build and ship (this was an accidental copy/paste when porting changes from Proton 10) -- this should fix video playback in a lot of titles as they worked in proton 9
- Removes setting ENABLE_HDR_WSI -- this option is only specific for the vk_hdr_layer (https://github.com/Zamundaaa/VK_hdr_layer) hack, which is -not- needed as of mesa 25.1 and can cause washed out colors. If you previously used this, it's advised to remove it, and update mesa to 25.1 if you want HDR.
- added a few patches for allowing more launchers to work in wayland (epic, battlenet, star citizen)
- added patch to allow 32 bit EOS overlay to work for Among Us.
- added raw input patches for winewayland (un-accelerated mouse)
- added touchpad scrolling support patch for winewayland
- xalia library updates imported from upstream
- dxvk updated to latest git
- vkd3d-proton updated to latest git

## GE-Proton10-1

Proton:
- GE-Proton rebased on top of Valve's Proton 10 Bleeding Edge
- Wine-Wayland has been enabled and patches from upstream wine backported for it. YMMV (Your mileage may vary). Thanks [Etaash-mathamsetty](https://github.com/Etaash-mathamsetty) for the backporting as well as the wine-wayland specific patch fixes for various games.
- Dualsense controller patches from [ClearlyClaire](https://github.com/ClearlyClaire) https://gitlab.winehq.org/wine/wine/-/merge_requests/7238 rebased (thanks loathingKernel)
- FSR patches rebased (thanks loathingKernel)
- Nvidia Reflex low latency patches rebased

Protonfixes:
- Marvel Rivals EGS fix added (thanks termdisc)
- Fix added for The Testament of Sherlock Holmes (thanks UsernamesAreNotMyThing)
- Fix added for Borderlans: The Pre-Sequel (thanks loathingKernel)
- Fix added for Elder Scrolls IV: Oblivion Remastered (thanks Reilley64)
- Fix added for Breath of Fire 4 (GOG) (Thanks ImLinguin)
- Fixes added for Star Citizen (Thanks mactan-sc)
- Fix added for Yosumin (Thanks UsernamesAreNotMyThing)
- Fix added for DOOM 2016 (GOG) (Thanks ImLinguin)
- Fix added for Lord of the Rings Online (thanks mdmatthias/MathiasDillain)
- Fix added for Once Human (Thanks jcdickinson)
- Fix added for Shadows of Adam (Thanks UsernamesAreNotMyThing)
- Save import fix added for Metaphor ReFantazio  (Thanks UsernamesAreNotMyThing)
- Save import fix added for Persona 3 Reload  (Thanks UsernamesAreNotMyThing)
- Fix added for Liminal Border Part III (thanks R1kaB3rN)
- Fix added for Mojika Truth Rears Its Head (thanks superboo7)


Info regarding Wine-Wayland:

YMMV (Your mileage may vary). Most games that utilizes DXVK or VKD3D should be fine. Games that have native Vulkan or OpenGL  are a coin toss. Most launchers should also be fine (Again huge thanks to Etaash, he's been hammering out a lot off the Wine-Wayland bug fixes, including one that was critical for OpenGL and launcher rendering).  If a game or launcher isn't working, please DON'T come bugging us to fix it. Officially we're with Valve on this -- it's not supported. It's there for people to use/try/test out because it's a wanted feature, that's the extent of it.

New option for using Wine-Wayland:

`PROTON_ENABLE_WAYLAND=1`

New option for using HDR with Wine-Wayland:

`PROTON_ENABLE_HDR=1`

It goes without saying, but just in case people don't know -- You need Wine-Wayland to use HDR, therefore you need both options for HDR:

`PROTON_ENABLE_WAYLAND=1 PROTON_ENABLE_HDR=1 %command%`

If you want to use Wine-Wayland without HDR, you do NOT need this option:

`PROTON_ENABLE_HDR=1`

Known issues with Wine-Wayland:

DOOM 2016:  Opens in small window and crashes on resolution change without mesa patch. Fixed with patch
DOOM Eternal: Crashes without mesa patch. Broken mouse cursor in menus, Broken mouse pointing in-game
DOOM The Dark Ages: Broken mouse pointing in-game
Wolfenstein The Old Blood: OpenGL error crash
Wolfenstein The New Order: OpenGL error crash
Wolfenstein Youn Blood: mangohud broken
Path of Exile/Path of Exile 2: Vulkan renderer broken without mesa patch. Fixed with patch.

AMD-Specific:

mesa patches needed for DOOM 2016 and DOOM Eternal: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/34918
mesa patches needed for DOOM Dark Ages: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/34944
mesa patches needed for Path of Exile/Path of Exile 2 (currently not submitted yet):  https://github.com/Nobara-Project/rpm-sources/blob/42/baseos/mesa/min_image_count.patch

Hopefully we can figure out a fix for the cursor issue in the DOOM games. Fingers crossed

## GE-Proton9-27

Proton:
- updated wine to bleeding edge
- updated dxvk to latest git
- updated vkd3d to latest git
- updated dxvk-nvapi to latest git
- imported build updates from upstream
- updated to latest steam runtime sdk
- import proton updates from upstream (includes fix for spellforce not launching)
- revert gstreamer envvar change that interferes with the proper gstreamer backport we carry (needed to fix ghost wayland window in some games)

Patches:
- remove now upstreamed microsoft flight sim 2024 patch
- remove now upstreamed gta v enhanced patch

Protonfixes:
- fixes added for standalone and egs versions of withering wayves (thanks cybik)
- ubisoft connect fixes added for ghostrecon wildlands and rainbow six siege
- fix added for mojika - truth rears its ugly head (thanks superboo07)
- added epic games registry entry fix for all epic games (thanks commandmc)
- add fix for pkhex (thanks BlueInterlude)
- add save imports fix for monster hunter wilds (thanks froz3n)
- fix: handle issue when empty STORE value provided to umu
- fix added for Elin (thanks UsernamesAreNotMyThing)
- fix added for PowerWash Adventure (thanks sonik2kk)
- fix added to shorten time taken for retrieving game_title in umu

## GE-Proton9-26

Upstream:
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- vkd3d updated to latest upstream tag
- dxvk-nvapi updated to latest upstream tag
- latest game-specific fixes imported from upstream proton

New patches:
- Microsoft Flight Simulator 2024 SU1 needs WerRegisterCustomMetadata -- thanks fxtentacle
- taskschd patches backported from upstream wine, allows NCSoft Purple launcher to work (sadly the games still dont work due to anticheat)
- GetDpiAwarenessContextForProcess patches added for GTA V Enhanced
- webview2 patches added from upstream wine, allows webview2 installer for Vermintide2 to complete instead of crashing out.
- Hid multi TLC and Fanatec wheel-bases hidraw white-list added -- thanks gotzi

Protonfixes:
- Fix account ID determination to allow proper importing of demo save files
- fix: write the game_title file in the prefix.
- [Add fix for PowerWash Adventure (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/82852f8c380e049381ff838b517034fb8cdf619b)https://github.com/Open-Wine-Components/umu-protonfixes/pull/251[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/82852f8c380e049381ff838b517034fb8cdf619b)
- Yuzusoft Game fixes (Yet Again)
- Add fix for UberSolder (ZP, Steam)
- Handle PermissionError in check_internet
- Add save import fix for Cardfight Vanguard Dear Days 2
- [Install](https://github.com/Open-Wine-Components/umu-protonfixes/commit/a9239c37f2e242fa2d921e3872cb06fdd4dba27b) [d3dcompiler_47](https://github.com/Open-Wine-Components/umu-protonfixes/commit/a9239c37f2e242fa2d921e3872cb06fdd4dba27b) [for LEGO® Pirates of the Caribbean (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/a9239c37f2e242fa2d921e3872cb06fdd4dba27b)https://github.com/Open-Wine-Components/umu-protonfixes/pull/249[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/a9239c37f2e242fa2d921e3872cb06fdd4dba27b)
- [Add fix for Deus Ex: Invisible War (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/2fed74f9c9de123d31be065811ee9ec8efafa7e8)https://github.com/Open-Wine-Components/umu-protonfixes/pull/248[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/2fed74f9c9de123d31be065811ee9ec8efafa7e8)
- [new file: gamefixes-steam/2552410.py (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/c363db52b2770ddbda4f73d352bcf2a9d19d2a03)https://github.com/Open-Wine-Components/umu-protonfixes/pull/246[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/c363db52b2770ddbda4f73d352bcf2a9d19d2a03)

## GE-Proton9-25
HOTFIX:

- update Dragon Age Inquisition xinput patch introduced in GE-Proton9-11 to fix a regression that caused performance issue in Black Desert Online and possibly other games: [doitsujin/dxvk#4676](https://github.com/doitsujin/dxvk/issues/4676) (thanks loathingKernel and Blisto)


## GE-Proton9-24

Proton:
- Added patch that adds PROTON_PREFER_SDL option. If `PROTON_PREFER_SDL=1` is set proton will not prefer hidraw and instead will expose both sdl and hidraw. it can fix input in a few games when not using steam input
- Added patch that adds PROTON_NO_WM_DECORATION (and WINE_NO_WM_DECORATION) option. If `PROTON_NO_WM_DECORATION=1` is set, it sets `WINE_NO_WM_DECORATION=1` which will disable window decorations. This can fix an issue where if clicking on a window border in some games in borderless window mode it would click through the border straight to the desktop. By disabling the window decorations it removes the pixel offset caused by them, which is what causes the mouse click confusion.
- Removed previously disabled nvidia latency reflex patches as they have now all been merged with the exception of the winevulkan patches. Winevulkan patches are now applied -- nvidia latency reflex should now work where available.
- updated wine to latest bleeding edge
- updated dxvk to latest git
- updated vkd3d-proton to latest git
- updated vkd3d to latest upstream
- updated dxvk-nvapi to latest upstream
- import steamclient changes from upstream
- import vrclient changes from upstream
- import proton changes from upstream
- fixed configure script issue with autodetection of podman or docker not working, --container-engine option no longer needs specifying during building
- ccache enabled by default in configure script, --enable-ccache option no longer needs specifying during building

umu-protonfixes:
- Add functionality to symlink save data from another game's prefix, a few games would benefit from this (Thanks UsernamesAreNotMyThing):
```
How this works

    Reads Steam's steamapps/libraryfolders.vdf file to find locations of known library folders.
    Iterates through each of the library folders to determine if it can find a compatdata/(APPID) folder in it.
    If it finds one, it will create a symlink in the current game's prefix to point to the location in the found prefix, at the location the game expects to find the save data folder for the other game.

Games impacted

    Final Fantasy VII Rebirth: Has bonus content (or something, I don't know what) for players with save data from FF7 Remake Intergrade, which would be found in the documents folder.
    Horizon Zero Dawn Remastered: Allows playing saves from the original Complete Edition, which are stored in the documents folder.
    Metaphor ReFantazio: Allows continuing from saves made in its demo, which uses a different ID and thus a different prefix.
    Utawarerumono (Utawarerumono: Prelude to the Fallen and Utawarerumono: Mask of Truth)

How to use the Function inside a protonfix:

def import_saves_folder(from_appid: int, relative_path: str)

Parameters:

    from_appid: The Steam app id for the game whose save data is desired in the prefix for the game you're trying to play.
    relative_path: The location in the drive_c/users/steamuser folder where the game expects the save data for the other game to be. You can find this by looking up the game on [PC Gaming Wiki](https://pcgamingwiki.com/).
    This function will have to be used in the fix scripts for each of the games that need it.
```

- [Add CPU limit for Hard Truck Apocalypse: Rise of Clans (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/5c1758e6185fcd7a9a40a7201f964ff8207423d2)https://github.com/Open-Wine-Components/umu-protonfixes/pull/224[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/5c1758e6185fcd7a9a40a7201f964ff8207423d2)
- [Add fix for CastleMiner Z (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/f1af20fbf51d87d7fdc9fcf200d1dcbfd3d70f5c)https://github.com/Open-Wine-Components/umu-protonfixes/pull/223[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/f1af20fbf51d87d7fdc9fcf200d1dcbfd3d70f5c)
- [Remove -showlinkingqr fix for HZD Remastered](https://github.com/Open-Wine-Components/umu-protonfixes/commit/c3a47b9b677483101825ddb00a3b7e73e348b774)
- [install d3dcompiler for metro last light redux on egs](https://github.com/Open-Wine-Components/umu-protonfixes/commit/6e89450e7429e32225954a0fbad706b01d17c092)
- [Add fix for Angelic Chaos: RE-BOOT! (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/5b5bef84519ad95327941ed099a12b98ad50bb24)https://github.com/Open-Wine-Components/umu-protonfixes/pull/222[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/5b5bef84519ad95327941ed099a12b98ad50bb24)
- [install d3dcompiler_47 for metro 2033 redux](https://github.com/Open-Wine-Components/umu-protonfixes/commit/697ae5ffac1fd92cf9db34da6157370388fcee0e)
- [Remove God of War Ragnarok fix (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/af264b04bf3d4f17480c46242de52ff8928de789)https://github.com/Open-Wine-Components/umu-protonfixes/pull/221[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/af264b04bf3d4f17480c46242de52ff8928de789)
- [Add save detection fix for HZD Remastered](https://github.com/Open-Wine-Components/umu-protonfixes/commit/dc4fd0623667546c1e2c7ca2ec70f7106ba1d961)
- [add dll overrides for dino crisis (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/7b8c2bb7ca5201002de16d8a077534d1fc080e30)https://github.com/Open-Wine-Components/umu-protonfixes/pull/219[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/7b8c2bb7ca5201002de16d8a077534d1fc080e30)
- [Add save detection fix for FF7 Rebirth](https://github.com/Open-Wine-Components/umu-protonfixes/commit/45dccddc64537cd1da93d8f1a1f331588aa49af2)
- [Add save import functionality](https://github.com/Open-Wine-Components/umu-protonfixes/commit/384d447032f0674a81a90d9e1e48485f39c3dd49)
- [Install vcrun2022 for all Epic titles by default (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/8076f762d560fadf17e9e0ec74f2f4b1a0c193cc)https://github.com/Open-Wine-Components/umu-protonfixes/pull/216[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/8076f762d560fadf17e9e0ec74f2f4b1a0c193cc)
- [Update Middle-earth: Shadow of War (GOG/Steam) (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/0cae93d34f1ae29443bae0c1ef83269d4892d07c)https://github.com/Open-Wine-Components/umu-protonfixes/pull/213[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/0cae93d34f1ae29443bae0c1ef83269d4892d07c)
- [Add Are You Smarter Than A 5th Grader (EGS) (](https://github.com/Open-Wine-Components/umu-protonfixes/commit/422c776cce405184c88cafcc9b93e57addac3a3d)https://github.com/Open-Wine-Components/umu-protonfixes/pull/214[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/422c776cce405184c88cafcc9b93e57addac3a3d)

## GE-Proton9-23

Upstream:

- update wine to bleeding-edge (fixes battle.net broken updates)
- update dxvk to latest git
- update vkd3d-proton to latest git
- update dxvk-nvapi to latest git
- update vkd3d to latest git
- import upstream proton game fixes

Patches:
- proton: preserve drive letter for different mount points #129 (thanks loathingKernel)
- wine: add fix for Vanguard: Saga of Heroes (thanks loisgomez) -- triggered with SteamGameId=218210

Protonfixes:

- Add Project Torque (https://github.com/Open-Wine-Components/umu-protonfixes/commit/2f969d8aeea17c979cc8b3dbab1e7f47da7dfb61)- Add fix for Middle-earth: Shadow of War (GOG) (https://github.com/Open-Wine-Components/umu-protonfixes/pull/209[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/61cf7698df8ffee04746c1cd20487f58228ad4da)
- Add launcher skip for X-Blades (https://github.com/Open-Wine-Components/umu-protonfixes/pull/206[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/4d7215c95093f4910c77174d80cfdd9224c07813)
- Add directplay for Total Annihilation (https://github.com/Open-Wine-Components/umu-protonfixes/pull/196[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/2abbeb508355d1739f9b83bf7178609e8ade1885)
- Add fix for Sifu (EGS) (https://github.com/Open-Wine-Components/umu-protonfixes/pull/195[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/d8933250dabc07b5457ed4de9b222a07e7611a3f)
- Add fix for [REDACTED] (EGS) (https://github.com/Open-Wine-Components/umu-protonfixes/pull/194[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/48fcb33edd2910572e990dc6c75b52b7a8c1f0ce)
- Add fix for Super Meat Boy(EGS) (https://github.com/Open-Wine-Components/umu-protonfixes/pull/193[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/fa14101a449b10ca076989dfa16307433ce5a4d1)
- Add fix for BioShock Remastered and BioShock 2 Remastered (EGS) (https://github.com/Open-Wine-Components/umu-protonfixes/pull/192[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/9982ec315339059634ba3f6283a7ba4d4bd8a71f)
- Add DirectPlay to SpellForce 1 and 2 titles for Multiplayer (https://github.com/Open-Wine-Components/umu-protonfixes/pull/190[)](https://github.com/Open-Wine-Components/umu-protonfixes/commit/4eef22e273008d65111c22db849dcd9b74414b7e)


## GE-Proton9-22

Upstream:

- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- dxvk-nvapi updated to latest upstream proton
- Disable nvapi for Assassin's Creed Syndicate.
- Disable nvapi for Simulakros and Simulakros Demo.
- Enable Xalia for games 0.4.5 is expected to fix.
- Update Xalia to 0.4.5.

UMU-Protonfixes:

- Add fix for Identity V
- Add fix for Ghostrunner 2
- Remove DXVK_NVAPI_GPU_ARCH workaround for Indiana Jones and the Great Circle
- Remove disabling NVAPI for Assassin's Creed: Syndicate -- fixed upstream
- Automatically install Ubisoft Connect for multiple old Ubisoft games that still ship the uPlay installer
- Add Kao the kangaroo
- Add Redout: Enhanced Edition
- Add fix for Bus Simulator 21 Next Stop
- Create fix for Hell Yeah!
- Add Dungeon Siege 1 and 2 Multiplayer fixes
- Add all missing GOG versions of the BioShock titles and link them to steam fixes
- Remove -nointro for BioShock 2 Remastered and add all missing BioShock titles
- Delete Final Fantasy VII fixes
- Remove Crysis (17300) fixes
- Remove exe redirect
- Remove exe redirect for FF9
- Create fix for From Dust (33460)

UMU-Database:

- Add Ghostrunner 2 (EGS)
- Add Identity V
- Added Ys I and II Chronicles+ to the database
- Add Kao the kangaroo (2022)
- Added fallout new vegas
- Add Redout: Enhanced Edition
- Add Bus Simulator 21 Next Stop (EGS)
- Add Dungeon Siege 1 and 2 titles
- Add BioShock 1 + 2 titles


## GE-Proton9-21

Upstream:

- imported piper + PROTON_VOICE_FILES changes
- imported misc proton game overrides
- mono updated to 9.3.1
- icu 64 and 32 bit changes imported
- wine updated to latest bleeding edge
- dxvk updated to latest git
- dxvk-nvapi updated to latest upstream commit
- vkd3d-proton updated to latest git
- vkd3d switched from valve version to upstream wine version (same change was made upstream)

Patch:

- Backported wine bug fix patch 56653 for GetLogicalProcessorInformation, fixes edge case crash on some systems for a few games, notably baldurs gate 3 and divinity original sin 2 (thanks mx-moth)

Protonfixes:

- Add fix for dirt 3 outside of steam (thanks polluxau)
- Remove no longer needed Disgaea 4 fix (thanks UsernamesAreNotMyThing)
- Added fix for Teenage Mutant Ninja Turtles Shredders Revenge (thanks FranjeGueje)
- Add fix for The Callisto Protocol (thanks FranjeGueje)
- Remove redundant dinput8 overrides -- dinput8 is now default n,b in Proton Bleeding Edge (thanks Blisto91)
- Add fix Bright Memory (thanks loathingKernel)
- Disable Esync and Fsync for Supreme Commander (thanks UsernamesAreNotMyThing)
- Added protonfix for SteamDeck=1 for Dauntless on steam

## GE-Proton9-20

Hotfix:
- Revert DRI_PRIME auto-setting (broke too many non-standard setups)
- DXVK updated with dxvk.hideIntegratedGraphics = True for Diablo IV (doitsujin/dxvk@125f0ac) to resolve the grey screen issue on systems with AMD iGPU + dGPU.


## GE-Proton9-19

- bump wine to latest bleeding edge
- bump dxvk to latest git
- bump vkd3d-proton to latest git (contains additional MH Wilds fix)
- bump dxvk-nvapi to latest git
- import upstream lsteamclient changes
- import upstream vrclient changes
- add xdefiant patch (thanks tperalta82)
- auto-apply DRI_PRIME=1 when more than one gpu is detected. This allows Diablo IV to get passed the grey screen on igpu+dgpu systems.
- add protonfixes for silent hill 3 video playback
- add protonfixes for Horizon Zero Dawn Remastered internet connection (thanks UsernamesAreNotMyThing)

## GE-Proton9-18

Hotfix:
- Add missing proton script python uuid import (which broke prefix creation)


## GE-Prooton-17

Proton:
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- dxvk-nvapi updated to latest git
- ICU building + linking imported from upstream
- misc proton script fixes imported from upstream

Protonfixes:
- Audio fix for Mini Ninjas (thanks UsernamesAreNotMyThing)
- Fix typo'd mod support for ES: Oblivion (thanks MaxBosse)
- Disable esync/fsync in Disgaea 4 to prevent crash (thanks UsernamesAreNotMyThing)

Nothing major here, just a refresh of various parts that need updates from git, mostly to add new video playback fixes from upstream proton.

## GE-Proton9-16

Proton:

- import upstream makefile changes
- import upstream proton changes
- import upstream steam_helper changes
- import upstream vkd3d-shader changes
- update wine to latest bleeding edge
- updated dxvk to latest git
- update vkd3d-proton to latest git
- update dxvk-nvapi to e4bad70

Protonfixes:

- fixed issue with game_titles not being pulled correctly for UMU
- game_titles are now looked up as part of included umu-database csv instead of trying to send online website api call
- games run with UMU will now have /mnt,/run/media,/media/, and the user's home folder added as drives u:,v:,w:,x: respectively inside the prefix if they are not empty. This is to allow users to install or import games outside of the prefix more conveniently. A typical scenario for this would be if you have your games pre-installed on a different mounted drive, or somewhere else in your home folder outside of the prefix and you want to add them without reinstalling the game, OR if you want to install the game to one of those mounts instead of the C:\ drive inside the wine prefix. With steam, users don't really have to worry about this because steam handles the drive mounts and the install locations, however we found that outside of steam users were trying to use the Z: drive (which is symlinked to root (/)) -- which is of course containerized and read only, and therefore also unable to provide a proper drive size, resulting in users being told they don't have enough space. With the new drives added into the prefix it should fix this, allowing users to access their mount locations or existing game folders for installation or importing via the new drives instead of Z:.
- Mod support for various bethesda games has been added (Thanks Root-Core). If a mod executable is found for bethesda games it will launch the mod executable instead of the original:
 mapping = {
 '22380': ('FalloutNV.exe', 'nvse_loader.exe'), # Fallout New Vegas
 '22370': ('FalloutLauncher.exe', 'fose_loader.exe'), # Fallout 3
 '377160': ('Fallout4Launcher.exe', 'f4se_loader.exe'), # Fallout 4
 '22330': ('OblivionLauncher.exe', 'obse_loader.exe'), # Oblivion
 '72850': ('SkyrimLauncher.exe', 'skse_loader.exe'), # Skyrim
 '489830': ('SkyrimSELauncher.exe', 'skse64_loader.exe'), # Skyrim SE
 '1716740': ('Starfield.exe', 'sfse_loader.exe') # Starfield
 }.get(game_id, ('', ''))
- protonfix added for metal gear solid 2 (thanks FranjeGueje)
- protonfix for Kindom Hearts HD Remix added for steam version (already existed for egs version) (thanks Internetbestfriend)
- protonfix added for Gothic Playable Teaser (thanks Root-Core)
- Star Citizen protonfix updated (no longer requires EAC workaround)


## GE-Proton9-15

Hotfix build:

Proton:

- Updated wine to latest bleeding edge -- fixes regression in video playback from 9-14
- Updated dxvk to latest git -- fixes regression which causes black textures and stuttering on NVIDIA cards.
- Updated vkd3d-proton to latest git
- import upstream changes for lsteamclient
- update xalia to 0.4.4

Protonfixes:

- Remove deprecated workaround for Total War Rome 2


## GE-Proton9-14

Proton:

- Update wine to latest bleeding edge
- Update dxvk to latest git
- Update vkd3d-proton to latest git
- Update dxvk-nvapi to latest git
- Import upstream proton changes
- Update mono to 9.3.0
- Rebase wine-staging

Protonfixes:

- Added god of war ragnarok SteamDeck=1 workaround (thanks UserNamesAreNotMyThing)
- Added Star Citizen libcuda nvidia fix (thanks ProjectSynchro)
- Added fix for Plain Site (thanks iodream)
- Added fix for Worms: Blast (thanks iodream)
- Remove deprecated Sleeping Dogs: DE fix
- winetricks now built from source
- Elden Ring fix updated (thanks UserNamesAreNotMyThing)

## GE-Proton9-13

Hotfix:

- Update vkd3d-proton to latest git to include World of Warcraft MSAA fix

proton:

- wine updated to latest bleeding edge
- dxvk updated to latest git
- proton upstream fixes added

Additional:

- protonfixes updated to latest git

## GE-Proton9-12

- added latest upstream proton changes
- added latest upstream steamclient changes
- updated wine to latest bleeding edge
- updated dxvk to latest git
- updated vkd3d to latest git

protonfixes:

- libmspack, xrandr, cabextract are now built as part of the proton-ge build process instead of being included as prebuilt binaries (thanks R1kaB3rN)
- winetricks updated to latest git
- star citizen protonfix updated (thanks marcan)
- fix added for Full Metal Daemon Muramasa (thanks R1kaB3rN)
- fix install location of xlive.dll for xliveless (thanks ProjectSynchro)
- add fix for Bully: Scholarship edition (thanks Root-Core)
- add fix for Dirt 2 (thanks ProjectSynchro)
- add fix for CYGNI: All Guns Blazing (thanks Root-Core)

## GE-Proton9-11

- Update wine to latest bleeding edge
- Update dxvk to latest git
- Update vkd3d-proton to latest git
- Import upstream proton changes
- Rebase staging
- Add xinput patch for Dragon Age: Inquisition ( thanks cammoore1 )

Protonfixes:

- Add protonfix and steamgameid envvar to trigger Dragon Age: Inquisition xinput patch (allows to work with EA version in umu)
- Add protonfix for Flowers - Le Volume series (thanks R1kaB3rN)
- Add protonfix for The Last Blade (thanks ranplayer)
- Add protonfix for GOG Beyond Good and Evil (thanks ImLinguin)
- Add protonfix for WRC4 (thanks ToRRen1812)

## GE-Proton9-10

- Updated wine to latest bleeding edge
- Updated wine-mono to 9.2.0
- Updated dxvk to latest git (which includes d8vk now)
- Removed d8vk build options as it's part of dxvk now
- Updated proton script so that d8vk is enabled by default as part of dxvk's files
- Updated vkd3d-proton to latest git
- protonfixes: added EAC fix to allow elden ring to run even if dlc not owned

## GE-Proton9-9

Hotfix:
- When I updated winetricks in 9-8 I forgot to make it executable. This fixes it so winetricks is executable again.


## GE-Proton9-8

- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3ed-proton updated to latest git
- dxvk-nvapi updated to latest git
- steam client changes pulled in from upstream
- vrclient changes pulled in from upstream
- various game quirk fixes pulled in from upstream (Farlight 84, MultiVersus, Bad Mojo Redux, (Arcanum: Of Steamworks and Magick Obscura)
- umu clients can now run winetricks verbs (Thanks R1kaB3rN)
- added pending patch for DXGI_FORMAT_R8G8B8A8_UNORM on d2d_wic_render_target_init needed for Alt:V -- GTA V custom client (Thanks S0P4)
- staging patches rebased (minor)
- fsr patch rebased (minor)
- protonfixes: winetricks updated to current git
- protonfixes: winetricks vcrun2022 sha256 hashes updated for vcrun2022 (Winetricks/winetricks#2235)
- protonfixes: fix added for Contractors VR (thanks ToRRent1812)
- protonfixes: fix added for gog: resident evil (thanks ImLinguin and keenanweaver)

## GE-Proton9-7

HOTFIXES:
- update FSR patchset, to fix colour issue on HD Graphics 630 (thanks loathingKernel)
- proton: Fix typo for calling winetricks gui with protontricks (thanks R1kaB3rN)
- steam_helper: import upstream changes
- build: import upstream changes
- dxvk: update dxvk
- wine: update bleeding edge -- Adds FULLSCREEN_PRESERVE_WINDOW_SIZE option to enable fullscreen workaround for preserving window size.


## GE-Proton9-6

Nothing too crazy with this release, mostly just importing upstream changes from Valve this time around.

- Persona 4 Golden video fixes have been re-added.
- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- upstream proton changes added
- upstream steamclient changes added
- upstream wineopenxr changes added


## GE-Proton9-5

- added TCP_KEEP patches needed for Star Citizen 2.0 launcher
- updated wine to latest bleeding edge (fixes Apex Legends)
- updated dxvk to latest git
- updated vkd3d-proton to latest git
- updated dxvk-nvapi to match upstream
- updated various build files to match upstream
- updated steam client to match upstream
- added upstream cpu topology fixes
- protonfixes: Add fix for The Witcher 2: Assassins of Kings Enhanced Edition (thanks R1kaB3rN)
- protonfixes: Add fix for COJ Gunslinger (thanks Tiagoquix)
- protonfixes: Add fix for Total War: Shogun 2 (thanks Crumb5)
- protonfixes: Update Oddworld: Munch's Oddysee fix (thanks doZenn)
- protonfixes: Add fix for Oddworld: Abe's Oddysee (thanks doZenn)
- protonfixes: Add fix for Overlord II (thanks doZenn)
- protonfixes: Add fix for Stranger's Wrath HD (thanks doZenn)
- protonfixes: Add fix for Ducati World Championship (thanks doZenn)
- protonfixes: Add fix for Add fix for Café Stella and the Reaper's Butterflies (thanks R1kaB3rN)
- protonfixes: Add fix for Add fix for Sabbat of the Witch (thanks R1kaB3rN)
- protonfixes: Add fix for Add fix for Riddle Joker (thanks R1kaB3rN)
- protonfixes: Add fix for Add fix for Senren * Banka (thanks R1kaB3rN)
- protonfixes: Add fix for (Newest) Many WMP9 Video Playback fixes for Yuzusoft VN's (thanks R1kaB3rN)

## GE-Proton9-4

- hotfix: fix issue with protonfixes not getting applied (R1kaB3rN)
- vkd3d-proton: update to work around halo infinite bug HansKristian-Work/vkd3d-proton@1d73fdc

## GE-Proton9-3

    COPYPREFIX=1 option added. What this does:

By default steam stores the wine prefixes in the steam library where the game is installed under SteamLibrary/steamapps/compatdata/ as well as shader cache files in shadercache/. When 'Steam Deck' session aka gamescope session is used, the -steamdeck option is appended to steam. This causes the default path for prefix compatdata and shadercache to change to the default steam install location ~/.steam/steam/steamapps/compatdata (or shadercache). This can be problematic if you are say for example switching from normal desktop steam to steamdeck. Or for example if you have a portable hard drive or SD card you keep your games on to use between the two. If you did something like say install mods for a game or played a game that doesnt work with cloud saves on the desktop, the prefix would not get used when you move the drive over from the desktop to steamdeck. Instead steamdeck would try to make a new one. The same goes in reverse for if you play games on the steam deck and try to move the game drive or sd card to a desktop.

What COPYPREFIX=1 DOES is if -steamdeck is applied it will check if a prefix exists on the game partition/drive. If it does, it will then WIPE the steamdeck prefix, and replace it with the one from the game partition/drive. . It does this with shader cache as well. This way steam will pick up your mods/saves that you had on your desktop or other PC you used the drive on before.

Alternatively, if -steamdeck is NOT applied -- it works in reverse. It will try to wipe the prefix on the game partition, and replace it with the one in steamdeck's default location. It does this with shader cache as well. A good use case for the reverse of the desktop -- say you've put in a ton of hours on a game with saves that don't work with steam cloud saving -- or have a bunch of mods you've applied on a game on your steam deck -- then you want to migrate to your desktop. In this case, put steam in desktop mode. Close steam then re-open it from the terminal using the steam command so that -steamdeck is NOT applied, then you can use COPYPREFIX to copy the steamdeck prefix to your game's partition/drive.

Again to clarify usage scenarios:

Steam launched in deck mode (-steamdeck applied) or from terminal with -steamdeck = copy FROM game partition prefix TO steamdeck prefix

OR

Steam launched from desktop shortcut or terminal without -steamdeck -- copy FROM steamdeck prefix TO game partition prefix.

How to use:

Put COPYPREFIX=1 %command% in the game launch options. When you run the game it will copy the prefix. You can remove the option afterwards.

Please be careful when using this, it wipes the destination prefix contents before copying.

Other updates:
-wine updated to latest bleeding edge
-dxvk updated to latest git
-vkd3d-proton updated to latest git
-imported upstream proton changes
-imported upstream steamclient changes

Protonfixes:

    Add XAudio 2.9 verb for Space Engineers
    Update Cease to Breathe fix
    fix audio for in-game videos YOU and ME and HER: A Love Story
    Game fix for Fallout 76 -- this one needs a double check. It adds faudio to the prefix, but faudio is already built into proton's wine. Not sure if this is still needed.

UMU:

    add a way to run winetricks within proton on the fly
    Many refactors in protofixes by R1kaB3rN and Root-Core


## GE-Proton9-2

- wine updated to latest bleeding edge
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- dxvk-nvapi updated to latest git
- upstream proton changes added
- upstream steamclient changes added
- ULWGL-protonfixes renamed to umu-protonfixes per upstream project
- previous noted wmv playback regression appears to be fixed now -- working with ultimate marvel vs capcom 3 again.


## GE-Proton9-1

Proton:

    Pulled in upstream changes from proton 9 bleeding edge
    wine updated to Proton 9 bleeding edge
    dxvk updated to latest git
    vkd3d updated to latest git

Wine:

    All previous proton-ge patches rebased to proton 9 (thanks for the FSR rebase loathingKernel)
    Star Citizen EAC patch removed, no longer needed, instead currently uses protonfix with EOS_USE_ANTICHEATCLIENTNULL=1
    Wine-staging rebased on top of proton 9 bleeding edge wine

Protonfixes:

    core count fix added for farcry primal (allows game to run)
    added ulwgl entry for egs version of farcry primal
    core count fix added for farcry 2
    added ulwgl entry for uplay and egs versions of farcry 2
    core count fix added for far cry blood dragon
    added ulwgl entries for uplay and egs versions of far cry blood dragon
    added ulwgl entries for uplay and egs version of farcry 3
    added ulwgl entries for uplay and egs versions of farcry 4
    added ulwgl entry for egs version of uncharted legacy of thieves collection
    added fixes for Trails in the Sky 1-3 and ulwgl entries for the gog versions (thanks keenanweaver)
    added core count fix for New World
    added zoom games platform for ulwlgl
    added fix for duke nukem manhatten project zoom edition
    added fixes and ulwgl entries for the gog version of Soldier of Fortune II (thanks keenanweaver)
    added fix for Street Racing Syndicate (thanks doZennn)
    added fix and ulwgl entry for zoom version of hardwar (thanks keenanweaver)
    added fix for They Are Billions and ulwgl entry for gog version (thanks zocker-160)
    added fix for black screen in Grim Dawn and add ulwgl entry for gog version (thanks Aqa-Ib)
    added fix for Dirt 3 complete edition
    added fix for Postal III (thanks doZennn)
    added fixes for Incoming trilogy (thanks doZennn)
    fixed assetto corsa dotnet not installing (game runs again)
    added fix and ulwgl entry for GOG version of Silent Hill 4 (thanks keenanweaver)
    added fix and ulwgl entry for GOG version of Wheel of Time (thanks keenanweaver)
    added fix for Gabriel Knight 3 (thanks marianoag)
    added fix for Gobliiins 5 (thanks marianoag)
    added fix for Ceville (thanks marianoag)
    added fix for Nine Witches: Family Disruption (thanks marianoag)
    xrandr added to protonfixes for screen resolution detection -- this is needed for some games like gothic/gothic 2 (fixes for those those games are still a work in progress)
    added fix which wil skip running winetricks in protonfixes if no internet connection is available. A winetricks check is performed on every run. If a winetrick is found to be missing it tries to install it. During that time it will check if there is an internet connection available. If there is not one, the winetrick is skipped until the next time the game is run and subsequently the winetrick.)

Known Issue:

    wmv video playback regression in some games (one example being Ultimate Marvel vs Capcom 3). This is a known regression in upstream proton and they are aware/working on it.


## GE-Proton8-32

HOTFIX:

- fix wine subcommands not working using ulwgl (winecfg, console, etc)

Protonfixes:

- Add video playback fixes for all Agarest games (Generations of War/Zero/2/Mariage)

## GE-Proton8-31

Proton:

- updated wine to latest bleeding edge, allows helldivers to run
- updated vkd3d-proton to latest git
- updated dxvk to latest git

ULWGL:

- added fix for older games to properly set CWD (current working directory) if executable is not inside the wine prefix

GStreamer:

- fixed this annoying ass unclosable wayland window from popping up when a game uses gstreamer:
![image](https://github.com/GloriousEggroll/proton-ge-custom/assets/11287837/0b3174c0-6f55-479b-a28a-d92b8a82b449)

Original upstream bugs + fix:
- https://gitlab.freedesktop.org/gstreamer/gstreamer/-/issues/2997
- https://gitlab.freedesktop.org/gstreamer/gstreamer/-/merge_requests/5511
- https://gitlab.freedesktop.org/gstreamer/gstreamer/-/merge_requests/5509

Protonfixes:

- added fixes for Dark and Darker (thanks nmlynch94)
- updated BDO fixes to work with standalone
- updated yakuza 5 cutscenes fixes to work on non-steam versions

General:

- cleaned up various no longer required patches (either upstreamed or already fixed)

## GE-Proton8-30

Hotfix:

- fixed EAC not getting loaded. During my ULWGL changes I accidentally made it so steam games werent running using steam.exe inside the prefix... which of course broke EAC games. The code snippet involved is needed so that non-steam games don't try to run using steam.exe and thus dont create the Steam_API error. woops. fixed now.

## GE-Proton8-29

- hotfix: updated proton bleeding edge to include tekken 8 online match disconnect fix
- updated vkd3d-proton
- fix issue with drive_c symlink during prefix creation when using ulwgl (it's now possible to run scripted game installations using ulwgl and proton-ge)

Files will attach when build action finishes: https://github.com/GloriousEggroll/proton-ge-custom/actions

## GE-Proton8-28

- fixed `[S_API FAIL] SteamAPI_Init() failed; no appID found.` from being reported when running non-steam games
- non-steam games will now run using wine inside proton rather than calling steam.exe with wine then the game inside steam -- this goes alongside the API failure fix
- controller axis patch added from 8-27 has been removed as it is now properly upstreamed
- added ULWGL support for non-steam games (https://github.com/Open-Wine-Components/ULWGL)
- beamng VR patch removed per request by developers, they have stated they will fix the issue in 0.32 (https://www.beamng.com/threads/experimental-virtual-reality.94206/page-27#post-1674152)
- black desert online now works

Protonfixes:

- now using ULWGL-protonfixes
- can now call the winetricks gui using util.protontricks('gui')
- winetricks now performs an internet check before attempting any downloads
- fixed long standing issue with protontricks not being able to install dotnet4* using anything newer than proton 5. works now and no longer requires proton 5.
- fixed dll overwrites in winetricks, no longer need to maintain a massive list of specific overwriteable dlls in proton
- protonfixes added for Catherine Classic -- videos now fully working
- protonfixes added for Ys Origin -- videos now fully working
- protonfixes for Age of Wonders -- videos now fully working
- protonfixes added for Model 2 emulator
- protonfixes added for Alien Breed: Impact
- protonfixes added for Alien Breed 2: Assault
- protonfixes added for Alien Breed 3: Descent
- protonfixes added for Black Desert Online NOSTEAM=1 option. Launch game like `NOSTEAM=1 %command%` to launch non-steam standalone version.

Files will auto-attach to release when finished building in Actions: https://github.com/GloriousEggroll/proton-ge-custom/actions

## GE-Proton8-27

- Disabled Nvidia Latency Reflex patches. After discussion with dxvk devs they are currently deemed problematic and need more work, and are known to currently cause stutters in games even when the feature is disabled. We will re-enable the patches when they are ready.
- Fixed Farlight 84 patch that was missing a lock causing problems in SDL games
- Backported a fix for HID devices with more than 8 axis https://bugs.winehq.org/show_bug.cgi?id=55660

## GE-Proton8-26

- updated wine to bleeding edge
- updated dxvk to git
- updated vkd3d-proton to git
- updated dxvk-nvapi to latest upstream proton
- pulled in latest upstream proton bleeding edge changes
- added farlight 84 patch update
- VR fix for Beam.NG.Drive added ([#106](https://github.com/GloriousEggroll/proton-ge-custom/pull/106) thanks gamingdoom)
- NVIDIA Reflex implemented ([#104](https://github.com/GloriousEggroll/proton-ge-custom/pull/104) thanks loathingKernel)

protonfixes:

- unified fix for cpu topology workaround ([GloriousEggroll/protonfixes#167](https://github.com/GloriousEggroll/protonfixes/pull/167) thanks Root-Core)
- unified fix for protonaudioconv workaround ([GloriousEggroll/protonfixes#168](https://github.com/GloriousEggroll/protonfixes/pull/168) thanks R1kaB3rN)
- unified fix for xliveless xlive workaround added ([GloriousEggroll/protonfixes#170](https://github.com/GloriousEggroll/protonfixes/pull/170) thanks Root-Core)
- unified fix for esync/fsync enable/disable added ([GloriousEggroll/protonfixes#169](https://github.com/GloriousEggroll/protonfixes/pull/169) thanks R1kaB3rN)
- cutscene audio in BlazBlue Centralfiction workaround added (thanks spifferoo)
- game fix added for Renegade Ops (thanks Root-Core)
- cleanup of deprecated LAA, dxvk-async, and win32 helper functions (thanks R1kaB3rN)
- cutscene audio fix for The Great Ace Attorney Chronicles workaround added (thanks eagleflo)
- game fix added for The Forest (thanks Root-Core)
- updated fix for Super Naughty Maid 2 (thanks R1kaB3rN)

## GE-Proton8-25

HOTFIX:

- Remove Baldur's Gate 3 launcher workaround (no longer needed)
- Add mpegvideo codec to ffmpeg, should complete Crimson Skies, Azumanga Fighter and possibly a lot of other early 2000s games. (thanks loathingKernel)

FYI: github Actions builds the release files now. If they are not attatched wait an hour or so and github Actions will attach them when finished building:

https://github.com/GloriousEggroll/proton-ge-custom/actions/runs/6950027102

## GE-Proton8-24

- Added protonfix for Fable III
- Added yakuza 5 cutscenes fix (thanks NishiyamaPedro) https://gitlab.winehq.org/wine/wine/-/merge_requests/4244
- updated Farlight 84 fix (thanks OOOOOF123) https://gitlab.winehq.org/wine/wine/-/merge_requests/4428
- Added D8VK to proton for DirectX 8 games. Disabled by default, need to use PROTON_ENABLE_D8VK=1 to use it. (thanks loathingKernel)
- Enabled vc1image,mpeg1video,mp2 decoders in ffmpeg for Crimson Skies (thanks loathingKernel)
- Enabled indeo5, adpcm_ms decoders in ffmpeg for Mafia (thanks loathingKernel)
- Fixed github actions (thanks loathingKernel)
- imported upstream VR changes
- imported upstream steamclient changes
- imported upstream Resident Evil 2,3,7,8, Hogwarts Legacy nvapi overrides
- imported upstream Hogwarts Legacy amd ags override
- updated dxvk to master
- updated vkd3d-proton to master
- updated wine to bleeding edge

## GE-Proton8-23

- added reverts for vrclient to allow VRChat to work again (pending proper fix from valve: [ValveSoftware#1199 (comment)](https://github.com/ValveSoftware/Proton/issues/1199#issuecomment-1800923686))
- the gstreamer plugin build options have been re-worked. Rather than enabling everything under the sun, we've now manually enabled each option that was reported as enabled in previous builds, and disabled the rest. This was done to more align with what Valve is doing and to allow a clearer picture of what may be missing from Valve's proton rather than taking wild guesses. Doing this may allow Valve a better idea of additional codecs/filters that might be missing in case they need and/or can be enabled. (thanks loathingKernel for taking the time to do this)
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- wine updated to latest bleeding edge

## GE-Proton8-22

- Alan Wake 2 HDR fixup added from upstream: [ValveSoftware/wine@1182ef7](https://github.com/ValveSoftware/wine/commit/1182ef740346c62b76992f425593fa72e23203a7)
- FAudio WMA3 support added from upstream: [ValveSoftware/wine@8855b75](https://github.com/ValveSoftware/wine/commit/8855b754068988adab22c50aa8c3a84075c2cd4f)
- protonfix: Add fix for NUKITASHI (thanks R1kaB3rN)
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- wine updated to latest bleeding edge

## GE-Proton8-21

- fixed washed out colors on some games with FSR disabled and incorrect screen resolution applied (such as Deep Rock Galactic) -- thanks loathingKernel
- fixed crash in DOOM Eternal on clean prefix due to incorrect screen resolution detection when FSR disabled -- thanks loathingKernel
- Rebased and re-added more accurate screen resolution detection for FSR -- thanks loathingKernel
- imported upstream patch needed for libreVR Revive https://bugs.winehq.org/show_bug.cgi?id=54687
- updated wine bleeding edge
- updated vkd3d-proton

## GE-Proton8-20

HOTFIX:

- updated world of warships workaround patch with proper fix, no longer requires environment variable (thanks OOOOOF123)

## GE-Proton8-19

HOTFIX:

Added workaround that fixes World of Warships login hang introduced in upstream proton since GE-Proton8-5:
[ValveSoftware#333 (comment)](https://github.com/ValveSoftware/Proton/issues/333#issuecomment-1763560466)

## GE-Proton8-18

HOTFIX:

For some reason the Alan Wake protonfix was missing from the last release even though it was noted in the release notes. This is a small hotfix to actually add it this time.

## GE-Proton8-17

- added protonfix for Alan Wake (thanks FozziHi)
- added protonfix for Batman Arkham Asylum (thanks FozziHi)
- added protonfix for Tokyo Necro (thanks R1kaB3rN)
- added protonfix for The Song of Saya (thanks R1kaB3rN)
- added protonfix for YOU and ME and HER: A Love Story (thanks R1kaB3rN)
- added upstream patch to allow R6 Siege to launch again (https://gitlab.winehq.org/wine/wine/-/merge_requests/3777) (multiplayer still does not work due to anticheat)
- added fixup for resolution calculation when WINE_FULLSCREEN_FSR is used (thanks Ph42oN and loathingKernel)
- import upstream proton build changes
- import upstream VR changes
- update vkd3d-proton
- update dxvk
- update wine to bleeding-edge

## GE-Proton8-16

- imported build changes from upstream proton
- update wine to latest bleeding edge
- updated dxvk to latest git
- updated vkd3d-proton to latest git
- added patch to fix genshin impact crash on opening long urls (thanks iglu47 and Awekening on discord)
- protonfixes: removed various no longer needed video playback fixes for resident evil games (thanks Bitwolfies)

## GE-Proton8-15

- Upstream proton symstore fixes added
- dxvk updated to git
- vkd3d-proton updated to git
- proton-wine updated to bleeding edge
- protonfixes: added update to remove no longer needed mafia DE launcher workaround, fix physx install on mafia DE (thanks Bitwolfies)

## GE-Proton8-14

- removed previously added ealink patch (turned out to be a Legendary launcher bug, not a wine bug. Pending on Legendary side: derrod/legendary#595)
- vkd3d-proton updated to latest git
- vkd3d updated to upstream proton version
- dxvk updated to latest git
- gstreamer updated to 1.22.5
- dav1d updated to 1.2.1
- imported upstream lsteamclient changes
- imported upstream media converter changes
- winemono updated to 8.0.1
- upstream proton overrides imported:
[c954b31](https://github.com/GloriousEggroll/proton-ge-custom/commit/c954b311fb9f7260bbb478c897f3a08237da3613)
[98ee282](https://github.com/GloriousEggroll/proton-ge-custom/commit/98ee282c2e9013188d8ebae2299043accabc5d2a)
[979d582](https://github.com/GloriousEggroll/proton-ge-custom/commit/979d582e84eb1d4f82d578549270b213cdcf6cbb)
[92be0cd](https://github.com/GloriousEggroll/proton-ge-custom/commit/92be0cd79288f90d690c6bc7c440ed0687f262a2)
- protonfixes: Remove several deprecated workarounds: Monster Hunter Rise, Horizon Zero Dawn, Mass Effect: LE, Madia Definitive Edition (thanks Bitwolfies)
- protonfixes: Fix for Star Trek Online black/empty launcher window (thanks dunconio)
- protonfixes: Restore audio in cutscenes in Atelier Ryza trilogy (thanks salixor)
- protonfixes: use older winetricks version for Proton 5.0 (thanks skryvel)

## GE-Proton8-13

-HOTFIX-

steam helper MR ValveSoftware#6555 re-added and updated.
Allows -northstar to work with Titanfall 2 while not breaking other games that use bash script launchers.
This also allows other launch options to be used alongside -northstar option, regardless of arguement ordering (ie -northstar -novid, or -novid -northstar).
This MR also allows launch options to be used with EA games (link2ea commands).

Updated Titanfall 2 protonfix to restore original Titanfall2.exe if NorthstarLauncher.exe symlink was previously used.
(the -northstar option does not use/need NorthstarLauncher.exe, it works instead via wsock32 override)

## GE-Proton8-12

- FSR is no longer enabled by default as it was found to limit in-game resolutions in some games. To enable/use it you will need WINE_FULLSCREEN_FSR=1 alongside the usual options.
- Added patch to allow Farlight 84 to not crash at the main menu
- Reverted ValveSoftware#6555 which caused several games since GE-Proton8-4 which used batch scripts to not work properly, including Guilty Gear Xrd,Escape from Monkey Island,Memento Mori
- Added protonfix to allow Titanfall 2 '-northstar' launch option to work without patching steam helper.
- Protonfix added for DCS World steam edition (thanks skryvel)
- Protonfix added for Assetto Corsa (thanks skryvel)
- Protonfix added for Persona 5 Strikers audio (thanks marianoag)
- Protonfix added for Shin Megami Tensei III Nocturne HD Remaster audio (thanks marianoag)
- Protonfix added for Memento Mori logo hang and broken videos (thanks marianoag)
- Protonfix added for Tex Murphy: Overseer (thanks marianoag):
Digital Sound Initialization Error (Intel RSX 3D drivers are not installed)
LAV Filters for video and DgVoodoo for textures
edit registry to avoid ffdshow compatibility manager popup
- Protonfix added for Alternativa logo hang and broken videos (thanks marianoag)
- Protonfix added for The Big Secret of a Small Town no cursor or double cursor selecting custom cursor in options (thanks marianoag)
- Protonfix added for Escape From Monkey Island force anti-aliasing and allow higher resolution (thanks marianoag)
- Removed no longer needed Kovaaks protonfix
- Import upstream proton fixes
- Updated wine bleeding edge
- Updated dxvk git
- Updated vkd3d-proton git

## GE-Proton8-11

- HOTFIX: Somehow the addon patches for GE-Proton8-10 did not get applied.. whoops :|. They are applied now in this release. DXVK and wine also updated.

## GE-Proton8-10

- wine updated to latest bleeding edge (fixes Ubisoft Connect, adds patch needed for some UE4 games)
- steam runtime update pulled from upstream
- patch required for EALink from upstream wine added (https://gitlab.winehq.org/wine/wine/-/merge_requests/2740)
- dxvk updated to latest git
- protonfix added for kovaaks (thanks xaizone)

## GE-Proton8-9

-Hotfix: Apparently yesterdays build was missing the normal proton packaged Gecko and Mono (the file size was significantly smaller than usual). This build fixes that.

## GE-Proton8-8

- This is a minor hotfix release that just syncs proton-wine and dxvk with upstream versions from today. A user complained they were seeing some odd CPU+GPU usage in 8-7 but was fine in today's proton-experimental. After testing with this build based on today's experimental they confirmed it was working here too.

## GE-Proton8-7

- FSR IS BACK!!!

Huge shoutout/thank you to Ph42oN for completely rebasing, updating and combining all of the old FSR patches to make them compatible with Proton 8.

- Additionally a bug was fixed by Ph42oN with fullscreen not working properly when fsr is disabled which was present in proton 7
- protonfix for Oceanhorn removed as it's no longer needed (thanks Iglu47)
- protonfixes added for Neptunia Re;Birth 1 & 2 (thanks NishiyamaPedro)
- proton-wine updated to latest git
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- dxvk-nvapi updated to latest git
- upstream build changes pulled in

## GE-Proton8-6

HOTFIX:

- fixed FFXIV Hydaelyn new player intro video not playing (again)

## GE-Proton8-5

- Gears 5 now works with EAC without any workarounds needed. If you previously used proton-ge to play, go into the game folder and remove these folders:

/GearGame/Binaries/Steam/EasyAntiCheat-backup
/Engine/Binaries/ThirdParty/GFSDK_Aftermath

Then verify the integrity of the game files so that it re-downloads the originals.

- protonfix added for Two Worlds audio (thanks marciocr)
- protonfix added for APB Reloaded (thanks telqor)
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- wine updated to latest bleeding edge
- staging patches rebased
- steam_helper updates imported from upstream
- imported kaldi, openfst, vosk-api modules from upstream

## GE-Proton8-4

* protonfixes: fix for Moero Chronicle (Thanks Kaedras and Snaggly)
* protonfixes: fix for Shadows on the Vatican games (Thanks marianoag)
* protonfixes: fix for The Blind Prophet (Thanks marianoag)
* protonfixes: fix for Alter Ego (Thanks marianoag)
* protonfixes: remove no longer needed fall guys easyanticheat_x64.so workaround (Thanks Corben)
* added fix for northstar launch arguement not working (Thanks Jan ValveSoftware#6555)
* added upstream proton script changes
* added upstream font changes
* added upstream openxr changes
* added upstream steam helper fixes
* added upstream user_settings changes
* updated wine to latest bleeding edge
* updated dxvk to latest git
* updated vkd3d-proton to latest git
* updated dxvk-nvapi to latest release

Notes: On Fall Guys when the Epic Online Services installer is running on a clean prefix, you must hit cancel on step 2/2, otherwise Fall Guys will tell you the game is missing files and force you to exit.

## GE-Proton8-3

* wine updated to latest bleeding edge -- fixes video playback regression introduced in 8-2
* fixed issue with some applications swapping to windowed mode when alt+tabbing or focus lost
* dxvk updated to latest git
* vkd3d-proton updated to latest git

## GE-Proton8-2

* wine updated to bleeding edge
* dxvk updated to latest git
* vkd3d-proton updated to latest git
* dxvk-nvapi updated to latest git
* flicker issue fixed in MH Rise
* Shatterline working again
* missing stub backported from wine 8.5 to fix chromium, gameglass
* fixup for daedalic games protonfixes (they were in the wrong folder, thanks marianoag)
* protonfix added for Conception PLUS
* instructions added for steam snap installation in readme (thanks baa14453)
* flatpak url updated in readme (thanks benaryorg)
* dxvk-nvapi game-specific enablements updated from upstream proton
* steam client update from upstream proton

## GE-Proton8-1

* All build components rebased to Proton 8 experimental/upstream
* proton-wine updated to latest experimental
* wine-staging rebased on top of proton-wine 8
* proton-ge game patches and pending wine upstream patches rebased on top of proton-wine 8
* dxvk updated to latest git
* vkd3d-proton updated to latest git
* protonfix: No cutscene audio in Daedalic Games (Memoria, The Night of the Rabbit, A New Beginning - Final Cut) - (thanks marianoag)
* protonfix: Megadimension Neptunia VII - (thanks snaggly)

NOTES:

    FSR is currently disabled again. It needs a massive rebase and same as before I don't know if it's currently possible to rebase/port it over to the new proton 8 build.

    Having the nvapi hack configuration enabled in dxvk.conf seems to crash battlenet. Recommend removing it from the config for existing Lutris battle.net installations and related games.

    Overwatch losing focus after death seems to be fixed

## GE-Proton7-55

This is a hotfix for EAC. In 7-53 the star citizen hotfix broke EAC compatibility for other games, this has been fixed now.

* wine updated to latest bleeding edge
* dxvk updated to git
* vkd3d-proton updated to git
* nvapi enabled for final fantasy stranger of paradise
* legacy xactengine winetricks protonfix removed as it's finally no longer needed

Note: If you are using the 0.5.13-beta1 of Lutris, a patch is needed to prevent SteamGameId being overridden:
[lutris/lutris@6d78eeb](https://github.com/lutris/lutris/commit/6d78eeb9fb18680905572d2e35f2d4666106119c)

## GE-Proton7-54

* update wine bleeding edge: brings is fall guys eac fix from upstream
* update vkd3d-proton: brings in some fixes for the last of us, uncharted, and a few more
* update dxvk
* protonfixes: Remove deprecated Saints Row 2 fix (thanks Bitwolfies)
* protonfixes: add fix for Carnage cross (thanks ranplayer)
* protonfixes: correct Outlaws fix script (thanks Sterophonick)

## GE-Proton7-53

This is a hotfix that brings the Star Citizen specific EAC patch to upstream. It allows Star Citizen to run without needing to change the /etc/hosts file and does not interfere with EAC for other games.

Note:

Before running Star Citizen
(1) You must set SteamGameId=starcitizen environment variable to trigger the EAC workaround
(2) this script should be run to remove existing EAC files:

```
#!/bin/sh
if [ -d \"$WINEPREFIX/drive_c/users/$USER/AppData/Roaming/EasyAntiCheat\" ]; then rm -rf \"$WINEPREFIX/drive_c/users/$USER/AppData/Roaming/EasyAntiCheat\"; fi
```

## GE-Proton7-52

* Diablo IV proper fix from proton upstream added
* Halo Infinite fix/patches from proton upstream added/updated
* protonfix for Outlaws + A Handful of Missions (thanks Stereophonick)
* protonfix for Underdog Detective (thanks Neodamode)
* dxvk updated to git
* vkd3d-protonupdated to git
* wine updated to bleeding edge

## GE-Proton7-51

* added fix for halo infinite (thanks TheMaister):
* HansKristian-Work/vkd3d-proton#1465
* added fix for Anno 1800 multiplayer (thanks Knogle):
* ValveSoftware/wine#181
* added protonfix for Tokyo Necro (thanks R1kaB3rN)
* fixed typo in Witcher 2 protonfix (thanks Bitwolfies)
* updated wine to bleeding edge
* updated dxvk to git
* update vkd3d-proton to git
* removed deprecated RE:0 protonfix (thanks Bitwolfies)
* removed deprecated Jedi Fallen order protonfix (thanks Bitwolfies)
* removed deprecated Pentiment protonfix (thanks tgurr)

## GE-Proton7-50

* update dxvk to latest git
* update vkd3d-proton to latest git
* update wine to latest bleeding edge
* rebase wine-staging patches
* import upstream vkd3d updates
* import upstream font updates
* import upstream vrclient/openvr updates
* import upstream steamclient updates
* import upstream proton updates
* protonfixes: remove no longer needed persona 4 golden fixes (thanks tgurr)
* protonfixes: remove no longer needed Battle Fantasia FPS lock (merged in dxvk, thanks ranplayer)
* protonfixes: Metal Slug -- fix black window (thanks ranplayer)

## GE-Proton7-49

This is mainly just a hotfix release that adds the upstream Ubisoft Uplay fix
* Updated proton-wine bleeding edge
* Updated vkd3d-proton
* Updated dxvk
* Updated proton steamclient

## GE-Proton7-48

* Updated proton-wine bleeding edge
* Updated vkd3d-proton
* Updated dxvk
* Update dxvk-nvapi

Latest upstream changes should include the most recent Dead Space fixes.

Additionally, in the previous proton-ge build I noted a problem with Monster Hunter: Rise. This issue turned out to be specific to the 7900 XT/X cards. The fix is currently pending on mesa/radv:

https://gitlab.freedesktop.org/mesa/mesa/-/issues/8153
https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/20941

## GE-Proton7-47

Hotfix release:

I received a ping from the dxvk author today for the following hotfix:

> @GloriousEggroll sorry for ping but you might want to update dxvk in your proton builds asap,
> since we've been writing invalid state cache files that can lead to all sorts of trouble.
>
> relevant commits to fix stuff:
>
> [doitsujin/dxvk@`0af5ece...master`](https://github.com/doitsujin/dxvk/compare/0af5ececa6ba250b529c9eb988791cf4c0a347e5...master)

Per the commit it will invalidate old caches automatically, you do not need to do anything yourself.

Phew, what a wild week of hotfixing :/

## GE-Proton7-46

This is a hotfix release for vkd3d that fixes several DX12 games not launching and/or crashing on launch, including:

* Warhammer 40,000: Darktide
* Death Stranding
* The Division 2

MH:Rise is still broken unfortunately (stuck on flickering compiling shaders screen)

## GE-Proton7-45

Removed deprecated broken dxvk-async patch:

Upstream DXVK has implemented the GraphicsPipelineLibrary (GPL) back in August, which takes over dxvk-async's job:

https://www.khronos.org/blog/reducing-draw-time-hitching-with-vk-ext-graphics-pipeline-library

doitsujin/dxvk#2798

Driver support for Nvidia was added in version 515.49.10:
https://developer.nvidia.com/vulkan-driver

Driver support for AMD/RADV was added in August 2022 and is an ongoing WIP:
https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/17542

Per the above, it can be exposed/enabled for testing on AMD/RADV via:
RADV_PERFTEST=gpl

dxvk-async now causes problems with the dxvk-cache, which is not something new users may know how to clear:
Sporif/dxvk-async#55

In light of the above, in addition to the current rebase still not working properly, I am removing the dxvk-async patch from Proton-GE.

RIP dxvk-async 2018-2023

## GE-Proton7-44

- wine: updated to latest bleeding edge (includes alt+tab fix)
- wine-staging: rebased for latest proton-wine bleeding edge
- dxvk: updated to latest git (includes HDR patches)
- vkd3d-proton: updated to latest git (includes HDR patches)
- proton: import upstream changes (includes prefix sync revert/fix)
- protonfixes: add workaround for pentiment launch failure (thanks tgurr)
- protonfixes: add multiplayer fix for stronghold hd/stronghold crusader hd/ stronghold crusader extreme hd (thanks jopejoe1)
- protonfixes: add framerate fix for Battle Fantia Revised Edition (thanks ranplayer)
- protonfixes: add launcher workaround for Assassin's Creed Brotherhood (thanks ranplayer)


## GE-Proton7-43

- import upstream proton changes
- immortals: fenyx rising now playable (from my testing I did not have any cutscene audio skips or garbled output)
- added launcher skip (again) for baldur's gate 3 -- runs vulkan version by default
- added fix for gears 5 hang after hitting enter on logo screen
- added fix for game drive option not being applied properly to elder scrolls online (fixes installation -- still need to hit space at black window)
- added fix for witcher 3 -- no longer crashes on hairworks
- updated protonfix for fall guys (does not need exe workaround -- thanks rokam)
- update dxvk git
- update vkd3d git
- update wine to bleeding edge

## GE-Proton7-42

- Pull in upstream build changes from proton experimental
- update dxvk-nvapi
- update dxvk
- update vkd3d
- update media converter
- update wine to latest proton experimental bleeding edge
- rebase wine staging
- dxvk: add launcher fix for secret world:legends
- protonfixes: add d3d9_43 and 11_43 winetricks for secret world: legends (thanks zerodogg)
- protonfixes: remove no longer needed fps cap for king of fighters (applied in dxvk directly instead, thanks Bitwolfies)
- protonfixes: remove no longer needed EAC workaround for SQUAD (thanks mikk150)
- protonfixes: add protonfix for Skeleton Boomerang (thanks xperia64)
- protonfixes: add protonfix for Re-Volt (thanks mthsk)

## GE-Proton7-41

HOTFIX:

- fixed issue with EasyAntiCheat folder not being renamed correctly for the Gears 5 EAC workaround -- should now work on the Steam Deck for single player campaign. I've been told coop also works but not confirmed.

## GE-Proton7-40

HOTFIX:

- fixes regression in vkd3d-proton which allows Gears 5 to run again. Still uses EAC workaround, still single-player only. (thanks Rhedox/K0bin!)

## GE-Proton7-39

- proton-wine updated to latest bleeding edge
- dxvk updated to git
- vkd3d-proton updated to git
- overwatch 2 freeze fix added (may help other games)
- pulled in upstream proton nvapi fixes
- enabled gamedrive option for ESO by default
- mono updated to 7.4.0
- no-longer-required protonfixes removed for Sonic Adventures 2, Farcry 5 EAC, Origin (thanks Bitwolfies)

## GE-Proton7-38

- Added protonfix to allow Uncharted: Legacy of Thieves collection to launch on systems with more than 16 cpu cores
- Added tll.exe amd_ags_x64 override to allow Uncharted: Legacy of Thieves - The Lost Legacy to run
- Added save file fix for Persona 5 Royal (https://gitlab.winehq.org/wine/wine/-/merge_requests/1145)
- Added overwatch 2 shader compilation patch (https://gitlab.winehq.org/wine/wine/-/merge_requests/1152) -- please note this is only added as it may help other games. proton-ge is not meant for non-steam games, for non-steam games use wine-ge: github.com/gloriouseggroll/wine-ge-custom
- Removed no longer needed shatterline protonfix
- Upstream NVAPI/DLSS list of enabled games updated (https://github.com/GloriousEggroll/proton-ge-custom/blob/df646c0db71a0548b1a8dd501dbd9821cde8ab88/proton#L1232)
- DXVK updated to latest git
- VKD3D updated to latest git
- wine updated to latest bleeding edge
- wine-staging rebased

## GE-Proton7-37

HOTFIX: The return of FSR

-Huge thanks to Discord community member OOOOOF123 for rebasing the FSR patch, FSR is back in business!

That's the only change in this build. Since it's a pretty important one I felt it should be released right away,i

## GE-Proton7-36

Updates:

- import nvapi enablement list from proton upstream (ValveSoftware@9a708e0)
- import media-converter changes from proton upstream (ValveSoftware@5339633)
- update dxvk
- update vkd3d-proton
- update wine-bleeding edge
- add protonfix for Shatterline (thanks orowith2os)
- add protonfix for Halo Reach mod tools (thanks orowith2os)
- add protonfix for Ougon Musoukyoku (thanks namaenonaimumei)

FSR Removed/Disabled indefinitely:

Due to this commit in upstream proton -- ValveSoftware/wine@7c5306e

The FSR patches had to be disabled.

The commit is important because it fixes some problems that were happening with winevulkan, but unfortunately it also patches in a lot of components that were already part of the FSR patch.
The problem is that the commit has much of the same contents as the FSR patch, but the FSR patch has the FSR bits all mixed in and its not within my know how to rebase.
The original author of the FSR patches has already stated since the functionality was moved to gamescope (he was the one who moved it to gamescope) the wine patches will not be updated.
With that being said the FSR patches have been increasingly problematic to maintain over time due to the lack of the original author willing to rebase the wine version in favor of instead of using the gamescope version.
Moving forward if you need to use FSR, you will need to either use gamescope, or rely on the game itself having FSR as a built-in feature.

## GE-Proton-7-35

- The Phantasy Star Online 2 update wasn't working properly. I've updated it and it's now working as expected (double checked on steam deck) -- Thanks Goldreaver

## GE-Proton-7-34

- Phantasy Star Online 2 fixed (again)
- Persona 4 Golden fixed (again) -- Thanks tgurr
- GTA IV custom radio protonfix added -- Thanks xperia64
- upstream WINE_HEAP_DELAY_FREE fix for CoD BO3 Multiplayer + zombies added
- upstream LAA disable for Sword and Fairy 4 added
- wine updated to latest bleeding edge
- DXVK updated to latest git
- vkd3d updated to latest git

## GE-Proton-7-33

- wine updated to latest bleeding edge, pulls in more fixes for gta v, rdr2, verified bioshock remastered 1/2 + infinite work with 2k launcher
- dxvk updated to latest git
- vkd3d updated to latest git
- pulled in latest proton script changes from upstream
- fixed issue with fall guys protonfix trying to replace incorrect command name (Thanks Corben78)
- removed Divinity Original Sin 2 launcher protonfix as it's no longer needed

## GE-Proton-7-32

- Version deprecated by upstream

## GE-Proton-7-31 Released

- FXIV Launcher fixed (thanks Valve)
- GTA V fixes added (thanks Valve)
- NOSTEAM=1 envvar option available for Guild Wars 2. Use it the same way you do for ffxiv non-steam accounts:
- NOSTEAM=1 %command%
- dxvk updated to git
- vkd3d-proton updated to git
- wine updated to latest bleeding edge
- patches added for Visual Novel Doukyuusei

## GE-Proton-7-30 Released

- protonfix for Flatout Ultimate Carnage (single player only) added -- thanks Ranplayer
- amazon games patch added (this is mainly for possible future compatibility, please use wine-ge for non-steam games)
- wine-staging ddraw-Device_Caps and ddraw-version-check patchsets disabled in favor of new proton ddraw changes.
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- wine updated to latest bleeding-edge
- upstream openxr patches applied

## GE-Proton-7-29 Released

- Halo Infinite patches pulled in from Proton experimental. Game should be playable now with videos. Mouse pointer issue is also fixed.
- Upside down videos fixed in Endless Space 2 and some players in VRChat:

## GE-Proton-7-28 Released

- Halo infinite wine video playback patches disabled -- they break too many games. You can still play it without videos like before. This should fix most issues with various games crashing in 7-27. Currently pending an update from Valve to fix the issue.
- dxvk updated to latest git
- vkd3d-proton updated to latest git
- protonfix added for Super naughty maid 2 (thanks Marc-Pierre-Barbier!)

## GE-Proton-7-27 Released

- DXVK:

- dxvk updated to latest git (fixes some issues that were in 1.10* branch)
- halo infinite required dxvk patches merged (for dxgi which is used by vkd3d) -- thanks Guy1524! (Derek Lesho)
- dxvk-async patch updated for latest git -- thanks Sporif!

- VKD3D:

- vkd3d-proton updated to latest git
- halo infinite required vkd3d patches merged -- thanks Guy1524! (Derek Lesho)

- WINE:

- wine updated to latest bleeding edge
- halo infinite patches required for wine merged (campaign now playable, videos work) -- thanks Guy1524! (Derek Lesho)

- PROTONFIXES:

- protonfix added for Halo CE mod tools (confirmed working) -- thanks Oro!
- protonfix added for Halo 2 mod tools (still has issues) -- thanks Oro!
- protonfix added for Halo 3 mod tools (confirmed working) -- thanks Oro!
- protonfix added for Halo 3: ODST mod tools (confirmed working) -- thanks Oro!
- Fall Guys protonfix updated to fix hang after EOS install on clean prefix setup.
- Witcher 2 protonfix added to fix failure to launch on systems with large core counts
- Farcry 3 protonfix added to fix failure to launch on systems with large core counts
- Battlefield Bad Company 2 protonfix removed, no longer needed and was causing DXVK not to load for the game
- Endless Space 2 protonfix removed, was causing game to crash. Game now works but videos are upside down (known proton issue)
- Gwent: Rogue Mage protonfix added
- SQUAD protonfix EAC blob updated to last-known working version

## GE-Proton-7-26 Released

- Fix WINE_FULLSCREEN_FSR_MODE= not working after previous aspect ratio update.

## GE-Proton-7-25 Released

- FFXIV hydaelyn intro video after datacenter select fixed (again). May also fix WMV playback in some other games.
- Trion/Glyph launcher and its games are now fixed (Trove, Rift)
- revert proton commit 96b8220 to re-enable gallium nine patching compatibility
- wine updated to bleeding edge, brings in numerous fixes
- dxvk updated to 1.10.2 (git currently has conflicts with dxvk-async)
- vkd3d-proton updated to git
- MODS=1 option added for allowing choosing between launching skyrim with SKSE or the normal launcher
- FSR will now auto-calculate resolutions based on screen aspect ratio rather than adding pre-defined entries based on width.

## GE-Proton-7-24 Released

- Hotfix: Death Stranding crash fixed
- FSR Updates

## GE-Proton-7-23 Released

- Hotfix: fix Path of Exile not launching
- FSR:

I've attempted to make the FSR issue a bit easier for people by implementing a new option

## GE-Proton-7-22 Released

- Hotfix:

- Fixes crashes with 3440x1440 screen resolution
- FSR resolutions removed from in-game resolution list. Please use WINE_FULLSCREEN_FAKE_CURRENT_RES to set scale-from resolution

## GE-Proton-7-21 Released

- Wine:

- Paladins crash fixed. I found the fix and reported it upstream and they were able to get it fixed. As long as they allow EAC to keep working the game should now be playable (again)
- Black Ops II: Zombies is now fixed! (pulled from proton)
- Black Ops II: Multiplayer is now fixed! (pulled from proton)
- Elden Ring missing fullscreen resolutions fixed
- Apex Legends crashing on fullscreen 1080p mode for some systems fixed
- Wine updated to bleeding edge from 6/23 (6/24 has broken mfplat commits)
- dxvk updated to latest git
- vkd3d-proton updated to latest git

- Protonfixes:

- Fall Guys: disabled esync and fsync to prevent random crashes
- Warhammer 40,000: Space Marine crash fixed on systems with high core counts
- Lara Croft and the Guardian of Light fixed on systems with high core counts
- Ys Origin demo protonfix added (thanks Neodamode!)
- SQUAD protonfix added -- should work OOTB now (thanks rokam!)
- Total War Rome II protonfix added (thanks patmann03!)
- Gwent protonfix added (thanks games647!)
- Bionic Commander Rearmed protonfix added (thanks ruineka!)
- Sonic Adventure 2 protonfix added (thanks ruineka!)'
- klite codec protonfix updated for persona 4 golden (thanks tgurr!)
- FarCry 4 crash fixed on systems with high core counts (it still has a crashing problem with dxvk + amd. works with dxvk+nvidia and wined3d+amd):

## GE-Proton-7-20 Released

- Fix FSR missing
- Fix some WMV videos broken after previous release (UMVC3, Atelier, RE5)
- Note: Audio is still broken on some of these (audio was broken before e.g. UMVC3)
- Fix nvcuda missing

## GE-Proton-7-19 Released

- V Rising fixes imported from upstream proton
- More FFXIV fixes imported from upstream proton
- FFXIV A Realm Reborn intro video missing audio fixed
- Star Citizen fixes imported from upstream wine (PLEASE NOTE THIS IS NOT FOR RUNNING STAR CITIZEN. THIS WAS ADDED ONLY FOR OTHER GAMES THAT NEED THE SAME PATCHES.)
- video fix for Outward added
- video fix for El Hijo added from upstream proton
- video fix for We Were Here Forever added from upstream proton
- video fix for The Room 4 added from upstream proton
- video fix for EZ2ON REBOOT added from upstream proton
- Added fix for Fall Guys to for Proton EAC runtime to install if not already present (Thanks Rokam!)
- Removed Serious Sam 4 DX12 workaround (no longer needed). It will now only set OpenAL audio (still needed)
- wine updated to latest bleeding edge
- dxvk updated to latest bleeding edge
- vkd3d-proton updated to latest bleeding edge

## GE-Proton7-18 Released

- proton bleeding edge updates, contains patches to fix official FFXIV Launcher (finally)
Additional notes:
- As before, you can still also use NOSTEAM=1 %command% to log in with a standalone non-steam account.
- The login and download progress bar both render at the bottom of the launcher, you'll need to scroll down.
- dxvk updated
- vkd3d-proton updated

## GE-Proton7-17 Released

- This is just a minor update/hotfix release.
- sapi-iteration-tokens staging patchset updated. Fixes Bless Unleashed launcher crash and fixes performance hit when patch set is not applied. Game is now playable.
- wine updated to latest bleeding edge

## GE-Proton7-16 Released

- added patch to fix crash in Elden Ring with fsync enabled after an extended period of time (thanks Paul Gofman!)
- pull in video playback updates from upstream proton
- pull in steam client updates from upstream proton
- dxvk updated to latest git
- vkd3d-proton updated to latest git

## GE-Proton7-15 Released

- vp9 support enabled in gst-plugins-good for ghostwire tokyo videos (they work now)
- protonfix added for State of Decay 2 crashes (thanks ThisNekoGuy!)
- protonfix added for Fall Guys EAC (works now, thanks rokam!)
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Car Mechanic Simulator 2021
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Harspace: Shipbreaker
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Solasta
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Monster Train
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for The Complex
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Cook-Out
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for DJMAX Respect V
- WINE_DO_NOT_CREATE_DXGI_DEVICE_MANAGER video fix enabled for Gloomhaven
- steam runtime and sdk updated (contains vp9 libraries required)
- various build commits pulled from upstream proton
- vkd3d-proton updated to git HansKristian-Work/vkd3d-proton@4a05360 prior to 4/21 (latest UAT updates on 4/21 caused gpu hang during testing)
- vkd3d-proton upstream ghostwire tokyo commit HansKristian-Work/vkd3d-proton@119e00e cherry-picked and applied
- dxvk updated to latest git
- dxvk-nvapi updated to latest git
- wine updated to latest bleeding edge

## GE-Proton7-14 Released

- Hotfix: Received more complaints than praise surrounding the gamemode change so I've reverted the changes. Gamemode is removed from the build and will not be used by default.

## GE-Proton7-13 Released

Woops another hotfix -- forgot to patch dxvk with async.

## GE-Proton7-12 Released

This is a hotfix that adds a workaround to launch New World since it's launcher hangs. They added the EAC .so library and it appears to work. Hopefully it stays that way.

## GE-Proton7-11 Released

- Feral Interactive's 'gamemode' has been added to the build and will now be automatically used when games are launched (you no longer need to run 'gamemode %command%')  (Thanks manueliglesiasgarcia!)
- proton experimental bleeding edge wine build has been updated (fixes a prefix creation bug)
- several build-specific updates have been pulled from upstream proton
- dxvk updated to git
- vkd3d-proton updated to git
- dxvk-nvapi updated to git

## GE-Proton7-10 Released

Updated wine to latest bleeding edge
Updated dxvk to latest git
Updated vkd3d-proton to latest git
Corrected VKD3D_FEATURE_LEVEL being in the wrong python script block so it actually loads now.

Thanks to upstream proton devs Rémi Bernon (rbernon), Derek Lesho (Guy1524), Philip Rebohle (doitsujin):

Nioh 2 videos now work
Persona 5 Strikers videos now work

## GE-Proton7-9 Released

Added loader-KeyboardLayouts from staging. This fixes a big performance issue in Overwatch but may also help other games.
Set VKD3D_FEATURE_LEVEL=12_0 by default. This allows some older AMD GPUs to get past the "white screen" bug in Elden Ring
protonfix to set L.A. Noire to use DX11 (it tries DX9 by default) -- Thanks VoodaGod

## GE-Proton7-8 Released

Hotfix:

disable ntdll-CriticalSection from staging, it breaks ffxiv and deep rock galactic
EDIT: 3/5/22 -- I uploaded an incorrect build previously. I have now uploaded the correct build. Please note that the sha512sum has -changed-.

Sorry for the hiccup.

## GE-Proton7-7 Released

HOTFIX:

disabled server-Signal_Thread staging patchset that breaks steamclient in new prefixes for some games (notably Dragonball Fighter Z)
fixed path check for 32 bit smite EAC protonfix
fixed video rendering in RUST

Sigh. One of these days I'll get a release right the first time. That day is not today.

## GE-Proton7-6 Released

Wine-Staging is back! I rebased all of the patch sets from staging that did not cleanly apply and applied them on top of proton-experimental.

A detailed list surrounding staging patches can be found in /patches/protonprep-valve-staging.sh. If it's in the -W list then reasoning is provided. If it's not in the -W list that means it applied cleanly without issues. Note that some patch sets in the -W list are applied manually because they do apply, just not without fuzz.

wine-staging rebased and applied on top of proton-experimental (yes, all of it!)
wine updated to latest proton-experimental
dxvk updated to git
vkd3d-proton updated to git
protonfix added for SMITE to fix incorrect EAC library location (works now, yay)

## GE-Proton7-5 Released

### WINE:
Added NVCUDA patches from staging (required to allow physx to work again -- yay)
Added missing mouse rawinput patch from staging that allows true rawinput values rather than transformed values (this restores the same rawinput functionality of the previous proton-ge staging builds)
Added upstream powrprof patches for FFVII and SpecialK
Removed no longer needed customized mfplat reverts/patches -- upstream proton's work for CoD Blops III now

### Protonfixes:

Add protonfix for Project MIKHAIL: A Muv-Luv War Story
Add protonfix for MotorGP
Add protonfix for Exo One
Remove no longer needed protonfix for Apex Legends

### FFmpeg:

Added missing h264 and AAC decoders (fixes video decoding when shadercache is disabled in some games, such as BL3 Markus intro) (Thanks mmbossoni)

### DXVK:

updated dxvk to git

### VKD3D:

updated vkd3d-proton to git

## GE-Proton7-4 Released
Another hotfix build:

Added HideWineExports patch from wine-staging. Fixes games that need it, notably those using EAC disable workarounds such as:

Jump Force
Dragonball Fighter Z
Naruto to Boruto: Shinobi Striker

Added EAC disable workaround for single player in Naruto to Boruto: Shinobi Striker
Added upstream ldap patch so that build does not fail when using newer ldap library (this is mostly needed for compiling outside of proton build environment)
Fixed build environment submodule symlink issue

## GE-Proton7-3 Released

Another hotfix build.

--Finally-- got the build corruption issue fixed. There was a mixup with the pefixup script and transition from proton 7 stable to proton 7 experimental builds.
Took me a while but I got it sorted and Warframe and the Batman games as well as vcrun are all working properly again.
I quadruple checked on my side this time. What a long day.

## GE-Proton7-1 Released

Why the new naming scheme?

As discussed here:

https://www.patreon.com/posts/63101415

The base for WINE was changed from wine upstream to Proton experimental, and staging currently is not used in this new build. There are several reasons this was done, which are explained in detail in the post above.

I needed a way to express that the base is all Proton7 and to reset the minor versions. Additionally, from previous discussions I've had with some other devs on official proton, they requested that I modify the name so that the GE versions were easier to differentiate, which is why the GE prefix has been moved to the front of the name.

### What exactly has changed?

WINE upstream repo has been changed to Proton experimental bleeding edge.
Wine-staging is no longer used, but we keep it within the repository in case it is discovered that patches are needed from it later on.

### What has remained the same from previous Proton-GE builds?

mfplat implementation and continued work
gstreamer and ffmpeg implementation
protonfixes implementation and continued work
Various game patches which are not included in either upstream wine or proton and continuation to add such patches
dxvk-git and adding new patches or pending PRs as they become available
dxvk is still patched with async
vkd3d-proton-git and adding new patches or pending PRs as they become available

### What's actually fixed in this release compared to the last one?

Elden Ring EAC now works
The crash in various Unity games is resolved
Since we are now using proton's bleeding-edge experimental, we now have -all- of the controller and gamescope related patches. So if something is broken there -- it's an upstream proton bug.
Fixed doubled size issue caused by both dist folder and dist tarball being included. The dist tarball is not necessary and has been removed, returning the build to its original size instead of double.

## Proton-7.3-GE-1 Released

### WINE:

imported rebased fullscreen hack from proton 7.0
imported SDL patches from proton 7.0
imported gamepad patches from proton 7.0
imported racing wheel/ffb patches from proton 7.0
imported several misc. game fixes/patches from proton 7.0
imported gamescope patches from proton 7.0
imported updated mfplat patches from proton 7.0
imported rebased audio patches from proton 7.0
imported rebased mouse focus patches from proton 7.0
imported keyboard translation patches from proton 7.0
imported rebased font patches from proton 7.0
imported EAC patches from proton 7.0
imported network connectivity patches from proton 7.0
Cities XXL fix added (Thanks Alistair Leslie-Hughes)
updated wine + staging to git

### PROTON:

imported build system changes from proton 7.0
updated gstreamer to 1.18.6
updated dxvk to git
updated vkd3d-proton to git
updated dxvk-nvapi to git
removed FAudio from build (it's part of WINE now and works with WMA decoding)
removed jxrlib from build (it's part of WINE now)

### PROTONFIXES:

Added EAC disable workaround to allow Gears5 single-player to work (Thanks ga2mer)
Added EAC disable workaround to allow Jump Force single-player to work (Thanks Nej on discord)
Added EAC disable workaround to allow Dragonball Fighter Z single-player to work (Thanks Nej on discord)
Added EAC disable workaround to allow Elden Ring single-player to work
Added fix for Civ IV: Colonization (Thanks jo-oe)
Added fix for Heavy Rain (Thanks Sterophonick)
Added fix for Putt Putt PBS (Thanks Sterophonick)
Removed Baldur's Gate 3 Launcher disable -- it works now. (Thanks Mershi)
Removed video disable for Black Ops III -- they work now

Some mfplat related test results:

### Working:

borderlands 3
bloodstained ritual of the night
seven: days gone
mortal kombat 11
monster hunter rise
ffxiv
soul calibur vi
Astroneer
American Fugutive
Aven Colony
Scrap Mechanic
nier replicant
power rangers battle for the grid
haven
tokyo xanadu xe+
Resident Evil 3 remake
call of duty: black ops III
biomutant
industry of titan
mutant year zero

### Broken:

spyro - in-game videos play audio in wrong language
Catherine Classic
darksiders warmastered edition
Devil may cry Collection
Battlestar Galactica - Cinematic upside down.
the good life

## Proton-7.2-GE-2 Released

    Hotfix: fix wine mono checksum failure
    fshack: Add faking current resolution ability. Details here: #52 (thanks Dragomir-Ivanov)

## Proton-7.2-GE-1 Released

wine: updated Forza Horizon 5 wine pulseaudio crash on splash screen fix -- properly fixed now rather than reverting. (thanks Paul Goffman)
wine: updated MK11 patch with pending upstream patch for proper TIB handler fix (thanks Paul Goffman)
wine: updated to 7.2
wine-staging: updated to 7.2
wine-staging: winepulse patches updated and re-enabled (wine-staging/wine-staging@c437a01)
dxvk-nvapi: dxvk-nvapi has been updated to latest git -- allows physx to work in games that use it when physx is installed
dxvk: updated to latest git
vkd3d-proton: updated to latest git
FAudio: updated to latest git
protonfixes: protonfix added to allow Batman Arkham Knight to use physx (thanks SveSop)
protonfixes: protonfix added to fix Watch Dogs xaudio2_7 crash (thanks Sterophonick)
protonfixes: winetricks updated

## Proton-7.1-GE-2 Released

-This is a hotfix to restore WMA audio support.

The FAudio author removed GStreamer support -- which is needed for WMA playback.

The reason he did it is because WINE is in the process of upstreaming WMA decode support, but the problem is that decode support is not in WINE yet, and since it was removed from FAudio, no WMA audio is working.

This update restores FAudio GStreamer support so that WMA audio is working again.

## Proton-7.1-GE-1 Released

Wine:

    Add missing patch to fix Forza Horizon 5 login window not accepting mouse focus
    Fixed Forza Horizon 5 crashing after splash screen

Protonfixes:

    protonfix added for Progressbar95 (thanks Benibla124)
    protonfix Resident Evil 5 videos disabled as workaround to allow game to be playable (thanks manueliglesiasgarcia)
    protonfixes klite verb updated version (used for persona 4 golden)
    protonfix added to enable game drive option for Elder Scrolls Online installer. (Note -- the installer works but you have to press space at the black screen, updater and game works perfectly fine after that)

DXVK:

    add pending Resident Evil games patch doitsujin/dxvk#2466

-wine and wine-staging updated to 7.1
-vkd3d-proton updated to git
-dxvk updated to git
-FAudio updated to git

## Proton-7.0rc6-GE-1 Released

Protonfixes:

    Update Oceanhorn protonfix (thanks Iglu47 GloriousEggroll/protonfixes#50)
    Add wmp11 protonfix for most of the Resident Evil series (thanks manueliglesiasgarcia GloriousEggroll/protonfixes#49)
    Remove unnecessary dotnet 4.x protonfix in most titles (thanks manueliglesiasgarcia GloriousEggroll/protonfixes#48)
    Add protonfix for Super Meat Boy (thanks Sterophonick GloriousEggroll/protonfixes#47)
    Add protonfix for Lord of the Rings: War in the North (thanks chelobaka GloriousEggroll/protonfixes#52)

Proton:

    Remove d3d10/d3d10_1 dxvk overrides (ValveSoftware@0ca077d)

Wine:

    Add Monster Hunter Rise patch from upstream proton (ValveSoftware/wine@40f9cba)
    update wine to latest 7.0rc6
    update wine-staging to latest 7.0rc6
    Remove proton pulseaudio patches and reverts. Upstream wine has fixed the crackling audio in Cyberpunk 2077 and various other games so the reverts are no longer needed (https://bugs.winehq.org/show_bug.cgi?id=52225)
    Add Sea of Thieves voice patches from upstream proton

DXVK:

    update dxvk to latest git

vkd3d-proton:

    update vkd3d-proton to latest git

FAudio:

    update faudio to latest git

## Proton-7.0rc3-GE-1 Released

-fixed issue with rockstar launcher stuck on connecting
-fixed Path of Exile crash on launch
-fixed DayZ crash on launch
-fixed Elder Scrolls Online crash on launch
-fixed STEEP crash
-added protonfix for LEGO Batman 2: DC Super Heroes (thanks daddeltrotter)
-removed deprecated styx:master of shadows protonfix (thanks manueliglesiasgarcia)
-updated winetricks to allow removal of no longer needed proton_5 workaround for wmp11 (thanks manueliglesiasgarcia)
-dxvk updated to latest git
-faudio updated to latest git

## Proton-7.0rc2-GE-1 Released

-Biomutant video playback fix imported from proton
-FFXIV Old launcher "Log In" button crash fix imported from proton (transgaming patch +hidewineexports no longer needed)
-FFXIV New player cutscene playback fix imported from proton (game fully works without skipping it now yay)
-Mass Effect Legendary Edition audio fix imported from proton (no longer needs protonfixes workaround)
-Oceanhorn protonfix added - thanks Iglu47!
-Arcania protonfix added - thanks manueliglesiasgarcia!
-Gothic 4 protonfix added - thanks manueliglesiasgarcia!
-The Bureau: XCOM Declassified esync + fsync disabled via protonfix per ValveSoftware#797 (comment) - thanks manueliglesiasgarcia!
-Pending patch added for https://bugs.winehq.org/show_bug.cgi?id=52222 - thanks Bill and rbernon!
-wine and wine-staging updated to 7.0rc2
-DXVK updated to git
-vkd3d-proton updated to git
-faudio updated to git

## Proton-6.21-GE-2 Released

This is a hotfix to apply the following important revert from Valve:

ValveSoftware/Proton@7ce8140

Additionally, the release files for Proton-6.21-GE-1 have been removed to aide in further preventing people from accidentally launching Destiny 2 and getting themselves banned, per the above hotfix.

## Proton-6.21-GE-1 Released

-Proton BattlEye patches added
-Proton CEG patches added
-Proton Forza Horizon 5 patches added
-Proton Guardians of the Galaxy patches added
-Proton Fallout76 patches added
-Proton Baldur's Gate 3 patches added
-Proton Age of Empires IV driver nag fix patch added
-Proton fsync patches updated to futex_waitv version
-Fix for error when using file browser to pick a file location added (this occurred usually in applications when you tried to specify an existing file location)
-Fix for broken mouse input in Borderlands and R6S added (was not present in 6.20, issue appeared in 6.21)
-Fix for the beamng mouse issue updated so that it does not affect non-steam games
-Bcrypt patches updated (steep works again, thanks openglfreak!)
-vulkan childwindow patches updated
-vkd3d Forza Horizon 5 patches added
-vkd3d Guardians of the Galaxy patches added
-vkd3d updated to latest git
-dxvk updated to latest git
-protonfixes uplay overlay disable function has been fixed to apply correctly when used.
-wine mono version updated
-protonfix added for ship graveyard simulator (and prologue, Thanks Alistair Leslie-Hughes!)

Notes:
-Fsync has been disabled on all Uplay titles -- it causes Uplay to hang on "Looking for patches" when initiationg a new prefix. Esync works fine.
-Various Uplay titles that have a vulkan native mode (Rainbow 6 siege) need the overlay disabled in order not to crash. DX11 mode works fine.
-For games that have a protonfix that uses the uplay overlay disable -- if creating a new prefix you will need to relaunch the game a second time. Uplay completely removes any pre-existing configurations on first launch, so any appending to the file gets removed. Upon re-launch the option will be re-appended and uplay will then see it.
-uplay likes to hang out after the game has closed -- make sure you close it in the task manager.

BattlEye games tested and working:

Ark: Survival Evolved

BattlEye games tested and not working:

Mount & Blade: Bannerlord -- hitting this issue: ValveSoftware#3706 (comment)

CEG games tested and working:

Bioshock Infinite
Just Cause 2
Black Ops II Campaign
Sid Meier's Civilization V
Mafia II (Classic)

CEG games tested and not working:

Black Ops II Zombies Mode -- exemption occurs a few seconds after getting to main menu
Black Ops II Multiplayer -- same issue as zombies mode
Warhammer: Space Marine -- bugsplats
Lara Croft and the Guardian of Light -- just hangs in the background infinitely until force killed

## Proton-6.20-GE-1 Released

-wine: Added fix for broken right click camera control in BeamNG.drive
-wine: Revert some upstream commits to re-allow mfplat patches (it was disabled in wine-staging 6.20 due to patches needing a rebase)
-wine: Add patch to fix Eve online launcher (thanks Tr4sk!)
-wine: Add patch to workaround The Good Life video playback (thanks popsUlfr!)
-wine: Add patch to fix Castlevania Advance Collection and a few other Konami "collection" games (thanks Raptor85!)
-wine: rebased proton patches for 6.20
-wine: updated to 6.20
-protonfixes: Added vcrun2019 to Injustice 2 -- fixes multiplayer desync
-protonfixes: Removed no-longer needed .NET installation from Batman Arkham Asylum protonfix (allows it to work again)
-protonfixes: Added xaudio3_7 protonfix for Resident Evil 4 (fixes crash on loading from save)
-protonfixes: Removed no-longer needed xlive override for Fallout 3 (thanks manueliglesiasgarcia!)
-protonfixes: Added workaround that uses Proton 5.0 to install .NET into the prefix for Space Engineers (.NET installation is broken on wine 6.0+, thanks manueliglesiasgarcia! )
-protonfixes: Added vcrun2019 to Madden NFL 21 -- fixes multiplayer desync (thanks Alexithymia2014!)
-protonfixes: Gothic2: account for varying casing in game paths (thanks codicodi!)
-protonfixes: Uplay overlay disabled for Assassin's Creed: Odyssey (thanks PolisanTheEasyNick!)
-protonfixes: mfc42 override added for GT Legends (thanks otokawa-mon!)
-proton-valve: Imported fixes for paradox launcher from proton upstream
-proton-valve: Imported fixes for Nickelodeon All-Star brawl from proton upstream
-proton-valve: Imported fixes for WRC8/9/10 from proton upstream
-proton-valve: Imported fixes for Satisfactory multiplayer from proton upstream
-proton-valve: Imported fixes for Fallout 76 crash from proton upstream
-vkd3d-proton: Update to git
-vkd3d-proton: DXR 1.1 is now experimentally exposed. It can be enabled with VKD3D_CONFIG=dxr11.
-vkd3d-proton: Resizable bar now enabled automatically if available. NOTE: You may need to disable this in eGPU setups to avoid performance issues: VKD3D_CONFIG=no_upload_hvv
-vkd3d-proton: Marvel's Avengers now playable (again)
-dxvk: Update to git
-faudio: Update to git

## Proton-6.19-GE-2 released

-Added protonfix that allows Apex Legends to run (It needed winetricks xact in order to not crash at black screen. This allows it to at least get to the character screen. Still does not allow to join match due to EAC)
-Added protonfix that allows BeamNG.drive to run
-Added patch that allows RaceRoom Racing Experience to run (Thanks Alistair Leslie-Hughes!)

## Proton-6.19-GE-1 released

-Added protonfix for Syberia black screen (runs in a window, you will want to use gamescope to upscale)
-Added protonfix for Japanese version of Tree of Savior (we already had one for the English version, thanks Alistair Leslie-Hughes!)
-Added patches that allow EA Desktop beta client to work (Thanks Esdras Tarsis!)
-Removed deprecated mouse focus patches (no longer used in upstream proton) -- fixes mouse focus issues in some various games.
-Added uuid-dev package to build environment to fix antlr build dependency (thanks Optimus22Prime!)
-Imported proton experimental build environment updates
-Imported proton DLSS patches/updates
-Updated dxvk-nvapi to proton experimental version (for DLSS)
-Updated wine and wine-staging to 6.19
-Updated vkd3d-proton to latest git
-Updated dxvk to latest git
-Updated FAudio to latest git

## Proton-6.18-GE-2 released

-This is a hotfix, I forgot to update the mono version in the proton build environment (whoopsie). Fixes mono install request popup.

## Proton-6.18-GE-1 released

-hotfix added for hitman 2 and death stranding hangs (thanks Paul Goffman!)
-patches added from proton upstream to allow deathloop to run (thanks Paul Goffman!)
-protonfix added to allow crysis remastered to run
-protonfix added for Sonic CD (thanks Chloe Stars!)
-protonfix added for Bejeweled 3 (thanks Chloe Stars!)
-steamhelper patch added so it no longer requires a large revert patch in wine (thanks openglfreak!)
-wine + staging updated to 6.18
-dxvk updated to git
-vkd3d updated to git
-faudio updated to git

Notes:

(1) A large amount of changes have been added in this WINE release for HID gamepad support, as noted:

HID joystick enabled by default.

Two additional pending upstream patches have been added on top of this for better functionality. Currently proton's SDL gamepad patches have been disabled in favor of WINE upstream's HID implementation. I did my usual test with Guilty Gear Strive and everything seems to appear OK. The test is done in the dojo, with one xbox controller and one ps5 controller -- both controllers showed up fully functional for player 1 and 2, and proper button mappings and button images showed and worked.

Another note regarding GG Strive in particular with the testing:
note you have to take some funky steps for 2 player to work in training mode (not linux specific): https://playgame.tips/how-to-play-with-a-friend-in-training

I have not tested any force feedback games and am not sure if patches for that have been added. Unfortunately re-enabling the SDL patches will require a -massive- list of reverts, so for the time being as mentioned, the default HID joystick impementation is being used and proton's SDL patches disabled, at least until proton upstream rebases.

(2) Deathloop seems to very much dislike alt+tabbing out. For me it would freeze the game. Other than that it appeared to be playable.

## Proton-6.16-GE-1 released

Nothing too crazy in this release, mainly just updating to 6.16 and other relevant submodules to latest git

    FSR default sharpness changed from 5 to 2 per AMD recommendations (page 25): https://github.com/GPUOpen-Effects/FidelityFX-FSR/blob/master/docs/FidelityFX-FSR-Overview-Integration.pdf
    protonfixes added to fix black screen in Gothic 1 and 2 -- thanks manueliglesiasgarcia!
    protonfixes added to enable dxvk async for Final Fantaxy XIII and Tomb Raider 2013 -- thanks iWeaker4you!
    Wine + Wine-staging updated to 6.16
    FAudio updated to git
    DXVK updated to git
    VKD3D updated to git

## Proton-6.15-GE-2 released

-Fixed regression that broke TemTem
-Fixed regression(s) that broke Tokyo Xanadu eX+
-Added workaround that skips CoD Black Ops III videos (allows game to be playable).

## Proton-6.15-GE-1 released

NOTE: Due to the symlink updates for steam cloud saves, you will want to remove your old game prefixes so that they are properly regenerated with new symlinks. Your games may not launch otherwise:

Proton Game and Prefix Launch troubleshooting:
https://www.youtube.com/watch?v=uxWJ1xvowMk

Changes:

    Import proper steam cloud save fixes from upstream proton

    Import Project Cars III window focus fixes from upstream proton

    Import Tokyo Xanadu Xe+ ASF fixes from upstream proton

    Import Guilty Gear Strive cloud save path fixes from upstream proton

    Import multiple font fixes from upstream proton

    Fixed crash with Hitman 2

    Added workaround for FFXIV broken login button
    Details:
    There are two executables shipped with FFXIV for the launcher -- ffxivboot.exe and ffxivboot64.exe.
    Each one has a 'new' launcher mode and an 'old' launcher mode. The 'old' launcher mode is what we use to login on linux,
    however it uses mshtml and jscript by default, which break the 'Log In' button.
    The normal way to usually get around this is to just press enter after you input your password,
    but that can be annoying when you accidentally hit the button.

    Added FFXIV frame timing configuration for DXVK to resolve some stuttering, noted here: doitsujin/dxvk#2210

    Re-added missing mfplat stub that was accidentally removed from staging's mfplat patches. This re-fixes some unity games that had broken mfplat in 6.14 (Notably Power Rangers: Battle for the Grid)

    Added pending upstream wine patches for Riftbreaker

    Added pending upstream winelib patch (fixes https://bugs.winehq.org/show_bug.cgi?id=51596)

    vkd3d patch added for Diablo II Resurrected (Note: This was added in case it fixes other games. Running non-steam games with proton is -not- supported).

    Wine + Wine-staging updated to 6.15

    DXVK updated to latest git (fixes Endless Legend and Borderlands 2 crashing)

    vkd3d updated to latest git

    Faudio updated to latest git

    Rebased proton sdl joystick patchset. Removed: winebus: Make it more explicit how we are checking for duplicate devices

## Proton-6.14-GE-2 released

This is just a hotfix. The previous release was missing the protonfixes listed for Metro 2033 and L.A. Noire. I've updated the version as I received complaints over releasing hotfixes without changing the version.

## Proton-6.14-GE-1 released

-Issue with uplay services not connecting fixed from upstream wine
-FFXIV launcher certificate popup box spam fixed from upstream wine
-EVE Online launcher issue fixed from upstream wine
-Added d3dx11_42 protonfix for Metro 2033 (thanks lukashoracek!)
-Added d3dcompiler protonfix for L.A.Noire (thanks manueliglesiasgarcia!)
-Added d3dcompiler protonfix for HighFleet (thanks Alistair Leslie-Hughes!)
-Fixed shutil missing from protonfixes which broke set_ini_options (thanks djazz!)
-Added Microsoft Flight Simulator 2020 fixes from proton
-Re-added revert for 97afac469fbe012e22acc1f1045c88b1004a241f which breaks controllers in some unity games (https://bugs.winehq.org/show_bug.cgi?id=51277)
-dxvk updated
-vkd3d updated
-wine and wine-staging updated to 6.14

## Proton-6.13-GE-1 released

-Added NOSTEAM=1 envvar for FFXIV and FFXIV trial. This allows you to run either the steam OR the standalone version in steam through proton. See the video below for in-depth details: https://youtu.be/SihRNczHn_4
-FFXIV launcher workaround updated (previously used BrowserType, needed Browser instead)
-Rebased proton SDL gamepad patches on top of staging. Fixes various controller mapping issues and force feedback issues
-Steam input profiles now work again due to SDL patch update
-Warframe 5 minute no-controller crash is properly fixed now, steamclient patch is no longer needed finally
-Guilty Gear Strive 2 player mode works with two controllers now
-Grand Theft Auto V save on exit is fixed
-Swords of Legends launcher is fixed
-Resident Evil 8 crash fixed (it was crashing after they updated the game with FSR)
-vkd3d/dx12 resizable bar patches added. Can be enabled with VKD3D_CONFIG=upload_hvv
-AMD FidelityFX Super Resolution (FSR) has been patched in as the fullscreen hack's upscaling backend. Works on most games (not all, there are some caveats). For basic usage in most case only WINE_FULLSCREEN_FSR=1 is needed. The default sharpening of 5 is enough without needing modification, but can be changed with WINE_FULLSCREEN_FSR_STRENGTH=# (0-5) if wanted.
-1080p, 4k, and ultrawide input quality resolutions have been added to the FSR patch. See: https://gpuopen.com/fidelityfx-superresolution/#quality
-Various cloud save location symlink fixes have been added:
    My Documents -> Documents
    Application Data -> AppData/Roaming
    Local Settings/Application Data -> AppData/Local
-Font fixes imported from proton upstream
-DXVK updated
-vkd3d updated
-FAudio updated
-Wine-mono updated to 6.2.2

-A note on controller changes: hotplugging is still a bit wonky. If you unplug a controller then replug it, you may need to restart the game.

## Proton-6.12-GE-1 Released

-Necromunda "glowing" fixed
-Cyberpunk 2077 inventory crash fixed
-Guilty Gear Strive video playback fixed
-Forza Horizon 4 appears playable on Nvidia now (so far from my testing it seems to run now without issue)
-Battlefield 4 multiplayer ping issue fixed -- new ping patch from upstream added https://source.winehq.org/patches/data/207990
-Civilization VI now playable
-RDR2 working again (turns out it worked before, it just needed -fullscreen option otherwise it refused to launch. added in protonfixes now)
-fixed issue where directx and/or other prefix preinstall steps would hang/fail
-added fixes for star wars galactic battlegrounds saga
-dxvk updated to git
-vkd3d updated to git and pending 2.4 pull requests added
-faudio updated

## Proton-6.10-GE-1 Released

-Added UE4 preinstall workaround for Necrumunda
-Added UE4 preinstall workaround for Deliver us the Moon
-Added fix for Guilty Gear XX Accent Core R 2 hang
-Added Horizon Zero Dawn animations patch
-Added FarCry regression hotfix
-Origin seems to be much more stable/reliable now in regards to installation and launching
-Added staging bcrypt patches rebased on top of proton rdr2 patches (allows Steep online mode to work again)
-Added proton nvapi updates
-Added proton QPC performance patches (should help with fps regression)
-Added proton LFH performance patches (should help with frame times)
-dxvk updated with proton latency fixes
-vkd3d updated with proton latency fixes
-faudio updated
-steamclient updated with splitgate fix

## Proton-6.9-GE-2 Released

This build is a hotfix for Resident Evil Village (8)

## Proton-6.9-GE-1 Released

-Removed patch that was causing a lot of the RE8 crashes. Stability should be a lot better now. You may still occasionally get crashes when first opening the game, or during loading, or while changing screen resolution. Apart from that I was able to get through all of the intro cutscenes up to the playable 'van' area (trying not to spoil the game here) at the beginning on both AMD and Nvidia . Nvidia still takes a while to load the game, but it should at least be playable now.
-vcrun2019_ge checksum has been disabled. It's downloaded from Microsoft and changes too often, resulting in regular breakage. Removing the checksum allows it to download and install regardless of if the sha sum has changed. If people are worried about it they can check the sha sum themselves in ~/.cache/winetricks/vcrun2019_ge
-Days Gone is playable now (it takes a while to load, just a warning)
-Marvel's Avengers is playable now
-Mortal Kombat X story mode audio fixed/playable now
-Halo:MCC should no longer force windowed mode (issue it was required for has since been fixed)
-DXVK updated to latest git
-FAudio updated to latest git
-vkd3d updated to latest git
-wine/staging updated to 6.9

## Proton-6.8-GE-2 Released

-Mass Effect Legendary Edition Launcher and ME1 fixes added. All 3 games should be playable.
-DOOM Eternal should no longer hang and resolution change should work again
-Forza Horizon 4 frequency patch added, however this does not seem to improve the crashing :/
-RE8 REENGINE Logo audio is fixed and no longer plays static (game is still crashy)
-RE8 Display menu fixes ported from proton experimental
-Nioh 2 hang fixed (videos still don't play)
-Fallout: New Vegas audio looping fixed
-2k Launcher fixes ported from proton experimental (fixes mafia, mafia II, and others)
-Yakuza 0 - fsync disabled (thanks tgurr!)
-Yakuza Kiwami - fsync disabled (thanks tgurr!)
-LEGO The Lord of the Rings d3dx9_41 override added (thanks alkazar and FigoFrago!)


## Proton-6.8-GE-1 Released

HOTFIX 2:
-Resident Evil Village (8) now works. RE Engine intro logo audio plays static, everything else works fine.
HOTFIX:
-Fixed video distortion issue in RE2 videos (was being caused by the nier replicant patch forcing wrong video format type on all videos)

Changelog:
-Forza Horizon 4 now works
-Nier Replicant now works (Video Playback included)
-Fixed various issues surrounding start.exe Such as ShellExecuteEx failures (causing games not to launch).
-Fixed issue with Borderlands 2 not launching
-Fixed issue with Borderlands 3 hanging on claptrap loading screen
-Fixed audio loop issue in Fallout New Vegas
-Fixed issue with Yu-Gi-Oh Duel Links needing vcrun2019
-Fixed issue with uplay, origin, and other game clients not installing on new prefixes
-Fixed issue with Persona 4 Golden not relaunching after first time.
-Fixed issue with keyboard input not working if a controller is connected.


## Proton-6.5-GE-2 Released

HOTFIX:
-Added wine-mirror/wine@fcb37c9 to resolve start.exe issue
-Added sha512sum file to releases for external update tools

Attached build has been updated.

General Proton fixes:
-Added mouse stutter fix from proton experimental
-Fullscreen hack is back! Works with MK11 finally!
-DXVK updated
-vkd3d updated
-FAudio updated

Game fixes:
-Fixed RDR2 Online mode, works now
-Fixed GTA V forcing players into solo online sessions and making them unable
to join events
-Fixed Sea of Thieves crash on loading after creating a new lobby
-Fixed issue with games exiting and leaving steam in 'running' mode
-Added launcher workaround for Evil Genius 2

MFPlat fixes:
-Fixed MK11 random mid-game/mid-cutscene mfplat crashes (hopefully)

Known issues:
-MK11 will crash in story mode on chapter select if you do not select a level
before one of the video clip animations completes
-Catherine Classic still doesn't work
-Darksiders Warmastered Edition still doesn't work
-Grandia/Grandia II HD Remaster still crash on opening.

## Proton-6.5-GE-1 Released

@GloriousEggroll GloriousEggroll released this 9 hours ago

This release is mainly a big cleanup of the mfplat stuff that was broken and should get most of the things working which were working before in addition to a few new fixes:
MFPlat/Video playback fixes:

-Trials of Mana video playback fixed
-Devil May Cry 5's "History of DMC" video playback fixed
-Power Rangers Battle for the Grid video playback fixed
-Seven: Days Long Gone video playback fixed
-Borderlands 3 Marcus intro video playback fixed
-Resident Evil 2/3 video playback fixed
Other Game fixes:

-Red Dead Redemption 2 single player story mode finally works
-Dragon Star Varnir opening crash fixed -- game is now playable
Component updates:

-DXVK updated
-VKD3D updated
-OpenXR patches updated
-Wine and Wine-Staging updated to 6.5
Still Broken:

-Red Dead Redemption 2 online mode does not work (disconnects)
-GTA V puts users in solo session
-Catherine Classic still hangs at new game loading screen
-Darksiders Warmastered Edition hangs at thq nordiq intro logo
-Grandia/Grandia II HD Remaster still crash on opening.

## Proton-6.4-GE-1

Thanks everyone for being patient with this one. There's still some media foundation related bugs and pending fixes that Derek (mfplat patchset author) is working on, but this release should be good enough to get some new games working that weren't previously (notably MK11, Injustice 2, Need for Speed), At the end of the week wine 6.5 releases so if the media foundation patches are fully resolved by then there will likely be another release. Here are the details on this release for now:
Media Foundation changes/currently known issues:

Working:
-MK11 cutscenes fully working, video+audio in cutscenes works, has slight audio desync. Crypt also works.
-Injustice 2 cutscenes fully working, video+audio in cutscenes works, has slight audio desync

Broken:
-DmC 5's "History of DMC" video is broken again
-Power Rangers Battle for the Grid Story videos broken
-Seven: Days Long Gone Humble Bundle logo video will hang if intros are not skipped
-Borderlands 3 Marcus intro on new game hangs (again)
-RE2/RE3 WMV playback currently broken
Notes:
-As this is a new implementation of the mfplat patches, WMV support and MPEG4 Section 2 support are both missing/not added yet. It is a work in progress, and you may see bugs that were previously fixed. Please be patient as this is a work in progress.
Wine:
-Updated wine + wine-staging to 6.4-git
-Need For Speed atiadlxx fix ported from proton (Need For Speed now runs)
-Crown Trick + Home Behind 2 fix ported from proton
-Hades controller input fix ported from proton
-DualSense/PS5 controller mapping ported from proton
-Additional OpenXR patches ported from proton

-FAudio updated to git
-Wine and Wine-staging updated to git
-vkd3d updated to git
-dxvk updated to git and FarCry 5 texture issue worked around
-Dead or Alive 5 protonfix added (thanks iglu47)
-watchdogs 2 and farcry5 uplay overlay disable protonfixes added (thanks iglu47)
-corefonts fixed in protonfixes (thanks iglu47)
-vcrun2019_ge download url updated in protonfixes
-winetricks updated in protonfixes
-msiexec re-enabled in wine build (thanks fastrizwaan)

All in all, I would say the summary of this build is if you want to play MK11 or Injustice 2, this build is for you, but if you have any games that heavily relied on Media Foundation (mfplat) prior to this, chances are they may be broken in this build. Once Derek gets WMV and MP4S2 implemented along with some cleanups the next build should work nicely regarding mfplat.

## Proton-6.1-GE-2

HOTFIX: 2/7/2021
-removed futex2 patches, they cause warframe's launcher to freeze.
Download link updated
Release notes:

-removed previous steam common redistributables fix for winetricks -- it was causing crashes on arch systems, and winetricks fixed the download urls upstream anyway. This should also fix some issues with games launching once then not launching again.
-updated winetricks in protonfixes
-added tree of savior d3dcompiler_47 override
-fixed crash issue in RE2 and Visage on vega APUs due to dxvk being compiled with gcc9 (resolved with gcc10)
-cyberpunk heap allocation/shared memory patches added, should improve performance
-additional spatial audio patches added from experimental
-futex2 patches added from experimental

## Proton-6.1-GE-1

Hotfix #3: 2/1/2021

Since Microsoft decided to remove the download URLs for DirectX:

https://techcommunity.microsoft.com/t5/windows-it-pro-blog/sha-1-windows-content-to-be-retired-august-3-2020/ba-p/1544373
https://www.reddit.com/r/pcgaming/comments/l79r4x/psa_microsoft_has_removed_directx_download_from/
https://www.reddit.com/r/linux_gaming/comments/l7sax5/microsoft_removed_older_offline_directdownloads/

It broke some of the usual protonfixes/winetricks overrides -- such as d3dx11_43, d3dcompiler_43, xaudio, xactengine, vcrun2015/17/19 and a few others. Luckily for us, Valve ships most of these and it's auto-downloaded on most systems that run Windows or Proton games, under the 'Steamworks Common Redistributables' tool.

With that being said, I've added functionality to proton to detect this folder, and install the overrides from this folder, instead of having to download them from Microsoft. This should save both bandwidth and disk space.

Again, if you have issues with protontricks not being applied to the prefix, make sure you have 'Steamworks Common Redistributables' installed under the 'TOOLS' section of your library in steam.

Download updated.
Hotfix #2: 1/31/2021

-Persona 4 Golden sound actually fixed this time with xactengine3_7 override
-Persona 4 Golden protonfixes k-lite install fixed to use locally written config for unattended install instead of github download
(If this was an issue for you before, please try again with a clean prefix)
-Microsoft Flight Simulator crash on new flight loading fixed (needed missing wmphoto patches)

Download updated.

Hotfix: 1/31/2021

-Small hotfix which adds rebased patch for doitsujin/dxvk#1582. Allows it to be applied to upstream dxvk without reverting doitsujin/dxvk@2d670ec and doitsujin/dxvk@c107345. Not a major change, but not reverting them fixes some validation errors per the commit comment. Download updated.
Updates:

-Persona 4 Golden in-game audio fixed, game should now be fully playable
-Cyberpunk 2077 issue resolved where FPS would be half of that experienced in regular proton (Thanks TKG for finding the dxgi override which resolved it)
-fsync issue causing conhost to pin 1 cpu at 100% resolved (thanks openglfreak Frogging-Family/wine-tkg-git@ddd28ce)
-controller hotplugging fixes imported from proton experimental for Subnautica and DOOM 2016
-Yakuza like a dragon controller detection fix imported from proton experimental
-Warframe controller workaround functionality updated
-dxvk updated
-vkd3d updated
-faudio updated
-wine + wine-staging updated
A note about Warframe controller functionality:

The issue with Warframe via Steam Play/Proton as many people know is that if you do not have a controller plugged in, the game would crash after 5 minutes on the dot. The workaround for this was to run xboxdrv to create a fake controller. About a year ago I created a patch for steamclient that worked around this issue by checking the names of joystick devices (js0,1,2 etc) in /dev/input/. This -sort of- worked. The reason I say sort of, is because some non-gamepad devices such as corsair mice and keyboards register themselves as joysticks.

So the trick was to check the name for anything that didn't have 'keyboard' or 'mouse' in the name. This however, did not work, as other devices such as steering wheels and flight controllers also got passed as 'gamepads'. Since steering wheels and flight controllers are not used in Warframe.. this again led to the crash.

I've now edited the patch again, this time steamclient's controller interface (which causes the crash), will not load in Warframe unless the device name contains 'controller' or 'pad'. I tested this with xbox, ps4, switch, and logitech controllers, as well as off-brand controllers, both wired, bluetooth, and ms xbox wireless, all were recognized ok, and the interface did not load with my steering wheel or hotas flight stick.

The purpose of this patch is to allow Warframe to run -with out- needing xboxdrv, so that it will not crash. If you experience warframe crashing after 5 minutes on the dot, please let me know, as I'd like to know more about your joystick devices in /dev/input and possibly add an exception if needed.

Please keep in mind this detection system only affects Warframe. Outside of Warframe controllers and other devices will act as they would normally in Valve's proton.
A note about Skyrim SE Script Extender (skse64):

The patch for SKSE has been removed, per:

https://bugs.winehq.org/show_bug.cgi?id=44893#c17

The author of SKSE admitted a bug in skse and and fixed it upstream in skse:

--- quote ---
I reached out to the SKSE team about this and Ian Patterson confirmed that there
had been a bug with calculating the minimum safe address and corrected it in
F4SE, but somehow it was not corrected for SKSE.
--- quote ---

This has since been fixed here:

ianpatt/skse64@4a1e121

However a new version of SKSE has not been released yet so the fix is not in it. The fix was added Dec 28 but the current SKSE build available at https://skse.silverlock.org/ is from August.

I've recompiled it and supplied it here (with sources) until the Author releases a new version:

https://drive.google.com/file/d/1I6tgvZDaSs2JPXkHdWJwuZVwzF0OSpzz/view?usp=sharing

Seems to work for me. Game launches and my mods work. If a specific mod doesn't work but others do it's likely an issue with that mod specifically more so than SKSE. Please note I'm providing this to get mods working for the majority of people without needing patching, and -not- responsible if any specific single mod does not work. The latest version of SkyUI seems to work here for me.
Known issues:

-The build uses proton's new runtime, which runs within a container, therefore all of the current Proton 5.13 issues also apply here.

ValveSoftware#4289

-MK11 Story mode and Cinematics do not work
-Injustice 2 Cinematics do not work
-Catherine Classic is not working
-Darksiders Warmastered Edition intro + cutscenes do not work
-Black Ops III does not work
-Grandia and Grandia II do not work

## Proton-6.0-GE-1

Game Fixes:

Persona 4 Golden now playable but with issue -- in-game audio is broken. Cutscenes and cutscene audio are working.
Fixed issue that prevented Death Stranding from running in 5.21
Fixed issue with video playback in DmC 5 (again)
Fixed issue preventing controllers from being detected in some games on certain distros
Controller Hot Plugging now working
Controller patches completely rebased from 5.13
Mangohud now working
Vulkan device select layer now working
Wine updated to Wine-Staging 6.0
gstreamer libraries updated to 1.18.3
vkd3d updated to 2.1-037efbd to contain Dirt 5 fix
dxil-spirv submodule in vkd3d updated to contain latest Horizon Zero Dawn fixes.
DXVK updated, contains F1 game fixes
DXVK pending pull requests 1582,1673,1759,1805 added:

doitsujin/dxvk#1582
doitsujin/dxvk#1673
doitsujin/dxvk#1759
doitsujin/dxvk#1805

Should contain most of the fixes from Proton-5.13 from Valve, if something is missing let me know in discord.

Proton Fixes:

added klite verb with ini for custom silent install for Persona 4 Golden
updated Persona 4 Golden protonfixes script

Known Issues:

-The build uses proton's new runtime, which runs within a container, therefore all of the current Proton 5.13 issues also apply here.

ValveSoftware#4289

-Red Dead Redemption 2 still does not work. Unfortunately the syscall patches in current proton do not work with upstream wine.
-Fullscreen hack is still currently disabled.
Known mfplat+quartz issues:

-Catherine Classic is not working
-Black Ops III is not working
-Injustice 2 cutscenes broken currently
-Darksiders Warmastered Edition intro+cutscenes broken currently


## Proton-5.11-GE-3-MF

Fixes:
-Re-enable rawinput (seems staging had it disabled in the previous build)
-Re-enable FakeDLLs and SECCOMP (seems staging had it disabled in the previous build) - needed for Doom Eternal,Detroit:BH, Origin
-Re-enable HideWineExports (seems staging had it disabled in the previous build) - needed for FFXIV
-Fix issue with not being able to regain focus after alt+tab in various games
-Fix issue with GTA V keyboard input not working
-Fix issue with rawinput not working properly within a virtual desktop
-Fix issue with Warframe and SWTOR not rendering correctly in dxvk on nvidia
-Added patch that allows Indiana Jones and the Emperor's Tomb to run
-Added patch that allows MGS: Ground Zeroes to run (keyboard+mouse input is currently broken, needs more work. Works with controller)
-Added workaround for Warframe launcher rendering all black in wined3d mode (game still crashes in wined3d) - Thanks Iglu47
-README has been overhauled. Thank you TheEvilSkeleton!

## Proton-5.11-GE-2-MF

GloriousEggroll released this Jun 29, 2020

This is a minor hotfix/stability release:

-Fixed issue with steam overlay causing mouse lag after 30+ minutes (issue present since 5.9, was missing from rawinput patches)
-Fixed issue with mouse hitting 'invisible walls' (issue present since 5.9, was missing from rawinput patches)
-Fixed issue with prefixes not generating properly causing some games not to be able to save due to the recent user name changes
-Ashes of the Singularity now works, vulkan renderer does not. Need to use DX11/12
-Jurassic World: Evolution now works

NOTE: If you want to allow your save games to work when using proton within lutris, you need to set WINEUSERNAME environment variable
NOTE: If you want proton's media foundation to work in lutris, you need to set GST_PLUGIN_SYSTEM_PATH_1_0 and WINE_GST_REGISTRY_DIR environment variables.


## Proton-5.11-GE-1-MF

GloriousEggroll released this Jun 26, 2020

Game fixes:
-Origin 5.11 hang fixed
-Origin fixes ported from Proton 5.0.9
-Path of Exile Vulkan Renderer in-game swap fixed (for radv you will need mesa-git for upstream graphical glitch fixes)
-StarCitizen hang fixed
-Divinity Original Sin 2 hang fixed
-Mount and Blade: Bannerlord launcher fix added
-Persona 4 protonfixes fixed (thanks Pobega)
-Warframe launcher download hang fixed (broke in 5.10, still does not show progress bar)
-Sea of Thieves proper websockets implementation patches added (no longer needs win7)
-Partial fix for Catherine -- game now opens and can reach menus. Hangs on new game, waiting on EVR implementation in wine
-Deep Rock Galactic (and other games) libffi dependency fixed that was causing various crashes -- note, please do not use steam-native if you are on arch, steam-runtime should always be used.
-Protonfixes added for Assetto Corsa, should now work OOTB

Build additions:
-'wmp9_x86_64' winetricks verb imported to protonfixes from upstream winetricks that allows wmp9 to be installed in 64 bit prefixes
-hotfix added to use normal username instead of 'steamuser' when run with non-steam games. This also seems to fix issues with origin and other platforms not being able to save game (such as running Jedi Fallen Order origin version in lutris with proton)
-vkd3d updated
-dxvk updated
-FAudio updated

Build removals:
-Temporary removal of fshack, currently breaks MK11
-Temporary removal of esync, 5.10+ did a large rework of ntdll which broke compatibility with esync. The patchset needs to be rebased. It is currently disabled in staging.
-Temporary removal of fsync - fsync relies on esync. No esync = no fsync.

Known issues but playable:
-MK11 - no audio in custscenes -- needs SAR fixes, online matches broken
-Injustice 2 - no audio in custscenes -- needs SAR fixes
-Broken sound in Borderlands 3 Marcus new game intro -- can be skipped.
-Age of Empires II WMV videos don't play
-Street Fighter V intro videos don't play

Still broken:
-Seven (hangs on new game)
-Catherine (hangs on new game)
-Soul Calibur VI (hangs at main menu, needs SAR fixes)
-Nioh videos don't play, gameplay untested

Marking this as release as it has a lot of regression fixes and should be quite stable, despite the ongoing media foundation work and esync/fsync being disabled.


## Proton-5.9-GE-2-MF

GloriousEggroll released this Jun 06, 2020

--HOTFIX--
6/10/2020 7:17 PM MST:
After reviewing the issue tracker again for Sea of Thieves I found via ga2mer's comments that it becomes working/playable after login if the prefix is set to Win7. I tested this and it did indeed allow me to login and get past the previous journal issue/became playable. I've added a hotfix in protonfixes that should do this automagically. Updated Proton-5.9-GE-2-MF.tar.gz again.
--HOTFIX--
6/10/2020 10:15 AM MST:
I accidentally applied part 1 of a 2 part patch for RE3 twice instead of both 1st and 2nd parts, so I just corrected that and recompiled + reattached Proton-5.9-GE-2-MF.tar.gz. RE3 credits should work now

Hi all, I'm marking this as another pre-release as we still have some audio issues with media foundation, and a few other pending issues, however we also have quite a few fixes:

-Fullscreen hack is disabled still for compatibility with MK11.
-Rawinput re-enabled
-Nier/sekiro winex11 patch re-enabled
-winevulkan patches re-enabled
-The weird Skyrim mouse reverse input issue was fixed in 5.10, so I've backported it.
-There is some heavy work being done on wined3d and dxgi, which causes some additional issues, so TOXIKK and Killer Instinct require wined3d to currently run properly. Protonfixes have been added to do that automatically, so those games both work with wined3d currently.
-There is also some heavy work being done on ntdll in 5.10+, which cause esync and fsync patchsets to not be compatible. Due to this, I'm currently working with 5.9 and backporting specific changes necessary to retain esync and fsync compatibility.
-A dxgi native override was also added in protonfixes so that Metal Gear Solid V: Phantom Pain now works
-A fix has been added for the RE3 credits crash - thanks vitorhnn!
-A fix has been added for the MK11 and Injustice 2 video color issue - thanks vitorhnn!
-A partial fix for websockets has been added for Sea of Thieves so that login now works, however it is currently crashing after login on 'Opening the Journal' - thanks ga2mer!
-5.10 media foundation patches have been backported
-Remi Bernon's free range memory allocation patches have been backported which increases performance in We Happy Few and some other games.
-Proton 5.0.8 changes backported
-DXVK updated
-vkd3d updated
-FAudio updated

Known issues:
-Fullscreen hack still disabled for the time being to retain compatiblity with MK11
-Path of Exile cannot switch to vulkan renderer when using RADV, but works with AMDVLK. This is something else tied to fullscreen hack, as patching in fullscreen hack allows it to switch. RADV currently has a lot of graphical glitches with PoE anyway, so for the time being AMDVLK is the better option to use.
-Soul Calibur VI still hangs at intro due to incomplete SAR work in media foundation
-Injustice 2 and MK11 cut scene audio is missing due to incomplete SAR work in media foundation
-Borderlands 3 Marcus intro on new game audio is distorted due to incomplete SAR work in media foundation, but is skippable.
-Seven still only plays intro audio, no video, and crashes after starting new game due to incomplete SAR work in media foundation.
-libffi6 is still needed for some rolling release distros such as arch
-As mentioned, due to work being done with wined3d, dxgi is in an odd state. If a game works in proton, but does not work in proton-ge, try adding WINEDLLOVERRIDES=dxgi=n %command% to the options. If it works, let me know and I can add a protonfixes override for it.

Currently I would say this should be ok to use for most games except Soul Calibur VI and Seven


## Proton-5.9-GE-1-NR

GloriousEggroll released this on May 28, 2020

-Fullscreen hack was found to be the cause of Mortal Kombat 11 not working. This also requires a few other patches to be disabled such as some additional vulkan patches and raw input, as well as the Sekiro patch. Fullscreen hack used to work with this game, so this is just a temporary disable until I can figure out what in the patchset is causing MK11 to not work.
-Spyro audio is fully working now
-BL3 Markus intro has audio issues still but is skippable
-Soul Calibur VI freezes at the intro screen currently due to an issue with SAR audio.
-Seven actually launches now. Audio for intro movie plays but shows black screen. New game results in crash, again due to SAR audio.
-PC Building Simulator no longer freezes when running 3dmark on low settings. It just skips the video.


## Proton-5.8-GE-2-MF

GloriousEggroll released this on May 13, 2020

This is an update to 5.8-GE-1 in regards to media foundation work:

Completed:
-RE3: Bathroom scene fixed
-Dangonronpa v3 fixed
-Power Rangers Battle for the grid chipmunk voices fixed
-Monster Hunter World tutorial movies fixed
-Super Lucky's Tale -- Fixed an issue with bink videos not playing in GE builds which work in proton

WIP (work in progress):
Borderlands 3 Marcus intro video
Darksiders Warmastered Edition opening videos play now play, but New Game movie crashes
Street Fighter V intro videos don't play
Seven intro videos don't play

Todo:
-Age of Empires II WMV videos don't play - check if MF or quartz
-Catherine Classic does not play, opens small black box for game window - check if MF or quartz
-Nioh videos don't play - check if MF or quartz


## Proton-5.8-GE-1-MF

GloriousEggroll released this May 10, 2020

Overall fixes:
-Fix for ValveSoftware#2929 added, fixes crash in Dark Souls 3, Sekiro, Nier: Automata
-GTA IV should be fully playable now, patches imported from upstream proton
-Street Fighter V should be fully playable now, patches imported from upstream proton
-HideWineExports=Y registration added for FFXIV, fixes license issue
-Homeworld Remastered Collection should be playable without custom launcher necessary
-Updated steep patch for wine 5.8
-fixed proton controller patch issues -- should now have full proton controller patchset and functionality to match upstream proton
-patch added that fixes overwatch breakage in 5.7
-patch added that fixes star citizen breakage in 5.7
-patch added that fixes Path of Exile flicker in 5.7
-FFXV patch is now working again, game should be playable
-Monster Hunter World patches added which enable DX12 mode with vkd3d
MF (Media Foundation) specific fixes:
-Resident Evil 2 videos fixed, should now be fully playable, also works in DX12/vkd3d
-Spyro Reignited Trilogy videos fixed, should now be fully playable
-Remnant: From the Ashes videos fixed, should now be fully playable
-Soul Calibur VI videos fixed, should now be fully playable
-Street Fighter V videos fixed, should now be fully playable
-Deep Rock Galactic videos fixed, should now be fully playable
-BlazBlue Centralfiction videos fixed, should now be fully playable
-Bloodstained: Ritual of the night intro videos fixed, should now be fully playable
-Crazy Machines 3 videos fixed, should now be fully playable


## Proton-5.6-GE-2

GloriousEggroll released this Apr 14, 2020

-This is a hotfix that reverts the fullscreen hack changes, as they introduced a regression with mouse stutter on movement after a period of time. What this means:
-Fullscreen hack is still enabled, it's just using proton's version, not customized for staging
-Staging's winex11.drv-mouse-coorrds and rawinput patchsets have been disabled
-Proton's rawinput patchset has been re-enabled.

Normally I'd wait to release smaller changes like this, but the regression made some games basically unplayable. This should allow games to be played at least without the mouse stutter.


## Proton-5.6-GE-1

GloriousEggroll released this Apr 13, 2020

This is a pre-release continuation of the mfplat work done by Guy1524 (Derek) along with some additional fixes.

Wine + Wine-staging:
-Update to 5.6 release

mfplat:
-Add partial WMV playback support (Should allow RE2 and RE3 movies to play)
-Add gst-plugins-ugly and wmv playback patch to build

protonfixes:
-Add dxgi=n override for Darksiders Warmastered Edition, game seems to crash with wine's dxgi when using dxvk
-Add Divinity Original Sin 2 symlink fix update - fixes black screen on first launch
-Add SECCOMP override for RE3, needed by Denuvo
-Add SECCOMP override for DOOM Eternal, needed by Denuvo

proton:
-Add Proton 5.0.6 alpha patches
-Add Proton 5.0.6 alpha DOOM Eternal Audio patches
-fixed build system to include dist folder directly instead of tarball. This fixes the issue with sometimes having to hit the play button twice, or some issues people have on their system where the dist tarball never extracts.
-fullscreen hack patches modified to work with staging's winex11.drv-mouse-coorrds and rawinput patch sets

Notes:
-Spyro is still broken
-MHW Tutorials are still broken
-BL3 usually wants to set Direct12, which crashes. This generally leads to a popup asking you to restore default settings (confirm/hit yes). You will then need to relaunch the game and go in the games settings and change it to DirectX11 manually. After that DirectX11 should stick as the default mode.
-RE2 Crashes in DX12 with vkd3d at main menu, you'll need to set DirectX11 in re2_config.ini for DX11 with DXVK
-RE3 Seems to work with DX12 and vkd3d with minor interface graphical glitches. Can set DirectX11 in re3_config.ini for DX11 with DXVK
-FFXV seems to be working again

Again, I must note that 'pre-release' builds are basically alpha-testing builds. While they may contain a lot of fixes, some things may also be broken that normally are not.

Specifically in this regard - proton normally disables 'mfplay' which allows media foundation movies in many games (WMV and MP4) to just be skipped automatically. Since we enable this without full functionality, some games, such as Spyro or MHW, may hang when a movie tries to play.

If you wish to re-disable media foundation to use this version with your other games, you can use WINEDLLOVERRIDES=mfplay=n %command% in the game's launch options.


## Proton-5.5-GE-1

GloriousEggroll released this Apr 5, 2020

So I'd like to preface that this is a pre-release that has a massive amount of media foundation/mfplat wine patches. A huge thank you goes to Derek Lesho (Guy1524: https://github.com/Guy1524/wine) as well as Nikolay Sivov and Sergio Gómez Del Real all from CodeWeavers for getting this stuff working and taking the time to help me get it working with the correct dependencies in proton.

What this does is allows mp4 playback in MANY titles, including UE4 -and- Unity engine games. This fixes a lot (not all, but a lot) of issues surrounding media foundation/mfplat without the need for the 'mf-install' workaround that has legal issues and limitations, and is much safer for us to ship.

Tested fixes:
-Fixed borderlands 3 lilith in-head videos and 'watch the monitor' video bug
-Fixes Remnant: From the Ashes intro videos, intro menu, character menu
-Fixes intro video on Bloodstained: Ritual of the Night
-Fixes mp4 playback issues related to Crazy Machines 3

Still broken:
-Borderlands 3 intro narrative with Marcus's voice on new game does not play
-Spyro is still broken
-Probably some other mp4 related titles

Additional updates:
-A small patch has been added that should fix sunset overdrive from crashing on launch: https://source.winehq.org/patches/data/182631
-Two warframe launcher regressions have been fixed
-Mouse input fix patches which were added to wine-staging for Mount & Blade II: Bannerlord: https://bugs.winehq.org/show_bug.cgi?id=36873
-Lots of gstreamer plugin related work has been done/added in order to get media foundation stuff working. This was also cleared with aeikum and kisak from Valve personally, and deemed -ok- to include in my repository. This means it is safe to continue to link in Valve's issue trackers, unlike the 'mf-install' workaround. HURRAY!

Additional notes:
-Not -all- mp4s are fixed. There are still some that have problematic formats that are being worked on.
-Also coming down the pipe soon will be WMV playback fixes. This is to be handled after the mp4 issues are sorted.

Enjoy!


## Proton-5.4-GE-3

GloriousEggroll released this Mar 25, 2020

-wine 5.4 updated to latest git which includes some fixes/updates winevulkan to 1.2.134. DOOM Eternal seems to work fine with it when not blocked by Denuvo.
-Added ValveSoftware/wine#86 for more winevulkan compatibility
-Added https://source.winehq.org/patches/data/181826 for more winevulkan compatibility
-FAudio reverted to 20.03 stable release as some audio issues were reported
-Warframe controller patch updated to strictly only take effect when warframe is running, since the issue doesn't seem to affect other games.
-proton controller patches have been disabled (again) in favor of standard wine+wine-staging's, after reports of 'ghost' input and/or periodic input loss. SDL patches are still in applied.


## Proton-5.4-GE-2

GloriousEggroll released this Mar 22, 2020

This is more of a clean-up release although some new stuff/fixes have been added, mainly for DOOM Eternal

-Updated wine + staging to 5.4-git/upstream for DOOM Eternal
-Added ValveSoftware/wine#85 VK_KHR_get_surface_capabilities2 and fake support for VK_EXT_full_screen_exclusive for DOOM Eternal
-Added ValveSoftware/wine#83 which fixes some crashes in DARK SOULS III (374320), Nier: Automata (524220), Sekiro: Shadows Die Twice (814380)
-Added some missing registry entries that prevented Batman: Arkham Knight from starting on a clean prefix
-Cleaned up/removed unused mf_install verb in protonfixes in preparation for newer mfplat alpha patches (coming soon)
-Removed '-wolcen lords of mayhem 'blob head' fix' as the game devs fixed it internally per update 1.0.10.0
-Removed 'plasma systray fix' as it didn't really benefit anything, and actually interfered with some games.
-Removed Detroit:Become Human patch as it's already been upstreamed
-Cleaned up some duplicate patches and updated our current patches to work with latest wine-git+staging/git
-Updated vkd3d
-Updated dxvk
-Updated FAudio

Notes on DOOM Eternal:

    DOOM Eternal currently requires vulkan-loader/vulkan-icd-loader 1.2.135
    For AMD also requires mesa-git .
    ACO did not work for me with DOOM Eternal when I tried it, but llvm worked fine.
    To get rid of pre-launch GPU notices such as (HDR not supported), open DOOMEternal/launcherData/launcher.cfg and change all of these to 0:

rgl_showAMDStartupWarning 0
rgl_showIntelStartupWarning 0
rgl_showNvidiaStartupWarning 0


## Proton-5.4-GE-1

GloriousEggroll released this Mar 16, 2020

-controller fix for warframe - allows controller profiles to be loaded only if a controller is plugged in. fixes crash if no controller plugged in after 5 min.
-vkd3d updated, allows WoW to be played using proton via lutris (disable dxvk in lutris)
-more metro exodus vkd3d fixes
-wolcen lords of mayhem 'blob head' fix
-detroit: become human patch added
-need for speed world launcher patch added
-wine+ wine-staging updated to 5.4
-dxvk updated to latest git
-faudio updated to latest git
-fixes from Proton 5.0.4 imported

Known issues:

-MHW broken since last patch.
-MK11 broken since wine 5.0
-Injustice 2 broken since wine 5.0 (did not work here, but have had it reported working in 4.21)
-Borderlands 3 does not work with vkd3d yet


## Proton-5.2-GE-2

GloriousEggroll released this Feb 23, 2020

This is a pre-release to fix Fallout New Vegas from crashing on main menu.
-fixes a missing portion of the fullscreen hack
-dxvk updated
-more metro exodus vkd3d fixes
-wine 5.2 updated to latest git


## Proton-5.2-GE-1

GloriousEggroll released this Feb 19, 2020

This is a pre-release to fix the Warframe Launcher bug introduced in 2/18's update.


## Proton-5.1-GE-2

GloriousEggroll released this Feb 17, 2020

This is mainly a hotfix + feature release build.

Hotfix:
-Fixed warframe requiring a controller to be plugged in. That's right, you no longer need xboxdrv! I spent the weekend debugging it and was finally able to come up with a bit of a hacky workaround, but it works for now until valve addresses the issue (it has to do with the way lsteamclient handles controllers)

Feature:
-vkd3d branch is latest from codeweavers + DXIL changes by Hans Kristian (who has been doing a lot of vkd3d submissions) + metro exodus commits that both Hans and Doitsujin (creator of dxvk) have been working on together. The previous release had Hans's DXIL changes, this just adds the Metro changes on top of it. With that being said, expect some minor graphical glitches in vkd3d with Metro Exodus

Additions:
-This commit: ValveSoftware#3518 has been merged. This was a previous open PR from Guy1542, but it had a bug that would cause clustertruck and a few others not to launch. The new PR is by joshie (d9vk dev) and works now

-dxvk update to latest git
-faudio updated to latest git

Known issues:
-Just Cause 3 not able to save
-Batman Arkham Knight grappling hook not working
-MK11 hanging at launch (again)


## Proton-5.1-GE-1

GloriousEggroll released this Feb 10, 2020

-added fullscreen hack rebase from proton 5
-added updated steamclient rebase from proton 5 so that jc3 and batman AK denuvo problems work
-added updated monster hunter world patch that limits the changes to monster hunter world
-added proton patch that sets prefixes to win10 by default
-added dsound surround sound patches from proton 5
-proton dxvk wine integration patches added so that vkd3d works ootb without PROTON_USE_WINED3D
-reenabled proton's gamepad changes in favor over staging's (for now. let me know in discord if issues occur)
-updated to include proton's gstreamer and glib integration work
-added plasma systray patch
-fixed proton compatibility for staging patchset winex11.drv-mouse-coorrds
-disabled winex11-_NET_ACTIVE_WINDOW temporarily (not working correctly)
-disabled winex11-WM_WINDOWPOSCHANGING temporarily (depends on winex11-_NET_ACTIVE_WINDOW)
-updated dxvk to 1.5.4 official
-updated FAudio
-updated vkd3d

Known issues:
-Just Cause 3 not able to save
-Please note, vkd3d is very new and still does not work for DirectX 12 on all games.


## Proton-5.0-GE-1

GloriousEggroll released this Jan 30, 2020

-fixed issue with uplay games not recognizing they were being launched from steam
-fixed issue with farcry 5 hanging at launch
-fixed issue with stuttering in various games introduced by staging's ntdll-ForceBottomUpAlloc patches (darksiders 3, farcry 5)
-raw input patches finally fixed and enabled
-fixed issue with the MK11/skyrim skyui patch trying to allocate 119t virtual memory
-added patches that allow For Honor and steep to launch and work in single-player mode
-added patch that fixes battlenet beta crashing with win10 set in winecfg
-added patch that fixes fullscreen mode in steep
-added patch that fixes performance regression in Monster Hunter World caused by Iceborn DLC release.
-fixed proton compatibility for staging patchset winex11-MWM_Decorations (fixes https://bugs.winehq.org/show_bug.cgi?id=42117 which affects battlenet)
-fixed proton compatibility for staging patchset winex11-_NET_ACTIVE_WINDOW (fixes https://bugs.winehq.org/show_bug.cgi?id=2155 which affects some older games and apps)
-added proton's internal wined3d dxvk integration changes
-updated dxvk
-updated faudio
-changed vkd3d repository to one regularly worked on.

Edit:
-added fix for loading hang for endless legend
-added black ops 2 launch crash fix
-added winex11-WM_WINDOWPOSCHANGING patch from staging
-fixed an issue with proton not using d3d9 override (whoopsie)

Disabled the following for now, has an issue that causes windows to open and immediately close:
-proton compatibility for staging patchset winex11.drv-mouse-coorrds (fixes https://bugs.winehq.org/show_bug.cgi?id=46309 which affects origin)
