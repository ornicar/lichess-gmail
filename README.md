### Extra Gmail tools for Lichess team members

#### Installation

These steps setup the extension as an unpacked extension.

**Chrome (unpacked)**
- Download the extension zip: https://github.com/ornicar/lichess-gmail/archive/refs/heads/master.zip.
- Unzip it somewhere.
- Open `chrome://extensions/` in your browser.
- Remove the previous version if any.
- Click "Load unpacked" and select the unzipped folder.
- To configure your signature, click the extension icon in the toolbar.

**Firefox (unpacked)**
- Same steps as Chrome, but open `about:debugging`, click "This Firefox", then "Load Temporary Add-on" and select the `manifest.json` file from the unzipped folder.
- To configure your signature, click the extension icon in the toolbar.

### Hermes email templates

Hermes is an internal Lichess tool that stores our email templates. When viewing a conversation thread in Gmail, use `Ctrl+Shift+G` to expand the Hermes UI. Click a template name to reply with that template. View and edit the templates at https://hermes.lichess.app.

### Commands:

#### `Ctrl+Shift+G`

Toggles the Hermes UI on/off in the Gmail thread view.

#### `Ctrl+Shift+E`

Inserts your configured email signature at the cursor in the current email text area.

#### `Ctrl+y` or `Ctrl+f`

Opens lichess search user page, with the sender email.

#### `Ctrl+Shift+F`

Opens the profile mod view of the selected Lichess username. Double clicking the text then pressing this shortcut is a fast way to get to a profile page.

#### `Ctrl+,`

An old feature, for when we did email confirmation requests manually. This shortcut:

- opens the [lichess email confirmation UI](https://github.com/ornicar/lila/wiki/Handling-email-address-confirmation) in a new tab, with the email loaded
- prepares a gmail reply with the corresponding canned response, in case the email confirmation succeeded
- changes our sending email from `contact@lichess.org` to `lichess.contact@gmail.com`, in case the user's email provider blocks `lichess.org` (it happens).

#### Select text, right click menu

Smart navigate:

- If an email address is part of selection, open lichess email search
- Else if a lichess account is part of selection, open mod page for account.

#### Uploading to a store

Do not zip the repository and upload that. Each store gets a package built from this repo, with `manifest.json` at the root of the zip and with the other browser's manifest keys removed. `dist/` is gitignored.

Raise `version` in `manifest.json` before every upload. The store rejects a package whose version is not higher than the one already published. Both packages take that version from the same file.

```
./scripts/package-stores.sh chrome
./scripts/package-stores.sh firefox
./scripts/package-stores.sh
```

The first command writes `dist/lichess-gmail-chrome.zip`. The second writes `dist/lichess-gmail-firefox.zip`. With no argument, both are built.

**Chrome Web Store**

The Chrome zip drops `browser_specific_settings` and `background.scripts`, and keeps the service worker.

1. One-time account setup is at <https://chrome.google.com/webstore/devconsole>. Use a shared Lichess Google account, accept the developer agreement, and pay the one-time registration fee. Finish the account profile, including the contact email and the trader declaration.
2. Build the package: `./scripts/package-stores.sh chrome`
3. In the dashboard, choose **Add new item** and upload `dist/lichess-gmail-chrome.zip`.
4. Fill in the store listing and the privacy tab. The privacy policy is [PRIVACY.md](PRIVACY.md). After this file is on the public default branch, its URL is <https://github.com/ornicar/lichess-gmail/blob/master/PRIVACY.md>.
5. On the distribution tab, set visibility to **Unlisted**. Unlisted items are not in search. Anyone with the store link can install, and the item still goes through review.
6. Submit for review. After it is published, copy the store URL from the dashboard and send that link to the team.

**Firefox Add-ons**

Waiting on an addons.mozilla.org account. The package is ready when that account exists.

The Firefox zip drops `background.service_worker` and keeps the background script, the id `lichess-gmail@lichess.org`, and the data-collection declaration. That declaration is `personallyIdentifyingInfo` because the lookup shortcuts open a lichess.org page with a sender email address or a selected username in the URL. Firefox 140 or newer is required so that consent prompt is shown by the browser.

1. Build the package: `./scripts/package-stores.sh firefox`
2. Sign in at <https://addons.mozilla.org/developers/> and submit a new add-on. Upload `dist/lichess-gmail-firefox.zip`.
3. Choose unlisted distribution ("On your own"). The add-on is not listed on the site. Mozilla still signs it, and teammates install from the unlisted link.
4. When the submission asks for the source of minified files, point at the upstream releases. Everything else in the package is the unminified files from this repository.
   - DOMPurify 3.1.7: <https://github.com/cure53/DOMPurify/releases/tag/3.1.7>
   - Mousetrap 1.6.1: <https://github.com/ccampbell/mousetrap/releases/tag/1.6.1>

