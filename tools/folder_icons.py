#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 VectorFrost contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Reproduce the original VectorFrost icon designs and check their aliases."""

import argparse
from pathlib import Path

PLACES = Path(__file__).resolve().parents[1] / "src/VectorFrost/scalable/places"
HEADER = """<!-- SPDX-FileCopyrightText: 2026 VectorFrost contributors -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
"""
TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<path fill="#233e53" d="M4 16q0-6 6-6h14l7 6h23q6 0 6 6v26H4Z"/>
<rect x="10" y="19" width="44" height="20" rx="3" fill="#c6efed"/>
<rect x="3" y="22" width="58" height="33" rx="6" fill="{c}"/>
<path d="{glyph}" transform="translate(0 2)" stroke="#f3ffff" fill="none" stroke-width="3.1" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
# Icon names sharing each design, folder color and foreground path.
DESIGNS = [
    (
        "folder inode-directory folder-open folder-visiting",
        "#147e82",
        "M19 32h26 M19 40h16",
    ),
    (
        "folder-projects folder-project folder-development",
        "#315675",
        "M27 29l-7 7 7 7 M37 29l7 7-7 7 M34 26l-4 20",
    ),
    ("folder-documents", "#356aa2", "M25 25h10l5 5v16H25Z M29 34h7 M29 40h7"),
    ("folder-download folder-downloads", "#087c70", "M32 25v15m-7-7 7 7 7-7M22 44h20"),
    ("folder-pictures", "#825c96", "M21 27h22v18H21Z M22 42l7-7 5 5 4-4 5 5 M36 32h.2"),
    ("folder-videos", "#a24e66", "M20 29h15v14H20Z M35 34l9-5v14l-9-5"),
    (
        "folder-music",
        "#6855a3",
        "M28 42V29l13-3v13M28 42a3 3 0 1 1-3-3h3 M41 39a3 3 0 1 1-3-3h3",
    ),
    ("folder-desktop user-desktop", "#396a87", "M20 26h24v15H20Z M32 41v5 M26 46h12"),
    (
        "folder-publicshare folder-public",
        "#9f6227",
        "M24 35l12-7 M24 37l12 7 M24 36a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M42 27a3 3 0 1 1-6 0 3 3 0 1 1 6 0 M42 45a3 3 0 1 1-6 0 3 3 0 1 1 6 0",
    ),
    ("folder-templates", "#576886", "M22 26h20v19H22Z M22 33h20 M29 33v12"),
    (
        "user-home folder-home",
        "#176879",
        "M20 35l12-10 12 10 M24 33v12h16V33 M32 45v-7",
    ),
    (
        "folder-remote",
        "#286797",
        "M21 43h21a5 5 0 0 0 0-10 9 9 0 0 0-17-1 6 6 0 0 0-4 11Z",
    ),
    ("folder-drag-accept", "#0b7560", "M21 35l8 8 14-16"),
    ("folder-favorites", "#985938", "M32 24l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1Z"),
    (
        "folder-locked",
        "#73558c",
        "M23 33h18v13H23Z M27 33v-3a5 5 0 0 1 10 0v3 M32 38v3",
    ),
    (
        "folder-saved-search",
        "#226782",
        "M37 33a8 8 0 1 1-16 0 8 8 0 1 1 16 0 M35 39l8 8",
    ),
    (
        "folder-sync",
        "#197272",
        "M21 34a11 11 0 0 1 20-4l-1-6 M41 30h-6 M43 38a11 11 0 0 1-20 4l1 6 M23 42h6",
    ),
]

# Geometric launcher artwork keyed by desktop icon name.
APPS = PLACES.parent / "apps"
TILE = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<rect x="4" y="5" width="56" height="55" rx="14" fill="#162f43"/>
<rect x="4" y="3" width="56" height="54" rx="14" fill="{c}"/>
<path d="{line}" stroke="#eeffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="{mark}" fill="#91f5de"/>
</svg>"""
LAUNCHERS = {
    "hwloc": (
        "#215774",
        "M32 22v8 M16 38v-8h32v8 M32 30v8",
        "M24 11h16v12H24Z M10 37h12v10H10Z M26 37h12v10H26Z M42 37h12v10H42Z",
    ),
    "fluid": (
        "#475692",
        "M32 46H14V14h36v12 M14 23h36 M24 23v23 M19 18h1",
        "M32 28l21 8-9 3 6 8-5 3-5-8-5 7Z",
    ),
    "org.gnome.Nautilus": (
        "#116c79",
        "M13 44V17h14l5 6h19v21Z M13 27h38",
        "M20 33h15v5H20Z",
    ),
    "org.gnome.Console": (
        "#2a5068",
        "M15 20h34v23H15Z M21 26l6 5-6 5",
        "M31 35h11v3H31Z",
    ),
    "org.gnome.Terminal": (
        "#3c4981",
        "M14 16h36v30H14Z M14 23h36 M20 29l6 5-6 5",
        "M30 37h13v3H30Z M19 18h4v3h-4Z",
    ),
    "terminator": (
        "#a24756",
        "M13 17h38v28H13Z M32 17v28 M32 31h19 M19 26l5 5-5 5",
        "M37 22h8v4h-8Z M37 36h8v4h-8Z",
    ),
    "org.gnome.Calculator": (
        "#305873",
        "M16 31h11m-5.5-5.5v11 M37 31h11 M18 40l7 7m0-7-7 7 M38 41h9m-9 5h9",
        "M15 13h34v9H15Z",
    ),
    "org.gnome.Calendar": (
        "#a9425b",
        "M15 19h34v28H15Z M15 27h34 M23 14v9 M41 14v9",
        "M21 32h6v5h-6Z M30 32h6v5h-6Z M39 32h5v5h-5Z M21 40h6v4h-6Z M30 40h6v4h-6Z",
    ),
    "org.gnome.clocks": (
        "#285678",
        "M32 14a17 17 0 1 1 0 34 17 17 0 1 1 0-34 M32 20v11l9 5",
        "M32 27a4 4 0 1 0 0 8 4 4 0 1 0 0-8",
    ),
    "org.gnome.TextEditor": (
        "#345e99",
        "M38 15H16v32h25V36 M22 23h9 M22 30h5 M22 38h5",
        "M30 40l2-8 15-17 6 6-16 17Z",
    ),
    "org.gnome.Settings": (
        "#52637e",
        "M15 20h34 M15 31h34 M15 42h34",
        "M21 14h7v12h-7Z M37 25h7v12h-7Z M26 36h7v12h-7Z",
    ),
    "org.gnome.SystemMonitor": (
        "#11766d",
        "M12 32h10l5-12 8 24 6-15 3 3h8 M16 48h32",
        "M17 14h5v8h-5Z M41 14h5v8h-5Z",
    ),
    "org.gnome.DiskUtility": (
        "#475f72",
        "M15 15h34v32H15Z M33 18a11 11 0 1 0 10 14 M32 29l11-7",
        "M28 29a4 4 0 1 0 8 0 4 4 0 1 0-8 0 M20 41h6v3h-6Z",
    ),
    "org.gnome.baobab": (
        "#455d92",
        "M29 15a16 16 0 1 0 17 18H29Z M29 33l-9 10",
        "M34 12v16h16a16 16 0 0 0-16-16",
    ),
    "org.gnome.Software": (
        "#195f86",
        "M16 24h32l3 22H13Z M25 24v-4a7 7 0 0 1 14 0v4",
        "M30 28h4v5h5v4h-5v5h-4v-5h-5v-4h5Z",
    ),
    "org.gnome.Contacts": (
        "#835385",
        "M16 15h33v32H16Z M12 24h8 M12 38h8 M26 40q8-11 17 0",
        "M34 20a6 6 0 1 0 0 12 6 6 0 1 0 0-12",
    ),
    "org.gnome.Maps": (
        "#237b62",
        "M15 20l10-4 14 4 10-4v26l-10 4-14-4-10 4Z M25 16v26",
        "M37 39q-8-10-8-14a8 8 0 0 1 16 0q0 4-8 14 M34 25a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
    ),
    "org.gnome.Weather": (
        "#256e9b",
        "M21 44a7 7 0 0 1-1-14 11 11 0 0 1 21-1 8 8 0 1 1 2 15Z",
        "M32 19a9 9 0 1 1 15 6l-4-1-4-3Z",
    ),
    "org.gnome.Loupe": (
        "#7555a1",
        "M27 15a13 13 0 1 0 0 26 13 13 0 1 0 0-26 M37 38l11 11",
        "M18 32l7-9 6 7 3-3 3 5Z",
    ),
    "org.gnome.Snapshot": (
        "#345a75",
        "M13 22h9l4-6h12l4 6h9v23H13Z M32 25a8 8 0 1 0 0 16 8 8 0 1 0 0-16",
        "M29 33a3 3 0 1 0 6 0 3 3 0 1 0-6 0 M43 26h5v4h-5Z",
    ),
    "org.gnome.Showtime": (
        "#9b4263",
        "M13 17h38v28H13Z M19 17v28 M45 17v28",
        "M27 23v16l13-8Z",
    ),
    "org.gnome.Music": (
        "#69569c",
        "M26 41V21l20-5v20 M26 27l20-5",
        "M26 40a6 5 0 1 1-12 0 6 5 0 1 1 12 0 M46 35a6 5 0 1 1-12 0 6 5 0 1 1 12 0",
    ),
    "org.gnome.SoundRecorder": (
        "#a23d55",
        "M19 29a13 13 0 0 0 26 0 M32 42v6 M25 48h14",
        "M26 19a6 6 0 0 1 12 0v11a6 6 0 0 1-12 0Z",
    ),
    "org.gnome.Shell.Extensions": (
        "#097775",
        "M15 18h11a6 6 0 1 1 12 0h8v10a6 6 0 1 1 0 12v6H15Z",
        "M23 27h14v10H23Z",
    ),
    "org.gnome.Epiphany": (
        "#166b9a",
        "M32 14a17 17 0 1 0 0 34 17 17 0 1 0 0-34 M15 31h34 M32 14q-15 17 0 34",
        "M34 17q14 14 0 28q6-14 0-28",
    ),
    "org.gnome.Geary": (
        "#27649c",
        "M13 19h38v25H13Z M13 19l19 15 19-15",
        "M17 40l8-8 4 3-5 5Z M47 40l-8-8-4 3 5 5Z",
    ),
    "org.gnome.FileRoller": (
        "#825736",
        "M15 15h34v32H15Z M29 15v6h6v5h-6v5h6",
        "M28 34h8l2 9H26Z",
    ),
    "org.gnome.Logs": (
        "#426378",
        "M15 17h34v28H15Z M27 24h15 M27 31h15 M27 38h10",
        "M19 22h4v4h-4Z M19 29h4v4h-4Z M19 36h4v4h-4Z",
    ),
    "org.gnome.Connections": (
        "#395f96",
        "M12 15h26v17H12Z M26 32v13h25V28H38 M18 38h8",
        "M31 36h15v5H31Z M17 20h15v5H17Z",
    ),
    "org.gnome.Papers": (
        "#a44c49",
        "M20 12h17l8 9v25H20Z M37 12v9h8 M14 20v31h24",
        "M25 25h15v5H25Z M25 33h12v3H25Z M25 39h9v3h-9Z",
    ),
    "org.gnome.Characters": (
        "#7a548d",
        "M14 43l10-27 10 27 M18 34h12 M40 29l5 5 5-5",
        "M43 14h4v12h-4Z M39 18h12v4H39Z M39 40h12v4H39Z",
    ),
    "org.gnome.Boxes": (
        "#5064a2",
        "M32 12l18 10v19L32 51 14 41V22Z M14 22l18 10 18-10 M32 32v19",
        "M21 21l11-6 11 6-11 6Z",
    ),
    "org.gnome.tweaks": (
        "#286870",
        "M15 15v31 M32 15v31 M49 15v31",
        "M10 21h10v9H10Z M27 33h10v9H27Z M44 17h10v9H44Z",
    ),
    "org.gnome.SimpleScan": (
        "#235b7c",
        "M14 34h36v12H14Z M17 28l26-15 M19 40h13",
        "M18 28h28v3H18Z M42 38h4v4h-4Z",
    ),
    "org.gnome.font-viewer": (
        "#765a92",
        "M14 44l10-28 10 28 M18 34h12 M39 30q12-6 10 6v8",
        "M48 35q-12-1-11 6 1 7 11 1v-3q-7 4-7 1t7-2Z",
    ),
    "org.gnome.Usage": (
        "#167b77",
        "M15 46V16 M15 46h36 M22 40V29 M32 40V20 M42 40V25",
        "M20 16h4v6h-4Z M40 13h4v6h-4Z",
    ),
    "org.gnome.Decibels": (
        "#865291",
        "M13 30v3 M20 24v14 M27 15v32 M34 21v20 M41 26v10",
        "M46 19h5v24h-5Z",
    ),
    "org.gnome.Yelp": (
        "#216a98",
        "M32 14a17 17 0 1 1 0 34 17 17 0 1 1 0-34 M26 26a6 6 0 1 1 9 5l-3 2v2",
        "M29 39h6v5h-6Z",
    ),
    "org.gnome.Todo": (
        "#20765e",
        "M16 18h32v29H16Z M23 33l6 6 12-13",
        "M25 13h14v9H25Z",
    ),
    "org.gnome.Solanum": (
        "#a34f42",
        "M32 20a14 14 0 1 1 0 28 14 14 0 1 1 0-28 M32 20v-6 M26 14h12 M44 22l4-4",
        "M32 24a10 10 0 0 1 10 10H32Z",
    ),
}


MIMES = PLACES.parent / "mimetypes"
PAGE = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<path fill="#edf6fa" stroke="#516878" stroke-width="2" d="M16 4h21l15 15v36q0 5-5 5H16q-5 0-5-5V9q0-5 5-5Z"/>
<path fill="#a5c5d5" d="M36 5v10q0 5 5 5h10Z"/>
<rect x="6" y="25" width="48" height="28" rx="5" fill="{c}"/>
<path d="{glyph}" fill="none" stroke="#ffffff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
DOCUMENTS = [
    (
        "application-pdf",
        "#ad3856",
        "M14 46V32h4a4 4 0 0 1 0 8h-4 M27 32v14h2q6 0 6-7t-6-7Z M41 46V32h7 M41 39h5",
    ),
    (
        "application-zip application-x-tar application-gzip application-x-7z-compressed application-x-xz application-x-bzip2",
        "#89552a",
        "M26 29h4 M30 33h4 M26 37h4 M27 41h6l1 7h-8Z",
    ),
    (
        "application-json application-xml text-xml text-javascript text-x-python text-css text-x-shellscript text-x-csrc text-x-c++src",
        "#136778",
        "M21 33l-7 6 7 6 M39 33l7 6-7 6 M33 31l-6 16",
    ),
    ("text-markdown", "#375985", "M14 45V33l7 8 7-8v12 M40 33v12 M35 40l5 5 5-5"),
    (
        "text-csv text-tab-separated-values",
        "#137666",
        "M17 32h26v14H17Z M17 38h26 M26 32v14 M35 32v14",
    ),
    (
        "text-plain text-x-generic",
        "#48687f",
        "M17 32h25 M17 39h25 M17 46h16",
    ),
    (
        "image-png image-jpeg image-webp image-svg+xml image-gif image-x-generic",
        "#755395",
        "M15 47l10-13 9 10 5-6 7 9Z M36 32h1",
    ),
    (
        "audio-mpeg audio-flac audio-ogg audio-x-generic",
        "#65509b",
        "M16 36v6 M23 32v14 M30 30v18 M37 34v10 M44 36v6",
    ),
    (
        "video-mp4 video-webm video-x-matroska video-x-generic",
        "#9c405c",
        "M22 31v16l17-8Z",
    ),
    (
        "text-html text-x-rust text-x-java application-x-php application-x-ruby",
        "#22567c",
        "M20 33l-6 6 6 6 M40 33l6 6-6 6 M33 32l-6 14",
    ),
    (
        "application-vnd.oasis.opendocument.text application-msword application-vnd.openxmlformats-officedocument.wordprocessingml.document",
        "#2b5b95",
        "M17 33h26 M17 39h16 M17 45h20",
    ),
    (
        "application-vnd.oasis.opendocument.spreadsheet application-vnd.ms-excel application-vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "#17725f",
        "M17 32h26v14H17Z M17 38h26 M24 32v14 M33 32v14",
    ),
    (
        "application-vnd.oasis.opendocument.presentation application-vnd.ms-powerpoint application-vnd.openxmlformats-officedocument.presentationml.presentation",
        "#9d512d",
        "M17 31h26v12H17Z M30 43v5 M23 48h14",
    ),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate the managed SVG files"
    )
    args = parser.parse_args()
    theme = PLACES.parent.parent
    if (
        "Inherits=Adwaita,hicolor"
        not in (theme / "index.theme").read_text().splitlines()
    ):
        raise SystemExit("Missing Adwaita and hicolor fallbacks")
    expected = {}
    for names, color, path in DESIGNS:
        data = (HEADER + TEMPLATE.format(c=color, glyph=path)).encode()
        for name in names.split():
            expected[PLACES / (name + ".svg")] = data
    for name, (color, line, mark) in LAUNCHERS.items():
        expected[APPS / (name + ".svg")] = (
            HEADER + TILE.format(c=color, line=line, mark=mark)
        ).encode()
    for names, color, path in DOCUMENTS:
        for name in names.split():
            expected[MIMES / (name + ".svg")] = (
                HEADER + PAGE.format(c=color, glyph=path)
            ).encode()
    if len(expected) != 115 or len(set(expected.values())) != 70:
        raise SystemExit("Unexpected number of icon names or distinct designs")
    if args.write:
        MIMES.mkdir(parents=True, exist_ok=True)
        APPS.mkdir(parents=True, exist_ok=True)
        PLACES.mkdir(parents=True, exist_ok=True)
        for file, data in expected.items():
            file.write_bytes(data)
    changed = set(PLACES.parent.rglob("*.svg")) - expected.keys()
    for file, data in expected.items():
        if not file.is_file() or file.read_bytes() != data:
            changed.add(file)
    if changed:
        raise SystemExit(
            "Unexpected or changed icons — "
            + ", ".join(sorted(f.name for f in changed))
        )
    print(
        f"Verified {len(expected)} SVG files from {len(DESIGNS) + len(LAUNCHERS) + len(DOCUMENTS)} designs."
    )


if __name__ == "__main__":
    main()
