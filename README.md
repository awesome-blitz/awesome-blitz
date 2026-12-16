# Awesome Blitz [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Compilers, editors, libraries, tools, games and communities for the Blitz BASIC family: Blitz2D, Blitz3D, BlitzPlus, BlitzMax and their open-source forks.

Blitz Research released Blitz3D, BlitzPlus and BlitzMax as open source between 2014 and 2015. This list collects what is still online and useful for writing, running or studying Blitz programs today.

## Contents

- [Compilers and runtimes](#compilers-and-runtimes)
  - [Official releases](#official-releases)
  - [Forks and reimplementations](#forks-and-reimplementations)
  - [Amiga Blitz Basic](#amiga-blitz-basic)
  - [Successor languages](#successor-languages)
- [Editors and IDEs](#editors-and-ides)
- [Libraries and extensions](#libraries-and-extensions)
  - [Blitz3D and BlitzPlus](#blitz3d-and-blitzplus)
  - [BlitzMax](#blitzmax)
- [Tools](#tools)
- [Games](#games)
- [Learning](#learning)
- [Communities](#communities)
- [Preserved](#preserved)

## Compilers and runtimes

### Official releases

- [Blitz3D](https://blitzresearch.itch.io/blitz3d) - Current Windows builds of Blitz3D from Blitz Research, free to download.
- [Blitz3D legacy files](https://nitrologic.itch.io/blitz3d) - The original Blitz3D 1.108 installer, its documentation pack and the Maplet level editor.
- [Blitz3D source](https://github.com/blitz-research/blitz3d_soloud) - Source of the current Blitz3D, with SoLoud audio in place of FMOD, under the zlib licence.
- [Blitz3D source (first release)](https://github.com/blitz-research/blitz3d) - The 2014 open-source release of Blitz3D, archived.
- [BlitzMax](https://nitrologic.itch.io/blitzmax) - Downloads of the original BlitzMax 1.50 and 1.51 for Windows, macOS and Linux.
- [BlitzMax source](https://github.com/blitz-research/blitzmax) - Source of the original BlitzMax compiler and modules, archived.
- [BlitzPlus source](https://github.com/blitz-research/blitzplus_msvc2017) - Source of BlitzPlus, set up to build with Visual Studio 2017.

### Forks and reimplementations

- [Blitz3D NG](https://blitz3d-ng.github.io/) - Blitz3D with LLVM code generation for 64-bit builds, Windows and macOS releases, Linux builds from source, and a new IDE. Some of the original samples run on macOS with few or no changes ([source](https://github.com/blitz3d-ng/package)).
- [Blitz3D TSS](https://github.com/ZiYueCommentary/Blitz3D) - Maintained fork of Blitz3D with fixes and extensions, used by many SCP: Containment Breach projects.
- [BlitzLLVM](https://xaymar.itch.io/blitzllvm) - Compiler for BlitzBasic, Blitz3D and BlitzPlus programs on LLVM, SDL3 and Vulkan, for Windows, Linux and macOS on x64 and arm64. Adds optimisation levels, cross-compiling, a source formatter and a recompiler for old Blitz executables ([source](https://github.com/Xaymar/BlitzLLVM)).
- [BlitzMax NG](https://blitzmax.org/) - The maintained open-source BlitzMax, with 64-bit builds for Windows, macOS, Linux, Raspberry Pi, Android and iOS ([source](https://github.com/bmx-ng/bmx-ng)).
- [BlitzNext](https://github.com/Farbfinsternis/bltznxt) - Compiles Blitz3D source to native Windows and Linux programs through C++17 and SDL3, with its own IDE and debugger, plugins in place of userlibs, and Steamworks support for publishing on Steam.
- [BlitzPRO](https://github.com/Euclid-Labs-Studio/BlitzPRO) - Fork of Blitz3D TSS with Direct3D 9 and 11 renderers, FX shaders, Jolt Physics with soft bodies, FMOD 2, multithreading and a new IDE. Used by SCP: Containment Breach 2.
- [BlitzSharp3D](https://github.com/blitzimagine/BlitzSharp3D) - The Blitz3D engine driven from .NET languages instead of BASIC.
- [BlitzX3D](https://github.com/Team-X3D/BlitzX3D) - Fork of Blitz3D TSS with a Direct3D 9 renderer, an ImGui-based IDE and debugger with a profiler, scenes, FX shaders, asynchronous texture loading and BASS audio. Used by several SCP: Containment Breach mods.
- [Bolt3D](https://bolt3d-engine.github.io/bolt3d/) - Blitz3D rebuilt on .NET 10 for Windows, macOS and Linux: 534 of the 536 commands, checked against Blitz3D 1.98, and 173 new ones for 3D and 2D physics, shadows, water, post effects and a GUI. With an editor, built-in help, example games and export to standalone apps ([source](https://github.com/bolt3d-engine/bolt3d)).
- [ZiYue4D](https://github.com/ZiYueCommentary/ZiYue4D) - Small BlitzBasic compiler built on LLVM.

### Amiga Blitz Basic

- [AmiBlitz3](https://github.com/AmiBlitz/AmiBlitz3) - Open-source continuation of Blitz Basic 2 for 68k Amiga computers, with its IDE and sources.
- [Blitz2](https://github.com/nitrologic/blitz2) - The Acid Software Blitz Basic 2 development tools for the Amiga.

### Successor languages

- [Cerberus X](https://www.cerberus-x.com/) - Community fork of Monkey X for cross-platform 2D games.
- [Monkey 2](https://github.com/blitz-research/monkey2) - Mark Sibly's follow-up to Monkey X, with 2D and 3D modules and the Ted2 IDE.
- [Monkey X](https://blitzresearch.itch.io/monkeyx) - Blitz Research's cross-platform language that followed BlitzMax.
- [Wonkey](https://github.com/wonkey-coders/wonkey) - Community fork of Monkey 2.

## Editors and IDEs

- [Blitz3D for VS Code](https://marketplace.visualstudio.com/items?itemName=dones.blitz3d) - Syntax checking, building and running Blitz3D programs from Visual Studio Code ([source](https://github.com/denesfilotas/vscode-blitz3d)).
- [Blitz Basic 2 for VS Code](https://github.com/MickGyver/vscode-amiga-blitzbasic) - Visual Studio Code support for Amiga Blitz Basic 2 and AmiBlitz.
- [BlitzMaster](https://github.com/HumanGamer/BlitzMaster) - Blitz3D IDE based on the Torsion editor.
- [BlitzMax for VS Code](https://marketplace.visualstudio.com/items?itemName=Hezkore.blitzmax) - BlitzMax extension with a language server and a debugger ([source](https://github.com/Hezkore/vscode-blitzmax-support)).
- [BlitzMax for Zed](https://github.com/EngiN33R/zed-blitzmax) - BlitzMax NG language support, build tasks and debugging for the Zed editor.
- [blitzmax-mode](https://www.sodaware.net/dev/tools/blitzmax-mode/) - Emacs major mode for BlitzMax ([source](https://github.com/Sodaware/blitzmax-mode)).
- [Geany BlitzMax plugin](https://github.com/GWRon/blitzmax-geany-plugin) - Compiler toolbar and syntax highlighting for BlitzMax in Geany.
- [MaxIDE](https://github.com/bmx-ng/maxide) - The default BlitzMax IDE, maintained for BlitzMax NG.

## Libraries and extensions

### Blitz3D and BlitzPlus

- [b3d-astar-pathfinding](https://github.com/mscansian/b3d-astar-pathfinding) - A* pathfinding for Blitz3D.
- [Blitz.ZipApi](https://www.sodaware.net/dev/blitz/libs/blitz.zipapi/) - Zip archives for BlitzPlus and Blitz3D: extract, create and compress banks ([source](https://github.com/Sodaware/blitz.zipapi)).
- [Blitzcord](https://github.com/AnalogFeelings/Blitzcord) - Blitz3D userlib for Discord Rich Presence through the Discord Game SDK.
- [BlitzHash](https://github.com/AnalogFeelings/BlitzHash) - SHA hashing for Blitz3D, using Crypto++.
- [BlitzNav](https://github.com/vektordex/BlitzNav) - Node-based navigation and movement helpers for Blitz3D, under CC BY 4.0.
- [BlitzToolbox](https://github.com/ZiYueCommentary/BlitzToolbox) - Collection of Blitz3D userlibs, under the MIT licence.
- [bOGL-2](https://github.com/AlexCeleste/bOGL-2) - Small OpenGL 3D engine for BlitzPlus and Blitz3D.
- [LibSGD](https://github.com/blitz-research/libsgd) - Mark Sibly's scene-graph game library, usable from Blitz3D, BlitzMax, C, Python and others, under the zlib licence.
- [OpenB3D](https://github.com/angros47/OpenB3D) - Library with Blitz3D-style 3D commands over OpenGL, for use from other languages.
- [Sodaware Blitz libraries](https://www.sodaware.net/dev/blitz/libs/) - Free Blitz3D and BlitzPlus libraries for TrueType fonts and zip archives.

### BlitzMax

- [bah.mod](https://github.com/maxmods/bah.mod) - Brucey's large collection of BlitzMax modules wrapping C and C++ libraries.
- [database.mod](https://github.com/bmx-ng/database.mod) - Database access for BlitzMax with drivers for SQLite, MariaDB, PostgreSQL, DuckDB and ODBC.
- [Dig](https://github.com/GWRon/Dig) - Game framework for BlitzMax with resource and scene management, sprites and bitmap fonts.
- [imgui.mod](https://github.com/bmx-ng/imgui.mod) - Dear ImGui bindings for BlitzMax.
- [MaxGUI](https://github.com/bmx-ng/maxgui.mod) - BlitzMax's native GUI modules, maintained for BlitzMax NG.
- [MiniB3D](https://github.com/si-design/minib3d) - Open-source OpenGL 3D engine for BlitzMax with Blitz3D-like commands.
- [openb3d.mod](https://github.com/markcwm/openb3d.mod) - BlitzMax wrapper for the OpenB3D library.
- [ray.mod](https://github.com/bmx-ng/ray.mod) - raylib bindings for BlitzMax.
- [sdl.mod](https://github.com/bmx-ng/sdl.mod) - SDL backend for BlitzMax graphics, audio and input.
- [steam.mod](https://github.com/bmx-ng/steam.mod) - Steamworks SDK support for BlitzMax NG.

## Tools

- [B3DDecomp](https://github.com/juanjp600/B3DDecomp) - Disassembler and decompiler for games built with Blitz3D and BlitzPlus.
- [B3DExport](https://github.com/Kippykip/B3DExport) - B3D export script for Blender 2.79, for Blitz3D, MiniB3D and OpenB3D.
- [fragMOTION](http://www.fragmosoft.com/) - Modelling and animation program that exports animated B3D models.
- [GUIde](https://github.com/wiebow/guide) - GUI form editor for BlitzPlus and BlitzMax.
- [io_scene_b3d](https://github.com/GreenXenith/io_scene_b3d) - Blender add-on for B3D export, kept up to date for newer Blender versions.
- [io_scene_b3d (original)](https://github.com/joric/io_scene_b3d) - Blender importer and exporter for B3D files.
- [RealmCrafter: Community Edition](https://rcce.rydetec.com/) - Open-source MMORPG engine written in Blitz, with BlitzForge, its own fork of the Blitz3D compiler ([source](https://github.com/RydeTec/rcce2)).
- [setup-blitzmax-action](https://github.com/Hezkore/setup-blitzmax-action) - GitHub Action that installs a chosen BlitzMax NG version.
- [Ultimate Unwrap 3D](https://www.unwrap3d.com/u3d/index.aspx) - Commercial UV mapping tool with a B3D plugin.
- [UnityB3D](https://github.com/Yackerw/UnityB3D) - Imports Blitz3D B3D models into Unity.

## Games

- [Blitz3D Sonic World Engine](https://github.com/Syllenze/Blitz3D-Sonic-World-Engine) - Source of a Sonic fan-game engine written in Blitz3D.
- [SCP - Containment Breach](https://www.scpcbgame.com/) - Horror game made with Blitz3D ([source](https://github.com/Regalis11/scpcb), CC BY-SA 3.0).
- [SCP - Containment Breach Ultimate Edition](https://github.com/Jabka666/scpcb-ue-my) - Large community remaster of SCP - Containment Breach, still in Blitz3D.
- [Stranded II](https://www.unrealsoftware.de/game_stranded2.php) - Island survival game made with Blitz3D, free to download.
- [Stranded II: Modern](https://github.com/shlifedev/Stranded-II-Modern) - Unofficial update of Stranded II for current Windows and macOS, with a WebGPU renderer.
- [TVTower](https://www.tvtower.org/) - TV station management game in the style of Mad TV, written in BlitzMax ([source](https://github.com/TVTower/TVTower)).

## Learning

- [bbarchives](https://github.com/nitrologic/bbarchives) - Archive of the code and gallery posted by users of blitzbasic.com from 2001 to 2016.
- [Blitz Basic Language Reference](https://github.com/ZiYueCommentary/Blitz-Basic-Language-Reference) - The Blitz Basic language reference, translated into several languages, archived.
- [Blitz Community Publications](https://github.com/Blitz-Community/Publications) - Manuals, courses and magazines about Blitz products, as PDFs.
- [Blitz3D Documentation](https://github.com/harnessyourhopes/Blitz3D-Documentation) - Rewritten command reference for Blitz3D.
- [Blitz3D examples](https://github.com/Pakz001/Blitz3d) - Many small Blitz3D programs: platformers, level generators, pathfinding and AI.
- [Blitz3D resources](https://github.com/nitrologic/blitz3d) - A Blitz3D programming manual as a PDF, with other Blitz3D material.
- [BlitzBasic forum backup](https://blitz-community.github.io/blitzbasic-backup/) - Readable copy of the old official Blitz forums, including the Blitz3D, BlitzPlus and BlitzMax boards.
- [BlitzMax API reference](https://blitzmax.org/docs/en/api/intro/) - Reference of the BlitzMax NG modules.
- [BlitzMax community code](https://github.com/Blitz-Community/blitzmax) - BlitzMax code archive, wiki and tutorials kept by the Blitz Community.
- [BlitzMax community resources](https://blitzmax.org/docs/en/community/resources/) - Catalogue of third-party BlitzMax modules, engines and IDEs.
- [BlitzMax design patterns](https://github.com/woollybah/blitzmax-design-patterns) - Common design patterns written in BlitzMax NG.
- [BlitzMax getting started](https://blitzmax.org/docs/en/setup/get_started/) - Installing BlitzMax NG and the language reference.
- [BlitzPlus examples](https://github.com/Pakz001/blitzplusexamples) - BlitzPlus code examples.
- [GitHub topic: blitz3d](https://github.com/topics/blitz3d) - Repositories tagged Blitz3D on GitHub.
- [GitHub topic: blitzmax](https://github.com/topics/blitzmax) - Repositories tagged BlitzMax on GitHub.
- [Mojolabs forum backup](https://github.com/Blitz-Community/mojolabs-backup) - Offline archive of the Mojolabs forum, which hosted the Blitz community after blitzbasic.com.
- [SyntaxBomb forum backup](https://blitz-community.github.io/syntaxbomb-backup/) - Readable copy of the SyntaxBomb forum, a later home of the Blitz community.

## Communities

- [Blitz Community](https://blitzdev.net/) - Overview of the Blitz languages and their successors, with links to the community archives.
- [BlitzBasic Portal](https://www.blitzforum.de/) - German-language Blitz forum, readable, with new sign-ups closed.
- [BlitzCoder](https://www.blitzbasic.org/forum/index.php) - Forum for Blitz3D, BlitzPlus, BlitzMax and Monkey.
- [Blitz3D NG Discord](https://discord.com/invite/E6kTHXn) - Chat server of the Blitz3D NG project.
- [BlitzMax community on itch.io](https://nitrologic.itch.io/blitzmax/community) - Discussion board on the BlitzMax download page.
- [BlitzMax Discord](https://discord.com/invite/yVxkBybBsY) - Chat server of the BlitzMax NG project.
- [SoCoder](https://www.socoder.net/) - Long-running hobby programming forum with many Blitz users.

## Preserved

These sites are gone; the links are copies kept by the Internet Archive.

- [BLIde](https://web.archive.org/web/20141226122921/http://www.blide.org/) - Archived site of BLIde, a Windows IDE for BlitzMax.
- [Blitz Basic for PC](https://archive.org/details/blitz_basic_pccd) - Archived CD of the original Blitz Basic for Windows.
- [Blitz Research website](https://web.archive.org/web/20170603205639/http://www.blitzbasic.com/) - Archived copy of blitzbasic.com, the official Blitz site, from 2017.
- [Blitz3D code archives](https://web.archive.org/web/20150208051623/http://www.blitzbasic.com/codearcs/codearcs.php) - Archived code archives of blitzbasic.com.
- [Blitz3D online manual](https://web.archive.org/web/20141123210353/http://www.blitzbasic.com/b3ddocs/docs.php) - Archived online Blitz3D command reference with user comments.
- [BlitzPlus online manual](https://web.archive.org/web/20150407030731/http://www.blitzbasic.com/bpdocs/docs.php) - Archived online BlitzPlus command reference.
- [FastLibs](https://web.archive.org/web/20141224160359/http://fastlibs.com/) - Archived site of FastExt, FastImage and FastText, commercial Blitz3D extensions.
- [IDEal](https://web.archive.org/web/20150103150236/http://www.fungamesfactory.com/) - Archived site of IDEal, an IDE for Blitz Basic, BlitzPlus and Blitz3D.
- [Xors3D](https://web.archive.org/web/20120301034007/http://xors3d.com/) - Archived site of Xors3D, a Direct3D 9 engine with Blitz3D-style commands.

## Contributing

Contributions are welcome. Read the [contribution guidelines](CONTRIBUTING.md) first.
