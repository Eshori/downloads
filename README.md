# ESHORI Downloads

Public release assets used by the ESHORI project for direct file downloads.

This repository is separate from the private ESHORI website source repository. Release assets are publicly accessible to anyone with their URL.

## One-time setup

1. Create a Telegram API application at https://my.telegram.org and obtain its API ID and API hash.
2. On your own Windows computer, install Python and run:
   ```powershell
   python -m pip install telethon
   python scripts/create_telegram_session.py
   ```
3. Complete Telegram's login verification locally. The script prints a StringSession. **Never send this session string to anyone or commit it to this repository.**
4. In this repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:
   - `TELEGRAM_API_ID`
   - `TELEGRAM_API_HASH`
   - `TELEGRAM_SESSION`

## Import a Telegram file

1. Open the **Actions** tab.
2. Select **Import Telegram file to GitHub Release**.
3. Select **Run workflow**.
4. Paste the Telegram message URL, set a unique release tag (for example `telegram-1014-v1`), and optionally set a filename.
5. After the workflow succeeds, open **Releases**. The uploaded asset's browser download URL can be used as the direct download URL in ESHORI.

## Important constraints

- The Telegram account used for the session must already have access to the source channel or group.
- This workflow runs on GitHub-hosted runners and uses GitHub Releases in this public repository. Public-repository standard runner usage is currently free under GitHub's published policy, but GitHub policies can change.
- GitHub Releases are not unlimited file hosting. Individual release assets have a 2 GB limit, and GitHub may enforce fair-use or abuse protections. We do not add an artificial file-size or download-count cap.
- Release assets are public. Anyone who obtains the asset URL can download the file.
- Do not upload copyrighted or otherwise unauthorized material.
- Never put Telegram credentials or session strings in source files, workflow inputs, issues, or commits.
