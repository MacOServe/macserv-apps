# App profile format (schema 1)

A profile is a YAML file. MacServ checks every profile before it uses it; [schema/profile.schema.json](schema/profile.schema.json) has the same rules as a JSON Schema, for editors.

```yaml
schema: 1                        # always 1 for now
id: miniflux                     # 2–31 lower-case letters, numbers and dashes, starting with a letter
name: Miniflux                   # up to 60 characters
summary: "A simple feed reader." # one line, up to 300 characters
symbol: newspaper                # an SF Symbol name (optional; default shippingbox)
address_prompt: news.example.com # the example address the installer shows (optional)
needs_https: false               # true if the app only works over HTTPS (optional)
fields: [admin_user, admin_password]   # what the installer asks for (optional)
next_steps: "Log in with …"      # shown when it's installed (optional, up to 2000 characters)
health_path: /healthcheck        # a page that answers when it's working (optional; default /)
container:
  image: docker.io/miniflux/miniflux:latest
  port: 8080
  …
```

## Top level

| Key | | |
|---|---|---|
| `schema` | required | `1`. |
| `id` | required | The app's id. Also its file name in `profiles/` (`miniflux.yaml`). |
| `version` | required here | `1` for a new profile; add 1 with every change. MacServ comes with its own copies of some apps' profiles (Docmost, Immich, Nextcloud, Paperless-ngx, Vaultwarden), which are also here: MacServ uses the copy here when its version is higher than the one it came with, so fixes reach people without a new MacServ. Needs MacServ 0.9.0 beta 6 or later. |
| `name`, `summary` | required | Shown in **Apps**. |
| `symbol` | optional | An [SF Symbol](https://developer.apple.com/sf-symbols/) name for its card. |
| `address_prompt` | optional | The example address in the installer (default `<id>.example.com`). |
| `needs_https` | optional | `true` if it refuses to work without HTTPS. |
| `fields` | optional | Any of `admin_user`, `admin_email`, `admin_password`: the installer asks for them, and they're the `{{admin.…}}` placeholders. |
| `next_steps` | optional | What to do once it's installed. |
| `health_path` | optional | A path on the app that answers when it's healthy; used for its status light. |
| `container` | required | How to run it (below). |

## `container`

| Key | | |
|---|---|---|
| `image` | required | The image, with its registry: `docker.io/library/nginx:1`, `ghcr.io/owner/app:v2`, or pinned with `@sha256:…`. It needs an arm64 build. |
| `port` | required | The port the app listens on inside the container. MacServ publishes it on 127.0.0.1 only, and the app's website passes requests to it. |
| `memory_mb` | optional | 256 to 16384 (default 1024). |
| `cpus` | optional | 1 to 16 (default 2). |
| `volumes` | optional | Container volumes: `{ name: data, path: /app/data }`. The volume is named after the app (`miniflux-data`) and kept when the app is removed, so installing it again picks it up. |
| `folders` | optional | Folders on the Mac, under `/Users/Shared/Apps/<address>`: `{ name: uploads, path: /app/uploads }`. `name: ""` is that folder itself. For files people want in the Finder; kept when the app is removed. |
| `folders[].choose` | optional | Lets the person installing it use a folder they already have, such as their library of books: `{ name: books, path: /books, choose: Books }`. The installer shows the label with a **Choose…** button; if they don't choose one, MacServ makes the folder as usual. A chosen folder must be in a home folder, in `/Users/Shared` or on another disk, and MacServ never deletes it. Needs MacServ 0.9.0 beta 6 or later (older versions make the folder instead). |
| `folders[].read_only` | optional | With `choose`: the app can read the chosen folder but not change it. |
| `needs` | optional | `postgresql` and/or `valkey`. MacServ turns them on, lets containers reach them, and gives the app its own database (and Valkey database number). |
| `postgres_extensions` | optional | Extensions to create in its database, such as `[vector, pg_trgm]`. Needs `postgresql`. |
| `postgres_extension_formula` | optional | `pgvector`: install Homebrew's pgvector first. |
| `secrets` | optional | Names of random values MacServ makes when it installs the app, for `{{secret.NAME}}`: `[app_key, jwt]`. |
| `shown_secret` | optional | One of `secrets` to show once after installing (for example, a key another app needs). |
| `setup_only` | optional | Environment variables only for the first start. Once the app is ready, MacServ recreates the container without them. |
| `ready` | optional | `{ path: /status, contains: "installed", seconds: 600 }`. MacServ waits until the page contains the text (up to `seconds`, 10–3600, default 300) before it finishes. |
| `after_start` | optional | A step built into MacServ, run after the first start. Only `immich` exists, and only Immich's profile may use it. |
| `log_value` | optional | `{ label: Temporary password, pattern: "temporary password[^:]*: (\\S+)", seconds: 60 }`: after the first start, MacServ looks in the app's log for the pattern (a regular expression; its first group is the value) for up to `seconds` (5–600, default 60) and shows the value once, labelled. For apps that make up a first password and only print it. Needs MacServ 0.9.0 beta 6 or later. |
| `environment` | optional | The container's environment. Values can use placeholders (below). One line each. |

## Placeholders

Filled in when the app is installed:

| Placeholder | Example |
|---|---|
| `{{site.url}}` | `https://news.example.com` |
| `{{site.domain}}` | `news.example.com` |
| `{{site.scheme}}` | `https` or `http` |
| `{{site.https}}` | `true` or `false` |
| `{{admin.user}}` `{{admin.email}}` `{{admin.password}}` | What was entered in the installer (list them in `fields`). |
| `{{postgres.url}}` | `postgresql://app_miniflux:…@192.168.64.1:5432/app_miniflux` |
| `{{postgres.host}}` `{{postgres.port}}` `{{postgres.database}}` `{{postgres.user}}` `{{postgres.password}}` | The parts of it. The database and user have the same name. |
| `{{valkey.url}}` | `redis://:…@192.168.64.1:6379/3` |
| `{{valkey.host}}` `{{valkey.port}}` `{{valkey.password}}` `{{valkey.database}}` | The parts of it. Each app gets its own database number (1–15). |
| `{{secret.NAME}}` | A random value, for each name in `secrets`. |
| `{{mac.host}}` | This Mac, as containers see it (to trust as a proxy). |
| `{{mac.timezone}}` | `Europe/London` |

A value that uses `{{postgres.…}}` needs `postgresql` in `needs`; `{{valkey.…}}` needs `valkey`; `{{admin.…}}` needs the matching `fields` entry.

## What a profile can't do

Profiles are declarative. There's no way to run commands on the Mac, mount folders of the Mac other than the app's own and ones the person installing it chooses, open ports to the network, or run more than one container. An app that needs those may need support built into MacServ: open an issue in the [MacServ repository](https://github.com/MacOServe/macserv).
