# Imagine

Imagine is a dark Qt stylesheet for the qBittorrent desktop client. It applies charcoal and obsidian surfaces, thin graphite dividers, and electric-blue highlights to the transfer list, navigation, detail tabs, progress bars, dialogs, and file checkboxes.

## Install

1. [Download Imagine.qbtheme](https://github.com/Gunlaus/Imagine-theme-qb/raw/main/Imagine.qbtheme) and save it somewhere permanent.
2. In qBittorrent, open **Tools → Options → Behavior → Interface**.
3. Enable **Use custom UI Theme** and select `Imagine.qbtheme`.
4. Restart qBittorrent. To switch back, disable the option and restart again.

The bundle uses the standard Qt resource format. Qt 6 desktop builds are the target. Appearance can vary with the client version, operating system, and Qt style.

## Desktop layout

The QSS theme styles qBittorrent’s existing widgets. The desktop client places General, Trackers, Peers, and Content in its built-in details area. Moving them to a permanent right dock or adding a dedicated priority-transfer banner requires a client UI change. [Imagine.html](Imagine.html) previews those layout ideas using simulated transfers.

For a compact native queue, right-click the column headers and keep **Name**, **Progress**, and **Size** visible. Restore columns from the same menu any time.

## Build from source

With the Qt 6 Resource Compiler on your path, run from the repository root:

```sh
rcc --binary --format-version 1 --no-compress theme/resources.qrc -o Imagine.qbtheme
```

Some Linux distributions install Qt 6’s `rcc` under `/usr/lib/qt6/libexec/`.

- `theme/stylesheet.qss` contains Qt widget styles.
- `theme/config.json` defines qBittorrent’s palette.
- `theme/resources.qrc` lists the resources loaded from the bundle.
