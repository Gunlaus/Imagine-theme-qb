# Imagine

Imagine is an interactive design prototype for a Windows-style qBittorrent desktop dashboard. Its three-column layout takes cues from the supplied reference, with a compact navigation rail, a featured transfer above a dense queue, and a docked inspector.

## Open the mockup

Download and extract the release source archive, then open `Imagine.html` in a modern browser. The prototype runs locally in a single file with no installation, dependencies, or network access.

## Explore the dashboard

- **Transfers** filters the secondary queue by Downloading, Seeding, Completed, or Active. Search narrows the current view by name.
- **Priority transfer** shows download and upload speeds, estimated time remaining, and progress. Pause and Resume update the demo speeds and transfer counts. Details opens its inspector.
- **Transfer queue** shows name, progress, and size. Click a row or focus its name and press Enter to inspect it.
- **Torrent details** shows a piece map, connected peers and seeds, complete tracker URLs, and a file tree with per-file checkboxes. File selections persist when switching between torrents during the session.

All transfer data is simulated and resets when the page reloads. Tracker URLs use reserved example domains. Imagine is a standalone design prototype and does not install as a `.qbtheme` or connect to a torrent engine.

## Design

Charcoal and obsidian surfaces, one-pixel dividers, and electric-blue selection states keep the high-density layout readable. On narrow windows the inspector stacks below the queue.
