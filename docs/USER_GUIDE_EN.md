# mPASTE user guide

Version 1.0.5 · macOS 14 or later · DESKTOP MAC TOOLKIT

mPASTE is a menu bar app. When you press ⌘V, it pastes the text without its formatting.

## Installation and permission

1. Download `mPASTE.zip` from the [releases page](https://github.com/starbudweiser/mPASTE/releases), unzip it and move the app to Applications.
2. Open mPASTE and give it permission to control the Mac (see below).

Without this permission, mPASTE cannot see ⌘V and changes nothing.

### Allow control of the Mac

On macOS 27.3 or later, a small panel shows the steps. Click "Open System Settings": the "System & App Protection Override" pane opens and the panel stays beside it.

1. Click +, then mPASTE under "Recently Requested".
2. Choose "Override System Protections". "Choose Apps" is not enough: mPASTE would not see ⌘V.
3. Accept each red warning, then click "Allow System & App Protection Override".
4. Enter your password if macOS asks for it.

Before macOS 27.3, turn mPASTE on in System Settings ▸ Privacy & Security ▸ Accessibility. A permission given before updating to macOS 27.3 stays valid.

## Window and menu

![The Overview page with sample text](img/apercu-en.png)

The header shows the status, the number of pastes cleaned and the pause button. The Overview page shows the last paste before and after cleaning (first 400 characters) and the rules.

The menu bar icon is a “T” in a frame. Its menu shows the status and the start of the last pasted text, then Pause or Resume, Open mPASTE…, About and Quit.

## What happens when you paste

mPASTE puts a cleaned plain-text copy on the clipboard for a moment, lets the app paste it, then restores the original content, formatting included. If you copy something else meanwhile, it overwrites nothing. An image with no text is pasted unchanged. Pasting from the Edit menu or by right-click is left as is.

No clipboard content is written to disk. The last paste stays in memory until you quit the app. There is no history.

## Rules

| Rule | Effect |
|---|---|
| Always paste as plain text | Main switch. When off, mPASTE leaves ⌘V alone and the other rules no longer apply. |
| Remove link tracking | Removes `utm_*`, `fbclid`, `gclid`, `msclkid`, `mc_eid`, `igshid` and others. The rest of the address is kept. |
| Remove extra spaces | Removes spaces at the end of lines and around the text, keeps at most one blank line. |
| Straight quotes | Turns `“ ” ‘ ’` into `"` and `'`. Off at first. |

Non-breaking spaces become ordinary spaces. The « » quotes are not changed.

## Excluded apps

![The excluded apps list](img/applis-en.png)

Pages, Keynote and Numbers keep formatting at first. “+ Add an app” adds one. Clicking the Excluded or Active tag switches it, and “Remove” deletes the row.

## Shortcuts

| Keys | Effect |
|---|---|
| ⌘V | Cleaned paste |
| ⌃⌥P | Pause or resume, from any app |
| ⌥⌘V | mPASTE does not intercept it: the effect depends on the app |

The Shortcuts page lists ⌥⌘V as “Paste with formatting”. To be sure of getting it, pause with ⌃⌥P, paste with ⌘V, then resume.

## System service

![The System service page](img/service-en.png)

“Install the service” starts mPASTE at every login, with no window and no administrator rights. “Uninstall the service” stops it and removes its file from `~/Library/LaunchAgents`. “Show the icon in the Dock” applies to the app opened by hand, not to the agent.

From the command line, using the executable in `mPASTE.app/Contents/MacOS`: `mPASTE --service install|uninstall|status`.

## Updates

“Check for updates…” looks at the releases on GitHub. “Install automatically” installs new versions without asking. Automatic checks run when mPASTE is opened by hand; the agent started at login does not check.

## Troubleshooting

- ⌘V keeps the formatting: check for pause, the main switch, the excluded apps and the permission to control the Mac.
- Permission granted but nothing changes: remove mPASTE from the list in System Settings, add it again and reopen it.
- Pasting files in the Finder: mPASTE may paste only their name. Pause (⌃⌥P) first.

## License and support

MIT License, © 2026 Starbudweiser. Provided as is, without warranty. Inspired by Pure Paste by Sindre Sorhus, not affiliated with its author. Interface in French, English, Spanish and Italian. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
