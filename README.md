# ![BMM++](images/title.svg)

BMM++ is a desktop mod manager for [Balatro](https://store.steampowered.com/app/2379780/Balatro/). Browse mods, install them into your game, and manage what’s installed. After your first online visit, you can browse the cached catalog without a connection. Downloading a new mod still needs the network.

This is a maintained fork of [Skyline’s Balatro Mod Manager](https://github.com/skyline69/balatro-mod-manager). The original service shut down; BMM++ uses its own [mod index](https://github.com/ahmmkh/balatro-mod-index) and catalog server.

## Get BMM++

**Start at [GitHub Releases](https://github.com/ahmmkh/balatro-mod-manager/releases).** If the page is empty, there is no public BMM++ installer yet; [run from source](#run-from-source) instead. A pre-release is a test build, not a stable release.

| Platform | What to look for under **Assets** |
| --- | --- |
| Windows (x64) | `.exe` setup or `.msi` installer |
| macOS (Apple Silicon and Intel) | Universal `.dmg`; drag **BMM++** into Applications |
| Linux (x64) | `.AppImage`, `.deb`, `.rpm`, or `.flatpak` |

On macOS, builds signed ad hoc are **not Apple-notarized**. If Gatekeeper blocks first launch, verify that the download came from this fork before using **System Settings → Privacy & Security → Open Anyway**. Don’t disable Gatekeeper system-wide.

On Steam Deck or another Flatpak host, install a downloaded bundle with `flatpak install --user ./balatro-mod-manager.flatpak`, then run `flatpak run io.balatro.ModManager`. On Linux, BMM++ expects the Steam version of Balatro. Xbox Game Pass installations are not supported.

## Run from source

Install [Rust](https://rustup.rs/), [Bun](https://bun.sh/), and the [Tauri 2 prerequisites for your OS](https://v2.tauri.app/start/prerequisites/). From a terminal:

```sh
git clone https://github.com/ahmmkh/balatro-mod-manager.git
cd balatro-mod-manager
bun install
bun run tauri dev
```

Use `bun run tauri build` to build a native bundle for your machine. `bun run dev` starts only the web UI; mod installation and game detection need the desktop app.

## Follow releases

- **Get notified when a version ships:** on the [GitHub repository](https://github.com/ahmmkh/balatro-mod-manager), choose **Watch → Custom → Releases**. For a feed reader, use [releases.atom](https://github.com/ahmmkh/balatro-mod-manager/releases.atom).
- **Check the downloads:** [Release health](https://github.com/ahmmkh/balatro-mod-manager/actions/workflows/release-health.yml) checks public installer assets on publication and daily. Open a run’s summary to see which downloads were checked. This checks availability, not whether an installer runs.
- **Diagnose a missing release:** check the [build and packaged smoke tests](https://github.com/ahmmkh/balatro-mod-manager/actions/workflows/build.yml), then the [draft release workflow](https://github.com/ahmmkh/balatro-mod-manager/actions/workflows/release.yml). A successful draft is not public until a maintainer publishes it. The [manual release checklist](docs/release-checklist.md) covers installation and in-game behavior.

To retry draft creation manually, open the draft release workflow and enter the **run ID** from the successful installer build’s URL (`…/actions/runs/<id>`). Use a build from `main` or `release` while its artifacts are still available (one-day retention). The workflow reads the version and notes from that build’s commit and targets the same commit for the release tag. If that version’s tag already points elsewhere, bump the version and rebuild rather than moving the tag.

## Credits and license

Thanks to Skyline and the original contributors. Font by Daniel Linssen. BMM++ is distributed under the [GNU General Public License v3](LICENSE).
