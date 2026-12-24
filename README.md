# ESHORI Downloads

Public download automation for ESHORI. This repository is separate from the private ESHORI website source repository.

## One-time setup

1. Create a Telegram API application at https://my.telegram.org and obtain its API ID and API hash.
2. Generate a Telethon StringSession locally using `scripts/create_telegram_session.py` (Python and Telethon are required).
3. In this repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:
   - `TELEGRAM_API_ID`
   - `TELEGRAM_API_HASH`
   - `TELEGRAM_SESSION`

Never share the session string or commit it to this repository.

## Import a Telegram file

1. Open the **Actions** tab.
2. Select **Import Telegram file to Buzzheavier**.
3. Select **Run workflow**.
4. Paste the Telegram message URL and optionally enter a filename.
5. When the workflow succeeds, open its run summary and copy the Buzzheavier file page URL.

The workflow downloads the Telegram attachment with Telethon, then uploads the original single file anonymously to Buzzheavier. It does not split the file or publish it as a GitHub Release asset.

## Important notes

- The Telegram account used for the session must have access to the source channel or group.
- Buzzheavier's upload API supports anonymous PUT uploads. The workflow does not need a Buzzheavier account or API key.
- Use the Buzzheavier **file page URL** as the website destination. The signed direct-download URL copied from the page contains a temporary authorization token and should not be assumed permanent.
- Buzzheavier's published help page says free files start with 15 days of expiry, each download adds 3 days (up to 45 days), and 15+ downloads within 45 days keeps a file indefinitely. These are host policies and may change; check the file's actual expiry in the upload metadata.
- Buzzheavier currently advertises no file-size limit, but large uploads can still fail because of network, runner-time, host, or policy issues. No free host can be treated as guaranteed permanent storage.
- Public Buzzheavier links can be accessed by anyone who obtains them. Only upload material you have permission to redistribute.
- This workflow uses GitHub-hosted runners. GitHub's pricing and usage policies can change; this project intentionally does not configure paid services, billing, R2, or paid upgrades.
