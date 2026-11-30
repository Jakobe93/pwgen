# pwgen: NXT password generator

A small offline password generator in the nxt-ui style. Get **`pwgen.html`** from the
[latest release](../../releases/latest) and double-click it: it opens in your browser and
never touches the internet.

![pwgen: a 20-character password, the Bank preset making 5 at once, the Wi-Fi preset making a 6-word passphrase](docs/screenshot.png)

<sub>Left to right: a 20-character password; the *Bank* preset (16 characters, no symbols, no look-alikes)
making 5 at once; the *Wi-Fi* preset making a 6-word passphrase. Everything shown was generated on the spot.</sub>

- **Password:** 8 to 64 characters; pick upper, lower, digits and symbols, and edit the
  symbol list to match what a site allows. "No look-alikes" drops `I l 1 O 0 o`.
- **Passphrase:** 3 to 10 words from the EFF long word list (7,776 words), with a separator,
  capitals and a digit.
- **PIN:** 4 to 12 digits.
- **Batches:** 1, 5, 10, 25 or 50 at a time; copy one, or *Copy all* (one per line).
- **Presets:** save the current settings under a name (e.g. *Bank*: no symbols); one click
  brings them back, right-click deletes. Kept in this browser only.
- Strength in bits with a rough crack time, and the last 8 results for this session.
- Randomness from `crypto.getRandomValues` with rejection sampling (no modulo bias).
  Nothing is stored except your settings and presets.

Keys: `Space` new one or new set, `C` copy (copy all in batch mode).

## Releases

Every push to `main` rebuilds `pwgen.html` and attaches it to the release named after
`VERSION` (`.github/workflows/release.yml`). Bump `VERSION` for a new release; the same version
again just replaces the file.

## Build

`python3 build.py` turns `src/pwgen.src.html` into the single file `pwgen.html`
(it inlines `vendor/nxt-ui.css`, the Rajdhani fonts and `assets/eff-words.txt`).

`vendor/` is a copy of `ui/nxt-ui.css` and `ui/fonts/` from **nxt-md**. Rajdhani is under the
SIL Open Font License (`vendor/fonts/Rajdhani-LICENSE.txt`). The EFF word list is CC BY 3.0 US
(Electronic Frontier Foundation).
