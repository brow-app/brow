<p align="center">
  <img src="resources/brow-assets/legacy.png" width="128" alt="brow icon">
</p>

<h1 align="center">brow</h1>

<p align="center">
  A calm, Arc-style browser for macOS that looks native.<br>
  Built on <a href="https://github.com/imputnet/helium">Helium</a> and Chromium.
</p>

<p align="center">
  <img src="resources/brow-assets/clips/brow.webp" width="840" alt="A short film of brow: the sidebar takes each website's colours, tabs are cleared, Spaces change, pages glide side by side, the Library slides in, and profile icons melt into each other">
</p>

---

> [!WARNING]
> **Early release.** brow is at version 0.3 and is a personal project.
> Many features are new and not fully tested yet, so expect bugs, odd
> glitches and the occasional crash. There are no automatic updates: check
> [Releases](../../releases) for new versions. Found a problem? Please
> [open an issue](../../issues).

## What it is

brow is a Mac browser with your tabs in a Liquid Glass sidebar, Spaces for
keeping work and life apart, and a search pop-up that also runs commands.
It keeps Helium's privacy: no Google services, no tracking, and brow itself
never phones home.

## Features

The film above and the moving pictures below are drawings of how brow works,
not recordings.

### The sidebar
- **Liquid Glass**: the sidebar is real macOS glass. Pinned open it shows
  your desktop through it; tucked away it floats over the page when you
  move the pointer to the left edge.
- **Website colours**: the sidebar, the top bar and the split-view bars pick
  up a soft tint from the site you're on, and the text switches between light
  and dark to stay readable.
- **Address bar in the sidebar**, with back / forward / reload and the window
  buttons in one tidy row at the top.
- **Bangs**: type `!w cats` to search Wikipedia straight away, in the address
  bar or the search pop-up. Add your own in Settings.
- **Tabs on top** if you prefer the classic look (Settings › Appearance).

### Tabs

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="resources/brow-assets/clips/saved-dark.webp">
    <img src="resources/brow-assets/clips/saved-light.webp" width="560" alt="A tab is dragged above the line in the sidebar and stays there">
  </picture>
</p>

- **Saved tabs** sit above the line and stay with you; **session tabs** below
  the line are for now. Drag a tab across the line to move it.
- Closing a saved tab only puts it to sleep (−); close it again to remove it.
- **Pin a tab to the top** of its section with the pin that appears on hover;
  unpin it and it goes back where it was.
- **Pinned tiles** at the top of the sidebar, a set for each Space.
- **Folders**, and folders inside folders, for saved tabs.
- **Back to where it was**: when a saved tab wandered off to another page, click
  its icon to return to the page you saved.
- **Clear** on the line closes everything below it; ⇧⌘T brings it all back.
- **Auto-archive**: tabs you haven't looked at in 12 hours (you can change
  this) are closed and kept in the archive.

- **Previews**: rest the pointer on a pinned or saved Gmail tab to see what's
  unread, or on Google Calendar or Notion Calendar for today's events and a
  button to join the call. Notion, Figma, Linear and Confluence show your recent
  pages. All of it is read on your Mac with your own sign-in.
- **⌘D** saves the tab you're on. brow has no bookmarks: saved tabs and folders
  take their place.

### Spaces

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="resources/brow-assets/clips/spaces-dark.webp">
    <img src="resources/brow-assets/clips/spaces-light.webp" width="560" alt="The sidebar slides from one Space to the next, and the window takes its colours">
  </picture>
</p>

- Each Space has its own tabs, icon and profile. Pick one of brow's own icons or
  any emoji.
- Switch with a two-finger swipe, or at the bottom of the sidebar: the other
  Spaces show up as dots when you move the pointer there.
- The **+** next to them makes a new tab, folder, split view, Space or profile.
- **Profiles** keep sign-ins apart. Each has a little face or animal you choose,
  and they melt into each other when you change your mind.

### Search pop-up
- ⌘T opens a glass search pop-up instead of an empty tab: type to search,
  open a site or jump to an open tab. The first row is always what Enter does.
- **Commands**: type what you want to do, such as "hibernate" or "move tab", and
  pick it from the list. Press Tab in the empty field to see them all.
- Drag it anywhere; brow remembers where you put it.
- Prefer a page? Settings lets ⌘T or the New Tab button open a glass new tab with
  the search field in the middle.

### Split view

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="resources/brow-assets/clips/split-dark.webp">
    <img src="resources/brow-assets/clips/split-light.webp" width="560" alt="A second and a third page slide in next to the first one">
  </picture>
</p>

- **Drop a tab onto another tab** to view them side by side.
- **Scrolling Split View**: add a third tab (or more) and the pages sit in a
  strip you glide through with two fingers. Drag the edges to resize, and put
  panes you're not using to sleep to save battery. Each pane has its own
  back / forward / reload. (Vertical tabs only.)

### Little windows
- A link you click in another app opens in a small window of its own. Keep it by
  sending it to a Space with ⌘O, or just close it. You can turn this off.

### The Library

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="resources/brow-assets/clips/library-dark.webp">
    <img src="resources/brow-assets/clips/library-light.webp" width="560" alt="The Library slides in with downloads, pictures and all Spaces">
  </picture>
</p>

- Click the box at the bottom of the sidebar and the Library slides in:
  your **media**, **downloads**, all your **Spaces** side by side, and
  **archived tabs** with your history (also ⌘Y). Everything can be searched.
- Hover the box and your recent downloads rise out of it: drag a file straight
  into any app.
- It shows a little preview of your latest download and a progress ring while
  a file comes in.

### Passwords
- brow offers to save your passwords, fills them in and suggests strong ones.
  They stay on your Mac, locked with a key in your keychain, and aren't synced.
- **Bring yours along** from another browser or Apple's Passwords app with the
  file they export, and take them out again the same way.
- The key in the address bar opens all of them in a small pop-up, and Settings
  has a page to search, add and edit them for every profile.
- Happy with another password manager? Turn brow's off in Settings.

### Settling in
- The welcome fills the whole screen. You name your profile and first Space, pick
  the sites you want pinned, and choose the look, search and privacy. It brings
  history, extensions and bookmarks (as saved tabs) from your other browsers.
  From Arc it can also bring your spaces, folders and pinned tabs.
- brow's own Settings window (⌘,) has everything that is special to brow, with
  keyboard shortcuts you can change.
- Want to begin again? **Start Fresh** in the download moves brow's data to the
  Trash, after asking you.

### Feels like a Mac
- Real macOS menus, glass pop-ups, SF Symbols icons, Apple text sizes and
  gentle animations. Reduce Motion and Reduce Transparency are respected.
- Now Playing cards in the sidebar for music and video, with play / pause,
  skip, mute and Picture in Picture. A playing video pops out by itself when
  you leave its tab.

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
- brow has no passkeys of its own and can't use the ones in iCloud Keychain:
  Apple only allows that for browsers it has approved. Use your password there.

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
- [Cra](https://github.com/crabrowser/cra) (MIT) and
  [Ardia](https://github.com/ardia-browser/ardia) (Apache-2.0), two other
  browsers for people who miss Arc: many of brow's animations are ported from
  theirs,
- and [Arc](https://arc.net), whose ideas inspired it.

brow is an independent project and is not made by or connected to The Browser
Company, Helium or Google.

## License

brow's own code and patches, like Helium's, are licensed under GPL-3.0. See
[LICENSE](LICENSE). Content imported from other projects keeps its original
license (for example, unmodified code from ungoogled-chromium stays under its
[BSD 3-Clause license](LICENSE.ungoogled_chromium)).
