#!/usr/bin/env python3
"""Download one Telegram attachment, including media-group neighbours."""

import argparse
import asyncio
import os
import re
from pathlib import Path
from urllib.parse import urlparse

from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.types import PeerChannel


def parse_message_url(value: str):
    parsed = urlparse(value.strip())
    if parsed.scheme not in ("https", "http") or parsed.netloc.lower() not in ("t.me", "telegram.me", "www.t.me"):
        raise ValueError("Use a Telegram message URL from t.me or telegram.me.")
    parts = [p for p in parsed.path.split("/") if p]
    if parts and parts[0] == "s":
        parts = parts[1:]
    if len(parts) < 2:
        raise ValueError("The URL must identify a channel and message.")
    if parts[0] == "c":
        if len(parts) < 3 or not parts[1].isdigit() or not parts[2].isdigit():
            raise ValueError("Private channel URLs must look like https://t.me/c/CHANNEL_ID/MESSAGE_ID.")
        return PeerChannel(int(parts[1])), int(parts[2])
    if not re.fullmatch(r"[A-Za-z0-9_]{5,}", parts[0]) or not parts[1].isdigit():
        raise ValueError("Public channel URLs must look like https://t.me/CHANNEL/MESSAGE_ID.")
    return parts[0], int(parts[1])


def safe_name(value: str) -> str:
    name = Path(value).name.strip()
    name = re.sub(r"[^A-Za-z0-9._() -]", "_", name).strip(" .")
    if not name:
        raise ValueError("The resulting filename is empty.")
    return name[:180]


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--filename", default="")
    parser.add_argument("--output-dir", default="download")
    args = parser.parse_args()

    api_id = os.environ["TELEGRAM_API_ID"]
    api_hash = os.environ["TELEGRAM_API_HASH"]
    session = os.environ["TELEGRAM_SESSION"]
    entity, message_id = parse_message_url(args.url)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    async with TelegramClient(StringSession(session), int(api_id), api_hash) as client:
        if isinstance(entity, PeerChannel):
            dialogs = await client.get_dialogs()
            resolved = next(
                (d.entity for d in dialogs if getattr(d.entity, "id", None) == entity.channel_id),
                None,
            )
            if resolved is None:
                raise RuntimeError("Could not find the private channel in this Telegram account's dialogs.")
            entity = resolved

        message = await client.get_messages(entity, ids=message_id)
        if not message:
            raise RuntimeError("Telegram message was not found or is not accessible to this account.")

        selected = message if message.media else None
        # Telegram albums/media groups may place the visible caption/link on a
        # neighbouring message. Search a small window and prefer the same group.
        nearby = []
        if selected is None:
            ids = list(range(max(1, message_id - 10), message_id + 11))
            nearby = await client.get_messages(entity, ids=ids)
            nearby = [m for m in nearby if m and m.media]
            if message.grouped_id:
                same_group = [m for m in nearby if m.grouped_id == message.grouped_id]
                if same_group:
                    nearby = same_group
            if nearby:
                selected = min(nearby, key=lambda m: abs(m.id - message_id))

        if selected is None:
            media_type = type(message.media).__name__ if message.media else "None"
            preview = bool(getattr(message, "web_preview", None))
            raise RuntimeError(
                f"Message {message_id} has no downloadable media. "
                f"Telethon media={media_type}; grouped_id={message.grouped_id}; "
                f"web_preview={preview}. Nearby media message IDs: "
                f"{[m.id for m in nearby]}. "
                "Check that the URL points to the actual file post, not a text/caption post."
            )

        original_name = getattr(selected.file, "name", None) or f"telegram-{selected.id}.bin"
        filename = safe_name(args.filename or original_name)
        destination = output_dir / filename
        downloaded = await client.download_media(selected, file=str(destination))
        if not downloaded:
            raise RuntimeError("Telegram did not return a downloadable file.")
        print(f"Source message: {selected.id}")
        print(f"Downloaded: {destination}")
        print(f"Filename: {filename}")
        print(f"Bytes: {destination.stat().st_size}")


if __name__ == "__main__":
    asyncio.run(main())
