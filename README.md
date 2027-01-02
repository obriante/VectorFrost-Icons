<!-- SPDX-FileCopyrightText: 2026-2027 VectorFrost contributors -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# VectorFrost Icons

[![Version v1.0.0](https://img.shields.io/badge/version-v1.0.0-126E78)](https://github.com/obriante/VectorFrost-Icons/tree/v1.0.0) [![Verification](https://github.com/obriante/VectorFrost-Icons/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/obriante/VectorFrost-Icons/actions/workflows/verify.yml) [![License GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-147D72)](LICENSE)

A GNOME icon theme with 115 SVG files from 70 original designs, covering 40 launchers, 26 places and 49 file types.

![VectorFrost Icons preview](screenshots/cover.png)

![VectorFrost folder icons in the Nautilus home directory.](screenshots/icons.png)

VectorFrost folder icons in the Nautilus home directory. Captured in an Arch Linux VM running GNOME Classic 51.2 with the full VectorFrost profile.

## Install from a ZIP

On the [Releases page](https://github.com/obriante/VectorFrost-Icons/releases), choose `VectorFrost-Icons-1.0.0.zip` and its matching `.sha256` file when available. The **Source code** downloads use the project layout. For a source installation, follow the Arch Linux instructions below instead.

1. In the download directory, run `sha256sum -c VectorFrost-Icons-1.0.0.zip.sha256`. Continue only if it reports `OK`.
2. Save the output of `gsettings get org.gnome.desktop.interface icon-theme`. Stop if `~/.local/share/icons/VectorFrost` exists or the path contains a symbolic link.
3. Extract the ZIP directly into `~/.local/share/icons/`. The archive contains the `VectorFrost/` directory.
4. Run `gsettings set org.gnome.desktop.interface icon-theme VectorFrost` as your desktop user.

Keep Adwaita and hicolor installed for fallback icons. Reopen Files to refresh the folder artwork. Applications that supply their own icons may look different.

To remove the ZIP installation, restore your previous theme settings and move only `~/.local/share/icons/VectorFrost` to the Trash. Choose one installation method per component.

## Install on Arch Linux

Use the [manual steps](#manual-installation) below with a regular account and the default home directory layout. For automated setup, use [VectorFrost Arch](https://github.com/obriante/VectorFrost-Arch). Both projects use the same paths. Choose one method per component.

### Prerequisites

Use an up-to-date Arch system and Git with SHA-256 repository support. `git clone` downloads the project and `cd` opens its directory. Skip those two steps if you already have the checkout open. Run `pacman` to install the required packages. The `--needed` flag skips up-to-date packages. Only package installation needs sudo.

```bash
git clone --branch v1.0.0 --single-branch https://github.com/obriante/VectorFrost-Icons.git
cd VectorFrost-Icons
sudo pacman -S --needed adwaita-icon-theme hicolor-icon-theme
```

### Manual installation

From a clean checkout, work in the project root as your desktop user. Check the destinations below first. Stop if a target exists or its path contains a symbolic link. Existing parent directories such as `~/.config` are fine.

Create the destination directories with `mkdir -p`, then copy the listed sources. The `-R` flag includes subdirectories and `--no-clobber` preserves existing files. Run the commands from the project root. Press Ctrl+H in Files to see hidden destinations.

```bash
mkdir -p ~/.local/share/icons
cp -R --no-clobber src/VectorFrost ~/.local/share/icons/
```

| Source | Destination |
|---|---|
| `src/VectorFrost` | `~/.local/share/icons/VectorFrost` |

#### Manual verification

Record your previous settings and follow [Activate](#activate). Record the previous icon theme first. Reopen Files and check the folder icons in your home directory.

## Dependencies

The install command combines build and runtime requirements. Use the test packages when running checks locally.

| Role | Packages |
|---|---|
| Runtime | adwaita-icon-theme, hicolor-icon-theme |
| Build | None |
| Additional test packages | python |

## Activate

Run `gsettings set org.gnome.desktop.interface icon-theme VectorFrost`. Restore your previous theme before removal. Check artwork with `python3 -IB tools/folder_icons.py`.

## Manual removal

Close the component and undo the changes described under [Activate](#activate). Restore any previous settings and remove any shortcuts you added. Review the Destination column under [Manual installation](#manual-installation). Move only the files or component directories you installed to the Trash. Keep later edits and shared parent directories. Leave system packages installed.

## Testing

From the project root, run these checks with the listed dependencies installed.

```bash
python3 -IB tools/folder_icons.py
```

GitHub Actions checks the component sources. Follow the [manual verification steps](#manual-verification) to check desktop activation.

## Author and license

[Orazio Briante](AUTHOR)

Copyright © 2026–2027 VectorFrost contributors.

Original VectorFrost Icons material is available under the GNU General Public License, version 3 or any later version, without warranty. See [LICENSE](LICENSE) for the full terms. External applications, libraries, plugins and third-party elements visible in the screenshot retain their respective licenses.
