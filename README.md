# Imagine Desktop

Imagine is a native Qt desktop UI fork of qBittorrent 5.3.1. This repository carries the UI changes as a patch against upstream so the stock client source and Imagine's changes are easy to compare.

- **Navigation** uses qBittorrent’s live status, category, tag, and tracker filters.
- **Priority transfer** shows the active download with the highest queue priority, including progress, transfer rates, and ETA. **Details** opens it in the inspector. **Show in queue** restores its row for standard torrent actions.
- **Transfer queue** starts with Name, Progress, and Size on a fresh profile. The native column menu can show additional fields.
- **Torrent details** sits to the right of the queue. The selected torrent’s piece map remains above the native General, Trackers, Peers, HTTP Sources, Files, and Speed pages. Those pages keep the original tracker, peer, and file-selection controls.

The application embeds Imagine’s QSS and palette and uses them by default. The layout lives in the desktop source and requires the Imagine build.

## Build

Install Python 3, Git, CMake and the [qBittorrent build prerequisites](https://github.com/qbittorrent/qBittorrent/wiki/Compilation). On Windows, use an x64 Visual Studio developer shell with Qt 6 and the dependencies available to CMake.

```sh
python prepare-source.py qBittorrent
cmake -S qBittorrent -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
```

The Windows workflow packages the Qt runtime next to the executable. The package uses qBittorrent’s portable profile directory, separate from an existing installation. Close stock qBittorrent before launching Imagine if the two clients would use the same ports.

## Source and license

The patch applies to qBittorrent `release-5.3.1` at `a9c7d3a041c82b86d54e11a80f9ad481a1d8756d`. Changes are scoped to the Qt desktop UI and its resources. qBittorrent’s licensing and OpenSSL exception are retained. See [COPYING](COPYING) and the upstream source notices.
