# Adding an app

1. **Write the profile.** Start from MacServ's **Import docker-compose.yml…**, or copy [examples/miniflux.yaml](examples/miniflux.yaml). [FORMAT.md](FORMAT.md) has every setting.
2. **Test it in MacServ.** Put it in `~/Library/Application Support/MacServ/Profiles/` (or save it from the import window) and install the app from **Apps**. Check that it starts, that its first steps work, and that it comes back after **Manage › Restart** and **Update…**.
3. **Check it:** `python3 tools/check_profiles.py profiles/yourapp.yaml`.
4. **Send a pull request** adding `profiles/<id>.yaml` with `version: 1`, or changing one and adding 1 to its `version`. Say which MacServ version and Mac you tested on, and anything people should know.

## What makes a good profile

- **An official image** from the app's own project, with an arm64 build (Apple silicon). Prefer a major-version tag (`:2`) to `:latest` when the project offers one, so **Update** doesn't jump to a new major version by surprise.
- **Its data in volumes** (or `folders`, for files people want to see in the Finder, such as photos), so updating or reinstalling the app keeps it.
- **This Mac's PostgreSQL and Valkey** rather than its own database containers: list them in `needs` and use the `{{postgres.…}}` and `{{valkey.…}}` placeholders. MacServ creates the app's own database and user, and backs PostgreSQL up.
- **Random secrets** through `secrets` and `{{secret.NAME}}`, never fixed values.
- **First-run-only settings** (such as an administrator's password) in `setup_only`, so they aren't kept in the container afterwards.
- **A `ready` check**, if the app takes a while to set itself up on its first start.
- **Its public address**, if it needs one. Many apps refuse requests, or make broken links, when they arrive through a website at an address they weren't told about (errors such as "Origin invalid" or "CSRF verification failed"). Set the app's own setting for this (often called something like `APP_URL`, `BASE_URL` or `TRUSTED_ORIGINS`) to `{{site.url}}` or `{{site.domain}}`.
- **Only settings a profile has.** A profile can't give a container a different command, user, extra `/etc/hosts` entries, extra privileges or devices. Pick an image that works without them; the import window lists any it found in a compose file.
- **Clear `next_steps`:** what to do once it's installed, in a sentence or two.

The id must be new: not one of the apps MacServ comes with (Nextcloud, Vaultwarden, Uptime Kuma, Paperless-ngx, Docmost, OpenProject, ONLYOFFICE, Immich) or builds in (WordPress, MediaWiki, Forgejo, SFTPGo, AdGuard Home, Jellyfin).

Every pull request is checked automatically with the same rules MacServ uses.
