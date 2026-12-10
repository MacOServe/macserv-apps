# MacServ apps

App profiles for [MacServ](https://github.com/MacOServe/macserv), the Mac server admin app. Each profile describes a web app that runs in a container: its image, its port, where it keeps its data, what it needs from the Mac (PostgreSQL, Valkey) and its settings. MacServ does the rest: it downloads the image, makes the app's website (with HTTPS when there's a certificate), creates its database, starts it and keeps an eye on it.

<img src="images/apps.png" alt="MacServ's Apps window, with Check for New Apps and Import docker-compose.yml" width="820">

## Apps

Every app MacServ can install, in one list. **Community** apps come from this repository: MacServ downloads them with **Check for New Apps**. Apps that **come with MacServ** are built in. The five of those that run in containers come with MacServ as profiles, so they work without downloading anything, and their profiles are here too. When one here has a higher `version` than MacServ's copy, MacServ uses it (marked **Updated**), so fixes reach people without a new MacServ.

| App | What it is | Source | How it runs |
|---|---|---|---|
| AdGuard Home | Ad blocking for your whole network. | Comes with MacServ | On this Mac |
| [Audiobookshelf](profiles/audiobookshelf.yaml) | Audiobooks and podcasts, streamed to its phone apps and browsers. Can use folders you already have. | Community | Container |
| [Baïkal](profiles/baikal.yaml) | Calendars and contacts (CalDAV and CardDAV) for phones, Macs and Thunderbird, with a web page for accounts. | Community | Container |
| [BentoPDF](profiles/bentopdf.yaml) | PDF tools that run in the browser: merge, split, compress, convert, sign. | Community | Container |
| [Beszel](profiles/beszel.yaml) | Light server monitoring with history and alerts (servers run its agent). | Community | Container |
| [Calibre-Web](profiles/calibreweb.yaml) | Read, browse and download the books in your Calibre library. Uses your existing library folder. | Community | Container |
| [Docmost](profiles/docmost.yaml) | A wiki and documentation. | Comes with MacServ | Container |
| [Euro-Office Docs](profiles/eurooffice.yaml) | Document editing for Nextcloud and others: a European fork of ONLYOFFICE. | Community | Container |
| Forgejo | Git hosting. | Comes with MacServ | Homebrew service |
| [FreshRSS](profiles/freshrss.yaml) | A feed reader, with phone apps through its API. Uses PostgreSQL. | Community | Container |
| [Immich](profiles/immich.yaml) | Photos and videos from your phones. | Comes with MacServ | Container |
| Jellyfin | Films, TV and music streaming. | Comes with MacServ | Mac app |
| [Kanboard](profiles/kanboard.yaml) | Kanban boards for projects and to-do lists. Uses PostgreSQL. | Community | Container |
| MediaWiki | The wiki that runs Wikipedia. | Comes with MacServ | On this Mac's PHP and MariaDB |
| [Nextcloud](profiles/nextcloud.yaml) | Files, calendars and contacts. | Comes with MacServ | Container |
| [ONLYOFFICE Docs](profiles/onlyoffice.yaml) | Document editing for Nextcloud and others. | Community | Container |
| [OpenProject](profiles/openproject.yaml) | Project management: work packages, Gantt charts, boards and time tracking. Uses PostgreSQL. | Community | Container |
| [An Otter Wiki](profiles/otterwiki.yaml) | A simple Markdown wiki, with every page's history in Git. | Community | Container |
| [Paperless-ngx](profiles/paperless.yaml) | Scanned documents, searchable. | Comes with MacServ | Container |
| [qBittorrent](profiles/qbittorrent.yaml) | A BitTorrent client in the browser, saving to a folder you choose. Shows its first password after installing. | Community | Container |
| SFTPGo | File transfer: SFTP, FTP and the web. | Comes with MacServ | Homebrew service |
| [Termix](profiles/termix.yaml) | SSH terminals, file transfer and remote desktop in the browser. | Community | Container |
| [Uptime Kuma](profiles/uptimekuma.yaml) | Checks your websites and services are up, and tells you when they aren't. | Community | Container |
| [Vaultwarden](profiles/vaultwarden.yaml) | Passwords, with the Bitwarden apps. | Comes with MacServ | Container |
| WordPress | Websites and blogs. | Comes with MacServ | On this Mac's PHP and MariaDB |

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
