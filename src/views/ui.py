"""VALORANT cog presentation helpers for names, views, embeds, and errors."""

from __future__ import annotations

import logging
import time
from collections.abc import Iterable
from datetime import UTC, datetime
from typing import Any, NotRequired, TypedDict

import discord
from discord import app_commands

from ..localization import BotFraggTranslator
from ..models import Account
from ..monitoring import location_label, user_label
from ..services.auth import AuthenticationRequiredError
from ..services.catalog import Accessory, Skin, localized_text
from ..services.http import DISCORD_HTTP_ERRORS, HTTPFailureError


class EmbedMessage(TypedDict):
    """Keyword arguments for an embed response with optional controls."""

    embed: discord.Embed
    view: NotRequired[discord.ui.View]
    ephemeral: NotRequired[bool]
    allowed_mentions: NotRequired[discord.AllowedMentions]


RED = 0xFD4553
BLUE = 0x5865F2
log = logging.getLogger(__name__)


def _mask_ign(username: str) -> str:
    """Mask a Riot ID while keeping enough for its owner to recognise it."""
    name, separator, tag = username.partition("#")
    name = name[:2] + "*" * (len(name) - 2) if len(name) > 2 else "*" * len(name)
    if not separator:
        return name
    tag = "*" * (len(tag) - 2) + tag[-2:] if len(tag) > 2 else "*" * len(tag)
    return f"{name}#{tag}"


def _account_display_name(username: str, *, hide_ign: bool) -> str:
    """Return a markdown-safe Riot ID, masking it when the user hides it."""
    return discord.utils.escape_markdown(_mask_ign(username) if hide_ign else username)


async def account_viewer(
    interaction: discord.Interaction[Any],
    account: Account,
) -> tuple[Account, bool, str] | None:
    """Reload an owned account and return it with its hide flag and display label."""
    fresh = await account.persisted_row().select_related("user").get_or_none()
    if fresh is None:
        await error(interaction, "error-account-unavailable")
        return None
    hide_ign = fresh.user.hide_ign
    return fresh, hide_ign, _account_display_name(fresh.username, hide_ign=hide_ign)


def account_autocomplete_choices(
    accounts: list[Account], current: str
) -> list[app_commands.Choice[str]]:
    """Format account-name matches for Discord's bounded autocomplete menu."""
    return [
        app_commands.Choice(
            name=f"{index}. {account.username}"[:100], value=account.puuid
        )
        for index, account in enumerate(accounts, 1)
        if current.casefold() in account.username.casefold()
    ][:25]


def view(*items: discord.ui.Item) -> discord.ui.View:
    """Create a persistent view containing the supplied Discord components."""
    result = discord.ui.View(timeout=None)
    for item in items:
        result.add_item(item)
    return result


def link_buttons(
    translator: BotFraggTranslator,
    locale: discord.Locale | str | None,
    links: Iterable[tuple[str, str]],
) -> discord.ui.View:
    """Build a persistent view of localized link buttons."""
    return view(
        *(
            discord.ui.Button(label=translator.text(locale, key), url=url)
            for key, url in links
        )
    )


def embed(
    message: str | None = None, *, colour: int = RED, title: str | None = None
) -> discord.Embed:
    """Build a standard BotFragg embed with optional description, title, and colour."""
    return discord.Embed(title=title, description=message, colour=colour)


def translated(
    interaction: discord.Interaction[Any], key: str, **arguments: object
) -> str:
    """Format one message using the caller's Discord locale."""
    return interaction.client.translator.text(interaction.locale, key, **arguments)


def localized_embed(
    interaction: discord.Interaction,
    description_key: str | None = None,
    *,
    title_key: str | None = None,
    description_args: dict[str, object] | None = None,
    title_args: dict[str, object] | None = None,
) -> discord.Embed:
    """Build an embed from catalog message IDs and the caller's locale."""
    return embed(
        translated(interaction, description_key, **(description_args or {}))
        if description_key
        else None,
        title=translated(interaction, title_key, **(title_args or {}))
        if title_key
        else None,
    )


async def _respond(interaction: discord.Interaction, text: str, *, colour: int) -> None:
    """Send a private embed through whichever interaction response path is open."""
    card = embed(text, colour=colour)
    if interaction.response.is_done():
        await interaction.followup.send(embed=card, ephemeral=True)
    else:
        await interaction.response.send_message(embed=card, ephemeral=True)


async def error(
    interaction: discord.Interaction, message: str | Exception, **arguments: object
) -> None:
    """Send a private error embed using the interaction's available response path."""
    if isinstance(message, AuthenticationRequiredError):
        message = "error-riot-login-expired"
    elif isinstance(message, Exception):
        message = "error-riot-services-unavailable"
    await _respond(
        interaction, translated(interaction, message, **arguments), colour=RED
    )


async def quota_error(interaction: discord.Interaction, retry_after: float) -> None:
    """Send the shared private quota error with its relative retry time."""
    await error(
        interaction,
        "error-command-quota",
        timestamp=timestamp(int(time.time() + retry_after)),
    )


async def info(
    interaction: discord.Interaction, message: str, **arguments: object
) -> None:
    """Send a private informational embed for a benign, non-failure outcome."""
    await _respond(
        interaction, translated(interaction, message, **arguments), colour=BLUE
    )


async def unexpected_error(
    interaction: discord.Interaction, exception: Exception
) -> None:
    """Log an unexpected interaction failure and send a private generic response."""
    log.error(
        "Interaction failed for %s in %s",
        user_label(getattr(interaction, "user", None)),
        location_label(interaction),
        exc_info=exception,
    )
    try:
        await error(interaction, "error-unexpected-failure")
    except DISCORD_HTTP_ERRORS:
        log.warning("Could not deliver interaction error response", exc_info=True)


async def accessory(
    catalog: Any, item_type: str, identifier: str | None
) -> Accessory | None:
    """Resolve one equipped cosmetic, ignoring metadata failures."""
    if not identifier:
        return None
    try:
        return await catalog.accessory(item_type, identifier)
    except HTTPFailureError:
        return None


def skin_video_options(
    skin: Skin, translator: BotFraggTranslator, locale: discord.Locale
) -> list[discord.SelectOption]:
    """List playable levels and chromas within Discord's select-menu limit."""
    options: list[discord.SelectOption] = []
    seen: set[str] = set()
    for kind, items in (
        (translator.text(locale, "skin-level"), skin.levels),
        (translator.text(locale, "skin-chroma"), skin.chromas),
    ):
        for item in items:
            uuid = str(item.get("uuid") or "")
            video = item.get("streamedVideo")
            if (
                not uuid
                or uuid in seen
                or not isinstance(video, str)
                or not video.startswith("https://")
            ):
                continue
            name = (
                localized_text(item.get("displayName"), locale)
                or skin.name_for(locale)
                or translator.text(locale, "common-unknown")
            )
            options.append(
                discord.SelectOption(label=f"{kind}: {name}"[:100], value=uuid)
            )
            seen.add(uuid)
            if len(options) == 25:
                return options
    return options


def skin_video(
    skin: Skin,
    variant_uuid: str,
    translator: BotFraggTranslator,
    locale: discord.Locale,
) -> tuple[str, str] | None:
    """Return the display name and inspect video for one level or chroma."""
    selected = next(
        (
            (kind, item)
            for kind, items in (
                ("level", skin.levels),
                ("chroma", skin.chromas),
            )
            for item in items
            if str(item.get("uuid") or "") == variant_uuid
        ),
        None,
    )
    if selected is None:
        return None
    kind, item = selected
    video = item.get("streamedVideo")
    if not isinstance(video, str) or not video.startswith("https://"):
        return None
    display_name = (
        skin.name_for(locale)
        if kind == "level"
        else localized_text(item.get("displayName"), locale) or skin.name_for(locale)
    ) or translator.text(locale, "common-unknown")
    # Variant names carry line breaks; links need a single line of text.
    return " ".join(display_name.split()), video


def timestamp(
    value: int | float | datetime,
    style: discord.utils.TimestampStyle = "R",
) -> str:
    """Format a timestamp as a Discord inline timestamp using the requested style."""
    if not isinstance(value, datetime):
        value = datetime.fromtimestamp(value, UTC)
    return discord.utils.format_dt(value, style)
