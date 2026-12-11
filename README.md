# kylerobi's Jellyfin plugins

One Jellyfin plugin repository for all of kylerobi's plugins. Add this URL once and every plugin shows up in the catalog:

```
https://raw.githubusercontent.com/kylerobi/jellyfin-plugin-repo/main/manifest.json
```

In Jellyfin: **Dashboard → Plugins → Repositories → +**, name it `KyleRobi`, paste the URL, save. The plugins then appear under **Catalog**.

| Plugin | Jellyfin |
| --- | --- |
| Enhanced Session Cleaner | 12 |
| Missing Primary Images | 10.11, 12 |
| Wizarr Invites | 12 |
| KefinTweaks Local | 12 |
| Custom Tabs | 12 (10.x: use the original author's repository) |

Each plugin's own repository URL still works, so existing installs don't need to change anything. Don't add both this catalog and a plugin's own URL, or Jellyfin lists that plugin twice.

## Beta plugins

New and untested plugins go in a separate beta repository first. To try them, add a second repository:

```
https://raw.githubusercontent.com/kylerobi/jellyfin-plugin-repo/main/manifest-beta.json
```

Name it `KyleRobi Beta`. A beta plugin can change or break between versions. It also offers beta versions of some production plugins (currently Wizarr Invites); with both repositories added, Jellyfin offers whichever version is newer. Once it's ready, it moves to the main repository above and drops out of the beta one, so keep both added and it carries on updating with no change on your side.

## How it stays up to date

`.github/workflows/update-catalog.yml` runs every hour (and whenever `plugins.txt` changes). It reads every manifest URL in `plugins.txt` and `plugins-beta.txt`, merges them into `manifest.json` and `manifest-beta.json`, and commits it if anything changed.

- **New plugin:** add its `manifest.json` raw URL to `plugins-beta.txt`.
- **Plugin is ready:** move its line from `plugins-beta.txt` to `plugins.txt`. A plugin should be in only one list; the workflow warns if it's in both.
- **New release of a plugin:** nothing to do. The plugin's own release job updates its manifest and this catalog picks it up within the hour. To pick it up straight away, run the workflow from the Actions tab.
- **Catalog images:** each plugin's picture is in `images/` (1280×720 PNG), listed by GUID in `images.json`. The catalog sets the plugin's `imageUrl` to it, so plugin repos don't need their own. For a new plugin, add its PNG and a line in `images.json`.
- **Checksums:** each new version's zip is downloaded and its MD5 checked against the manifest. A version that doesn't match is left out and the run fails, so GitHub emails you.
- **Outages:** if a plugin's manifest can't be fetched, its last good copy in `cache/` is used, so plugins never disappear from the catalog by accident.

The repository must be **public**: Jellyfin reads `manifest.json` without signing in.

To test locally: `python3 scripts/build_catalog.py plugins.txt manifest.json` (or `plugins-beta.txt manifest-beta.json`) (exit code 1 means a warning was printed).
