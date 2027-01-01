# KyleRobi Jellyfin plugins

One Jellyfin plugin repository for all of these plugins. Add this URL once and every plugin shows up in the catalog:

```
https://raw.githubusercontent.com/kylerobi/jellyfin-plugin-repo/main/manifest.json
```

In Jellyfin: **Dashboard → Plugins → Repositories → +**, name it `KyleRobi`, paste the URL, save. The plugins then appear under **Catalog**.

## Plugins

| Plugin | What it does | Jellyfin | Catalog |
| --- | --- | --- | --- |
| [Agent Access](https://github.com/kylerobi/jellyfin-plugin-agent-access) | Gives AI assistants and scripts a limited, revocable token: reads are scoped and secrets hidden, and every change waits for an administrator to approve it in the Dashboard. | 12 | Main |
| [Account Requests](https://github.com/kylerobi/jellyfin-plugin-account-requests) | Adds a "Request an account" link to the sign-in page. You approve or deny each request in the Dashboard, and new accounts get your chosen libraries and permissions, with optional emails, a Seerr account and a welcome guide. | 12 | Main |
| [Custom Menu Links](https://github.com/kylerobi/jellyfin-plugin-custom-menu-links) | Now part of Tabs and Menus. Install that instead: it brings your links over and uninstalls this plugin. | 12 | Replaced |
| [Jellyfin App Guide](https://github.com/kylerobi/jellyfin-plugin-app-guide) | Gives your users a public `/guide` page: they pick their phone, TV or computer and follow short steps to install a recommended app, sign in, or add your server to their home screen. | 12 | Main |
| [Email Hub](https://github.com/kylerobi/jellyfin-plugin-email-hub) | Emails people when something they requested in Seerr is ready to watch. You can also turn on emails for declined requests, and for replies to an issue they reported or when it's resolved or opened again. Gives your other plugins one shared way to send email. By default only Jellyfin plugins can send through it. As options, you can also allow apps and scripts on the same server (localhost), or further, devices on your home network (LAN). | 12 | Main |
| [Keep Watch History](https://github.com/kylerobi/jellyfin-plugin-keep-watch-history) | Keeps every user's watch history and the original date added when a movie or episode file is replaced, for example by Radarr or Sonarr, so it doesn't come back as unwatched or as recently added. | 12 | Main |
| [KefinTweaks Local](https://github.com/kylerobi/jellyfin-plugin-kefintweaks-local) | Downloads KefinTweaks releases and serves them from your own server, updating them from a scheduled task. Shows the home sections together, with Continue Watching and Next Up first, also for the rows of Home Screen Sections. | 12 | Main |
| [Live Subtitles](https://github.com/kylerobi/jellyfin-plugin-live-subtitles) | Makes subtitles from the sound while someone watches Live TV, a movie or a show, for when there are none. People turn them on in the video player's subtitle menu, in the web client and in TV apps. They are translated when someone prefers another language. Those of movies and shows are kept for the next time. Runs on your own server, on the graphics card or the processor. | 12 | Main |
| [Missing Image Fetcher](https://github.com/kylerobi/Jellyfin-MissingImageFetcher) | Finds items with a missing poster, cover or thumbnail and asks your image providers to fetch one. Previously called Missing Primary Images. | 10.11, 12 | Main |
| [Network Pages](https://github.com/kylerobi/jellyfin-plugin-network-pages) | Gives each TV network and streaming platform its own page, opened from the left menu or a tab in the header: what's featured, new and popular there, categories, and your own titles from it. Each section opens a page with filters. Missing titles can be requested through Seerr on the page. Takes the place of the network rows of KefinTweaks and Jellyfin Enhanced on the home screen, and can be a section of Home Screen Sections. | 12 | Main |
| [Password Reset](https://github.com/kylerobi/jellyfin-plugin-password-reset) | Replaces "Forgot password" with a single-use reset link sent by email. The new password has to follow the rules you set. | 12 | Main |
| [Restart When Idle](https://github.com/kylerobi/jellyfin-plugin-restart-when-idle) | Makes Jellyfin's Restart button wait until nobody is streaming, with the option to restart anyway or at a set time, and installs plugin updates first so one restart covers them. You choose how long nobody must have been streaming. During a restart the website says so and refreshes once it's back, and converted videos in a browser carry on by themselves. | 12 | Main |
| [Seerr Quota](https://github.com/kylerobi/jellyfin-plugin-seerr-quota) | Shows each person how many Seerr requests they have left and when they get more, on their profile page and Search, and in Jellyfin Enhanced, KefinTweaks and Network Pages. | 12 | Main |
| [Seerr Request Rules](https://github.com/kylerobi/jellyfin-plugin-seerr-request-rules) | Keeps show requests in Seerr to one season at a time: cuts requests for a whole show down to the first season, declines a later season until enough of the earlier one is watched, and can request the next season by itself. Starts in a preview that changes nothing. | 12 | Main |
| [Session Manager](https://github.com/kylerobi/jellyfin-plugin-session-manager) | Signs out devices that haven't been used for a while, with separate limits for browsers, TVs and other apps. Shows active sessions in the Dashboard and can stop videos that stay paused too long. | 12 | Main |
| [Subtitle Fixer](https://github.com/kylerobi/jellyfin-plugin-subtitle-fixer) | Moves subtitles that are too early or too late to the right time: pick an episode, season, show or everything, and it listens to a little of the audio and shifts each file. Can check new videos by itself. Finds subtitles that belong to another episode and can move them there. Works across languages, with undo, matching by hand and a preview that shows what is said next to the subtitles. Previously called Subtitle Timing Fix. | 12 | Main |
| [Tabs and Menus](https://github.com/kylerobi/jellyfin-plugin-tabs-and-menus) | Adds your own tabs and menu links to the web client, and lets you arrange its tabs, header icons, left menu and user menu: order, names, icons, and sections that fold or sit inside other sections. Also gathers this catalog's plugins under one item in the Dashboard's menu. Previously called Custom Tabs. | 12 (10.x: use the original, [Custom Tabs by IAmParadox27](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs)) | Main |
| [Task Guard](https://github.com/kylerobi/jellyfin-plugin-task-guard) | Makes heavy background work wait while someone is watching a video: trickplay and chapter images, media segment scans, Intro Skipper's analysis, Live TV refreshes and, if you like, library scans. Also stops a task that keeps crashing Jellyfin, and can start tasks again that a restart interrupted. | 12 | Main |
| [Website Streams](https://github.com/kylerobi/jellyfin-plugin-website-streams) | Adds a channel with videos and live streams from websites that offer them through an official API or feed: the Internet Archive, NASA, NOAA, Blender, any PeerTube website, any site with a video RSS or Atom feed, and IPTV playlists (M3U). People can browse, search and play them in their usual app. An optional page lists live Twitch channels and plays them in Twitch's own player. | 12 | Main |
| [Wizarr Invites](https://github.com/kylerobi/jellyfin-plugin-wizarr) | Lets you invite people with a link from the Dashboard. They create their own account through Wizarr's sign-up pages at `/invite` on your Jellyfin address, while Wizarr itself stays off the internet. | 12 | Main |

Each plugin's own repository URL still works, so existing installs don't need to change anything. Don't add both this catalog and a plugin's own URL, or Jellyfin lists that plugin twice.

## What each plugin needs

Every plugin needs the Jellyfin version shown in the table above. Most of them are meant to run together with **Tabs and Menus** and offer to install it, but work without it too. Beyond that:

| Plugin | Also needed | Optional |
| --- | --- | --- |
| Account Requests | Nothing else to install. | An SMTP mail server for approval and denial emails, a [Seerr](https://github.com/seerr-team/seerr) server to create accounts there, and a Cloudflare Turnstile key for spam protection. |
| Custom Menu Links | Nothing else. | |
| Jellyfin App Guide | Nothing else to install. | Tabs and Menus, Account Requests or Wizarr Invites, to link to the guide from the sidebar menu, account emails and invites. |
| Email Hub | An SMTP mail server (port 587 with STARTTLS), and a [Seerr](https://github.com/seerr-team/seerr) server for the emails about requests and issues. | Password Reset, Account Requests or Seerr, to use the email addresses they hold. |
| Keep Watch History | Nothing else. | |
| KefinTweaks Local | [KefinTweaks](https://github.com/ranaldsgift/KefinTweaks), which this plugin downloads and sets up for you, so there's nothing to install by hand. [JavaScript Injector](#recommended-plugins), which loads KefinTweaks into the web client. If it's missing, the plugin's page installs it with one button. | [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections): its Continue Watching, Next Up and My Media rows load right away with the items from last time. |
| Live Subtitles | Jellyfin on Linux (including Docker). Translating needs a processor with AVX2 (or ARM64) and about 2 GB of free memory. | A graphics card, to serve more people at once. Subtitle Fixer, to share its speech model and to tell which subtitles are synced. Tabs and Menus. |
| Missing Image Fetcher | Nothing else. It uses the image providers already enabled in your libraries. | Tabs and Menus. |
| Network Pages | Nothing else to install. Without the optional services, the pages show your library only. | A [Seerr](https://github.com/seerr-team/seerr) server, for requests, logos and lists of titles. A free [Streaming Availability](https://developers.movieofthenight.com/) key, for what each platform added. Tabs and Menus 2.3.0 or newer, to arrange the left menu and for the tab in the header (or Custom Tabs). KefinTweaks, Jellyfin Enhanced or [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections), for the row on the home screen. |
| Password Reset | An SMTP mail server (port 587 with STARTTLS) to send reset links, and an email address for each user. | A Seerr server, to find users' email addresses. |
| Restart When Idle | Nothing else. | Tabs and Menus. HTTPS, for the page people see when they open the site during a restart. |
| Seerr Quota | A [Seerr](https://github.com/seerr-team/seerr) server that Jellyfin can reach, and its API key. | Jellyfin Enhanced (Recommendations, Requests and Calendar), KefinTweaks (Discover), Network Pages (each network's page), or Account Requests, Password Reset, Email Hub or Jellyfin Enhanced to take the Seerr details from. |
| Seerr Request Rules | A [Seerr](https://github.com/seerr-team/seerr) server that Jellyfin can reach, and its API key. | Seerr Quota, Account Requests, Password Reset, Email Hub or Jellyfin Enhanced, to take the Seerr details from. Tabs and Menus. |
| Session Manager | Nothing else. | |
| Subtitle Fixer | Jellyfin on Linux (including Docker), allowed to write in the folder where the subtitles are. | Jellyfin Enhanced with Seerr, to offer the fix in its report window. A graphics card, to recognize words faster. |
| Tabs and Menus | Nothing else. | [File Transformation](#recommended-plugins) (v2.2.1.0 or newer), used when it's installed. |
| Task Guard | Nothing else. | [Intro Skipper](https://github.com/intro-skipper/intro-skipper), whose analysis can wait too. |
| Website Streams | Nothing else to install. The server needs internet access to the websites you add. | A free Twitch developer key and an `https://` address, for the Twitch page. An HTTP or SOCKS proxy, for IPTV playlists. Tabs and Menus. |
| Wizarr Invites | A running [Wizarr](https://github.com/wizarrrr/wizarr) server that Jellyfin can reach, for example on the same Docker network. | Jellyfin App Guide, to show its guide after someone joins. A separate public address for invites. If you use a reverse proxy, it must pass the original `Host` header to Jellyfin. |
| Agent Access | Nothing else. | |

The recommended plugins have their own requirements: Media Bar needs File Transformation, and Home Screen Sections needs File Transformation and Plugin Pages. Collection Sections is an extension for Home Screen Sections. See each plugin's page for details.

## Recommended plugins

Other people's plugins that work well alongside these. They are published in their own repositories, so add each repository URL in **Dashboard → Plugins → Repositories → +** (a single URL can list several plugins).

| Plugin | What it does | Jellyfin | Repository to add |
| --- | --- | --- | --- |
| [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector) | Injects custom JavaScript into the web client. [KefinTweaks](https://github.com/ranaldsgift/KefinTweaks) needs it. | 12 | `https://raw.githubusercontent.com/n00bcodr/Jellyfin-JavaScript-Injector/main/manifest.json` |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Adds keyboard shortcuts, subtitle styling, Seerr integration and other web client improvements. | 12 | `https://raw.githubusercontent.com/n00bcodr/Jellyfin-Enhanced/main/manifest.json` (same list as JavaScript Injector) |
| [Plugin Update Notifier](https://github.com/mihaif7/jellyfin-plugin-update-notifier) | Tells administrators when plugins have been updated and the server needs a restart. | 12 | `https://raw.githubusercontent.com/mihaif7/jellyfin-plugin-update-notifier/main/manifest.json` |
| [File Transformation](https://github.com/IAmParadox27/jellyfin-plugin-file-transformation) | Lets plugins change what the web client serves without editing its files. [Tabs and Menus](https://github.com/kylerobi/jellyfin-plugin-tabs-and-menus) uses it when it's there. | 12 | `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | Adds a featured-content bar to the top of the home page. Needs File Transformation. | 12 | `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` (same list as File Transformation) |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Replaces the web client's home screen with a more dynamic one made of configurable sections. | 12 | `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` (same list as File Transformation) |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Extension for Home Screen Sections that shows the contents of collections as home screen sections. | 12 | `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` (same list as File Transformation) |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Lets plugins add pages that follow the server's theme. Home Screen Sections uses it. | 12 | `https://www.iamparadox.dev/jellyfin/plugins/manifest.json` (same list as File Transformation) |
| [Now and Next](https://github.com/tescophil/jellyfin-plugin-nownext) | Adds a now and next channel-surfing overlay to the web client's Live TV player, and lets you type channel numbers directly. | 12 | `https://raw.githubusercontent.com/tescophil/jellyfin-plugin-nownext/main/manifest.json` |
| [Pluto TV](https://github.com/tescophil/jellyfin-plugin-plutotv) | Adds Pluto TV's free live channels and guide to Live TV with no configuration. Leaves out channels other plugins already provide. | 12 | `https://raw.githubusercontent.com/tescophil/jellyfin-plugin-plutotv/main/manifest.json` |
| [Plex TV](https://github.com/tescophil/jellyfin-plugin-plextv) | Adds Plex's free live channels and guide to Live TV with no configuration. Leaves out channels other plugins already provide. | 12 | `https://raw.githubusercontent.com/tescophil/jellyfin-plugin-plextv/main/manifest.json` |
| [BBC TV](https://github.com/tescophil/jellyfin-plugin-bbc-livetv) | Adds the BBC's live channels and iPlayer guide to Live TV. The server needs a UK internet connection. | 12 | `https://raw.githubusercontent.com/tescophil/jellyfin-plugin-bbc-livetv/main/manifest.json` |

[KefinTweaks](https://github.com/ranaldsgift/KefinTweaks) itself is a script rather than a plugin; [KefinTweaks Local](https://github.com/kylerobi/jellyfin-plugin-kefintweaks-local) above hosts and updates it from your own server.

## Beta plugins

New and untested plugins go in a separate beta repository first. To try them, add a second repository:

```
https://raw.githubusercontent.com/kylerobi/jellyfin-plugin-repo/main/manifest-beta.json
```

Name it `KyleRobi Beta`. A beta plugin can change or break between versions. It also offers beta versions of some production plugins (currently Account Requests, Agent Access, Email Hub, Jellyfin App Guide, KefinTweaks Local, Keep Watch History, Live Subtitles, Network Pages, Password Reset, Restart When Idle, Seerr Quota, Seerr Request Rules, Session Manager, Subtitle Fixer, Tabs and Menus, Task Guard and Wizarr Invites); with both repositories added, Jellyfin offers whichever version is newer. Once it's ready, it moves to the main repository above and drops out of the beta one, so keep both added and it carries on updating with no change on your side.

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
