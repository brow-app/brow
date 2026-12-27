# Contributing to brow

Thanks for wanting to help. Anyone can propose a change. The maintainer looks at
every one and decides what goes in; nothing reaches `main` without that.

You don't have to write code: a clear
[bug report](https://github.com/brow-app/brow/issues/new/choose) helps a lot.
Security problems go through [SECURITY.md](SECURITY.md), not a public issue.

## Before you start

- **Small fix?** Just open a pull request.
- **Something you can see or a new feature?** Open an issue first and wait for a
  yes. That way you don't spend a weekend on something that won't be merged.

## What fits brow

- It should look and feel like Apple made it: system font, SF Symbols, native
  menus, calm animations. Both layouts (sidebar and tabs on top), light and dark,
  and Reduce Motion should all work.
- **brow doesn't phone home.** No telemetry, and no request to any server that the
  person using brow didn't ask for.
- Battery matters: no polling, and no animation that keeps running unseen.
- Never copy artwork or code from Arc, Apple or Microsoft. Code from other open
  projects is fine if its license fits GPL-3.0; keep its notice and say where it
  comes from.

## How the code is organized

brow is a stack of patches on top of
[helium-macos](https://github.com/imputnet/helium-macos). Ours are in
[`patches/brow/`](patches/brow), applied in the order of
[`patches/series`](patches/series). Everything else in `patches/`, and the
`helium-chromium` submodule, belongs to Helium: please don't change it here.

New brow code usually lives in files of its own under
`chrome/browser/ui/views/brow/`, called from as few places in Chromium as
possible. The notes pages are in `chrome/browser/resources/brow_notes/`
(`prosemirror.js` there is a packed library, so don't edit it by hand).

## Building

You need a Mac with Xcode 26 or newer, around 100 GB of free disk and patience: the
first build takes several hours, later ones a few minutes. Install the
[build dependencies](docs/building.md#build-dependencies) and `quilt` first. Then,
in zsh:

```sh
git clone --recurse-submodules https://github.com/brow-app/brow.git
cd brow
source dev.sh
he setup
he build
he run
```

`he run` uses a profile of its own, so your everyday brow isn't touched.

## Making a change

One change, one patch. Add a new patch on top instead of editing an existing one:

```sh
cd build/src
quilt new brow/my-change.patch
quilt add path/to/file      # before you edit it
# edit, he build, he run, try it
quilt refresh
he unmerge                  # puts your patch into patches/series
```

Then check the patches, commit `patches/brow/my-change.patch` and
`patches/series`, and open a pull request against `main`:

```sh
cd ../..
./helium-chromium/devutils/lint.py -t .
```

To go on working after that, run `he merge` first.

Please leave the version number alone; it changes when your work is merged.

## The pull request

- Say what changes for someone using brow, and how you tried it. For anything
  visible, add a screenshot or a short recording.
- AI tools are fine. You're responsible for the result: understand it, and run it
  yourself before you send it.
- The automatic checks have to pass. For a first contribution they start once the
  maintainer allows them.
- brow is a personal project, so an answer can take a while, and the answer can be
  no, even to good work.

By contributing you agree that your work is published under brow's license,
[GPL-3.0](LICENSE), and that you have the right to share it.
