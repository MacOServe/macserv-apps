# MacServ apps

App profiles for [MacServ](https://github.com/MacOServe/macserv), the Mac server admin app. Each profile describes a web app that runs in a container: its image, its port, where it keeps its data, what it needs from the Mac (PostgreSQL, Valkey) and its settings. MacServ does the rest: it downloads the image, makes the app's website (with HTTPS when there's a certificate), creates its database, starts it and keeps an eye on it.

<img src="images/apps.png" alt="MacServ's Apps window, with Check for New Apps and Import docker-compose.yml" width="820">

## Apps

### Community apps (in this repository)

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
| [qBittorrent](profiles/qbittorrent.yaml) | A BitTorrent client in the browser, saving to a folder you choose. Shows its first password after installing. |
| [Termix](profiles/termix.yaml) | SSH terminals, file transfer and remote desktop in the browser. |

### Apps that come with MacServ

These are built in, so they don't need a profile from here (and a profile here can't replace them). The ones in containers are profiles too, in MacServ's [Profiles folder](https://github.com/MacOServe/macserv/tree/main/Profiles): good examples to copy.

| App | What it is | How it runs |
|---|---|---|
| WordPress | Websites and blogs. | On this Mac's PHP and MariaDB |
| MediaWiki | The wiki that runs Wikipedia. | On this Mac's PHP and MariaDB |
| [Nextcloud](https://github.com/MacOServe/macserv/blob/main/Profiles/nextcloud.yaml) | Files, calendars and contacts. | Container |
| [Vaultwarden](https://github.com/MacOServe/macserv/blob/main/Profiles/vaultwarden.yaml) | Passwords, with the Bitwarden apps. | Container |
| [Uptime Kuma](https://github.com/MacOServe/macserv/blob/main/Profiles/uptimekuma.yaml) | Checks your sites and services are up. | Container |
| [Paperless-ngx](https://github.com/MacOServe/macserv/blob/main/Profiles/paperless.yaml) | Scanned documents, searchable. | Container |
| [Docmost](https://github.com/MacOServe/macserv/blob/main/Profiles/docmost.yaml) | A wiki and documentation. | Container |
| [Immich](https://github.com/MacOServe/macserv/blob/main/Profiles/immich.yaml) | Photos and videos from your phones. | Container |
| [OpenProject](https://github.com/MacOServe/macserv/blob/main/Profiles/openproject.yaml) | Project management. | Container |
| [ONLYOFFICE Docs](https://github.com/MacOServe/macserv/blob/main/Profiles/onlyoffice.yaml) | Office editing for Nextcloud. | Container |
| Forgejo | Git hosting. | Homebrew service |
| SFTPGo | File transfer: SFTP, FTP and the web. | Homebrew service |
| AdGuard Home | Ad blocking for your whole network. | On this Mac |
| Jellyfin | Films, TV and music streaming. | Mac app |

## Using them

In MacServ, open **Apps** and click **Check for New Apps**. MacServ downloads this repository's `profiles` folder, checks each profile, and adds the apps to **Available**, marked **Community**.

<img src="images/install.png" alt="Installing an app: its address, and MacServ does the rest" width="420">

- Profiles are only descriptions: they can't run anything on your Mac. Each one is checked before it's used.
- A community profile never replaces an app MacServ comes with.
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
