<p align="center">
  <img src="resources/brow-assets/legacy.png" width="128" alt="brow icon">
</p>

<h1 align="center">brow</h1>

<p align="center">
  A calm, Arc-style browser for macOS that looks native.<br>
  Built on <a href="https://github.com/imputnet/helium">Helium</a> and Chromium.
</p>

---

> [!WARNING]
> **Early release.** brow is at version 0.2.x and is a personal project.
> Many features are new and not fully tested yet, so expect bugs, odd
> glitches and the occasional crash. There are no automatic updates: check
> [Releases](../../releases) for new versions. Found a problem? Please
> [open an issue](../../issues).

## What it is

brow is a Mac browser with your tabs in a Liquid Glass sidebar, Spaces for
keeping work and life apart, and a search pop-up instead of empty new tabs.
It keeps Helium's privacy: no Google services, no tracking, and brow itself
never phones home.

## Features

### The sidebar
- **Liquid Glass**: the sidebar is real macOS glass. Pinned open it shows
  your desktop through it; tucked away it floats over the page when you
  move the pointer to the left edge.
- **Website colours**: the sidebar, the top bar and the split-view bars pick
  up a soft tint from the site you're on, and the text switches between light
  and dark to stay readable.
- **Address bar in the sidebar**, with back / forward / reload and the window
  buttons in one tidy row at the top.
- **Tabs on top** if you prefer the classic look (Settings › Appearance).

### Tabs
- **Saved tabs** sit above the line and stay with you; **session tabs** below
  the line are for now. Drag a tab across the line to move it.
- Closing a saved tab only puts it to sleep (−); close it again to remove it.
- **Pin a tab to the top** of its section with the pin that appears on hover;
  unpin it and it goes back where it was.
- **Auto-archive**: tabs you haven't looked at in 12 hours (you can change
  this) are closed and kept in the archive.

### Spaces
- Each Space has its own tabs, emoji and profile. Switch with the emoji row at
  the bottom of the sidebar or a two-finger swipe.

### Search pop-up
- ⌘T opens a glass search pop-up instead of an empty tab: type to search,
  open a site or jump to an open tab. The first row is always what Enter does.
- Drag it anywhere; brow remembers where you put it.

### Split view
- **Drop a tab onto another tab** to view them side by side.
- **Scrolling Split View**: add a third tab (or more) and the pages sit in a
  strip you glide through with two fingers. Drag the edges to resize, and put
  panes you're not using to sleep to save battery. Each pane has its own
  back / forward / reload. (Vertical tabs only.)

### Downloads and archive
- One corner button at the bottom of the sidebar. Hover it and your recent
  downloads unfold right in the sidebar: drag a file straight into any app.
- It shows a little preview of your latest download and a progress ring while
  a file comes in.
- Click it for the archive: closed tabs and your history in one searchable
  panel (also ⌘Y).

### Feels like a Mac
- Real macOS menus, glass pop-ups, SF Symbols icons, Apple text sizes and
  gentle animations. Reduce Motion and Reduce Transparency are respected.
- Now Playing cards in the sidebar for music and video, with play / pause,
  skip, mute and Picture in Picture.

## Download

1. Go to [Releases](../../releases) and download the latest `brow-<version>.dmg`.
2. Open it and drag **brow** into Applications.
3. Open brow. macOS will say it can't verify brow, because brow isn't signed
   with a paid Apple developer ID. Click **Done** (not Move to Bin).
4. Open **System Settings › Privacy & Security**, scroll down to
   "brow was blocked…" and click **Open Anyway**, then confirm.
   You only need to do this once.

Needs a Mac with Apple silicon and macOS 26 or later.

**Good to know**
- brow does not update itself. Download new versions from Releases.
- Some streaming sites (Netflix and other DRM video) may not play.
- Passkeys / Touch ID on websites may not work.

## Building it yourself

brow is a set of patches on top of
[helium-macos](https://github.com/imputnet/helium-macos). The brow patches
are in [`patches/brow/`](patches/brow). The build takes several hours and
around 100 GB of disk; see [docs/building.md](docs/building.md) for Helium's
steps, then `./brow-release.sh` to make a release build and a .dmg.

## Credits

brow wouldn't exist without:
- [Helium](https://github.com/imputnet/helium) by The Helium Authors, which
  brow is built on,
- [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium)
  and [ungoogled-chromium-macos](https://github.com/ungoogled-software/ungoogled-chromium-macos),
- [Chromium](https://www.chromium.org/) by The Chromium Authors,
- and [Arc](https://arc.net), whose ideas inspired it.

brow is an independent project and is not made by or connected to The Browser
Company, Helium or Google.

## License

brow's own code and patches, like Helium's, are licensed under GPL-3.0. See
[LICENSE](LICENSE). Content imported from other projects keeps its original
license (for example, unmodified code from ungoogled-chromium stays under its
[BSD 3-Clause license](LICENSE.ungoogled_chromium)).
