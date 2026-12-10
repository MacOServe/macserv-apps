# MacServ apps

App profiles for [MacServ](https://github.com/MacOServe/macserv), the Mac server admin app. Each profile describes a web app that runs in a container: its image, its port, where it keeps its data, what it needs from the Mac (PostgreSQL, Valkey) and its settings. MacServ does the rest: it downloads the image, makes the app's website (with HTTPS when there's a certificate), creates its database, starts it and keeps an eye on it.

<img src="images/apps.png" alt="MacServ's Apps window, with Check for New Apps and Import docker-compose.yml" width="820">

## Apps

### Community apps

| App | What it is |
|---|---|
| [Audiobookshelf](profiles/audiobookshelf.yaml) | Audiobooks and podcasts, streamed to its phone apps and browsers. Can use folders you already have. |
| [BentoPDF](profiles/bentopdf.yaml) | PDF tools that run in the browser: merge, split, compress, convert, sign. |
| [An Otter Wiki](profiles/otterwiki.yaml) | A simple Markdown wiki, with every page's history in Git. |
| [Beszel](profiles/beszel.yaml) | Light server monitoring with history and alerts (servers run its agent). |
| [Calibre-Web](profiles/calibreweb.yaml) | Read, browse and download the books in your Calibre library. Uses your existing library folder. |
| [Euro-Office Docs](profiles/eurooffice.yaml) | Document editing for Nextcloud and others: a European fork of ONLYOFFICE. |
| [FreshRSS](profiles/freshrss.yaml) | A feed reader, with phone apps through its API. Uses PostgreSQL. |
| [Kanboard](profiles/kanboard.yaml) | Kanban boards for projects and to-do lists. Uses PostgreSQL. |
| [ONLYOFFICE Docs](profiles/onlyoffice.yaml) | Document editing for Nextcloud and others. |
| [OpenProject](profiles/openproject.yaml) | Project management: work packages, Gantt charts, boards and time tracking. Uses PostgreSQL. |
| [qBittorrent](profiles/qbittorrent.yaml) | A BitTorrent client in the browser, saving to a folder you choose. Shows its first password after installing. |
| [Termix](profiles/termix.yaml) | SSH terminals, file transfer and remote desktop in the browser. |
| [Uptime Kuma](profiles/uptimekuma.yaml) | Checks your websites and services are up, and tells you when they aren't. |

### Apps that come with MacServ

These are built in. The five that run in containers come with MacServ as profiles, so they work without downloading anything, and their profiles are here too: when one here has a higher `version` than MacServ's copy, MacServ uses it (marked **Updated**), so fixes reach people without a new MacServ.

| App | What it is | How it runs |
|---|---|---|
| WordPress | Websites and blogs. | On this Mac's PHP and MariaDB |
| MediaWiki | The wiki that runs Wikipedia. | On this Mac's PHP and MariaDB |
| [Nextcloud](profiles/nextcloud.yaml) | Files, calendars and contacts. | Container |
| [Vaultwarden](profiles/vaultwarden.yaml) | Passwords, with the Bitwarden apps. | Container |
| [Paperless-ngx](profiles/paperless.yaml) | Scanned documents, searchable. | Container |
| [Docmost](profiles/docmost.yaml) | A wiki and documentation. | Container |
| [Immich](profiles/immich.yaml) | Photos and videos from your phones. | Container |
| Forgejo | Git hosting. | Homebrew service |
| SFTPGo | File transfer: SFTP, FTP and the web. | Homebrew service |
| AdGuard Home | Ad blocking for your whole network. | On this Mac |
| Jellyfin | Films, TV and music streaming. | Mac app |

## Using them

In MacServ, open **Apps** and click **Check for New Apps**. MacServ downloads this repository's `profiles` folder, checks each profile, and adds the apps to **Available**, marked **Community**.

<img src="images/install.png" alt="Installing an app: its address, and MacServ does the rest" width="420">

- Profiles are only descriptions: they can't run anything on your Mac. Each one is checked before it's used.
- A profile here replaces MacServ's own copy of an app only when its `version` is higher; MacServ's copy is the fallback.
- Your own profiles (made with **Import docker-compose.yml…**, or written by hand in `~/Library/Application Support/MacServ/Profiles`) win over both.

## Adding an app

Write a profile: [FORMAT.md](FORMAT.md) describes every setting, and [examples/miniflux.yaml](examples/miniflux.yaml) is one to copy. The quickest start is MacServ's **Import docker-compose.yml…** with the app's own compose file. It turns that into a profile for you to check and test. Then send a pull request: [CONTRIBUTING.md](CONTRIBUTING.md) explains how.

To check profiles on your own Mac:

```sh
pip3 install pyyaml jsonschema
python3 tools/check_profiles.py profiles/*.yaml
```

## Licence

The profiles and tools here are under the MIT licence ([LICENSE](LICENSE)). The apps they describe have their own licences.
