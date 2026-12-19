"""Shared shop presentation for slash commands and scheduled notifications."""

from __future__ import annotations

from collections.abc import Sequence

import discord

from ..bot import BotFraggBot
from ..localization import BotFraggTranslator
from ..models import Account
from ..services.emojis import ApplicationEmojiService
from ..services.shop import (
    Offer,
    ShopData,
)
from ..views import OwnedActionButton, OwnedSelect, timestamp
from .ui import _mask_ign, embed, view
from .video_menus import SHOP_VIDEO_MENU


TIER_COLOURS = {
    "0cebb8be-46d7-c12a-d306-e9907bfc5a25": 0x009984,
    "e046854e-406c-37f4-6607-19a9ba8426fc": 0xF99358,
    "60bca009-4182-7998-dee7-b8a2558dc369": 0xD1538C,
    "12683d76-48d7-84a3-4e09-6985794f0445": 0x5A9FE1,
    "411e4a55-4e59-7757-41f0-86a53f101bb5": 0xF9D563,
}


def _price_line(
    currency: str,
    final_price: int,
    original_price: int | None = None,
    discount_percent: int | None = None,
    *,
    translator: BotFraggTranslator,
    locale: discord.Locale | str | None,
) -> str:
    """Format a current price and any original price discount on one line."""
    if original_price is None or original_price <= final_price:
        return translator.text(
            locale, "shop-price", currency=currency, price=final_price
        )
    percent = discount_percent or max(
        1, round((original_price - final_price) * 100 / original_price)
    )
    return translator.text(
        locale,
        "shop-price-discount",
        currency=currency,
        price=final_price,
        original=original_price,
        percent=percent,
    )


def offer_cards(
    header: str,
    offers: list[Offer],
    currency: str,
    *,
    link_item_image: bool,
    unknown_skin_name: str,
    translator: BotFraggTranslator,
    emoji_service: ApplicationEmojiService | None = None,
    header_colour: int = 0x202225,
    locale: discord.Locale | str | None = None,
) -> list[discord.Embed]:
    """Render a heading and one tier-coloured embed for each skin offer."""
    result = [embed(header, colour=header_colour)]
    for offer in offers:
        skin_name = offer.skin.name_for(locale) or unknown_skin_name
        price = _price_line(
            currency,
            offer.discount_price if offer.discount_price is not None else offer.price,
            offer.price,
            offer.discount_percent,
            translator=translator,
            locale=locale,
        )
        item = embed(
            price,
            title=(
                emoji_service.skin_name(skin_name, offer.skin.tier_uuid)
                if emoji_service
                else skin_name
            ),
            colour=TIER_COLOURS.get(offer.skin.tier_uuid or "", 0),
        )
        if offer.skin.icon:
            if link_item_image:
                item.url = offer.skin.icon
            item.set_thumbnail(url=offer.skin.icon)
        result.append(item)
    return result


def add_skin_selector(
    controls: discord.ui.View,
    owner_id: int,
    offers: list[Offer],
    expires: int,
    emoji_service: ApplicationEmojiService,
    translator: BotFraggTranslator,
    locale: discord.Locale,
) -> None:
    """Add a menu containing only the skin offers rendered beside it."""
    options: list[discord.SelectOption] = []
    seen: set[str] = set()
    for offer in offers:
        skin = offer.skin
        if skin.uuid in seen:
            continue
        seen.add(skin.uuid)
        emoji = emoji_service.skin_emoji(skin.tier_uuid) or None
        options.append(
            discord.SelectOption(
                label=(
                    skin.name_for(locale) or translator.text(locale, "common-unknown")
                )[:100],
                value=skin.uuid,
                emoji=emoji,
            )
        )
        if len(options) == 25:
            break
    if options:
        controls.add_item(
            OwnedSelect(
                SHOP_VIDEO_MENU.action,
                owner_id,
                str(expires),
                placeholder=translator.text(locale, "shop-skin-select-placeholder"),
                options=options,
                empty_option_label=translator.text(locale, "common-unavailable"),
            )
        )


def add_account_selector(
    controls: discord.ui.View,
    owner_id: int,
    mode: str,
    current: str,
    *,
    accounts: Sequence[Account],
    hide_ign: bool = False,
    translator: BotFraggTranslator,
    locale: discord.Locale,
) -> None:
    """Render an account selector from prepared accounts and current name privacy."""
    if len(accounts) > 1:
        controls.add_item(
            OwnedSelect(
                "shop_account",
                owner_id,
                mode,
                placeholder=translator.text(locale, "shop-account-select-placeholder"),
                options=[
                    discord.SelectOption(
                        label=(
                            f"{index}. {_mask_ign(item.username)}"
                            if hide_ign
                            else item.username
                        )[:100],
                        value=item.puuid,
                        default=item.puuid == current,
                    )
                    for index, item in enumerate(accounts[:25], start=1)
                ],
                empty_option_label=translator.text(locale, "common-unavailable"),
            )
        )


def add_shop_mode_buttons(
    controls: discord.ui.View,
    owner_id: int,
    puuid: str,
    data: ShopData,
    translator: BotFraggTranslator,
    locale: discord.Locale,
) -> None:
    """Add shortcuts to the other storefront modes available for this shop."""
    if data.night_market and not data.night_market_incomplete:
        controls.add_item(
            OwnedActionButton(
                "shop_mode",
                owner_id,
                f"night,{puuid}",
                label=translator.text(locale, "shop-night-market-button"),
            )
        )
    if data.featured_bundles:
        controls.add_item(
            OwnedActionButton(
                "shop_mode",
                owner_id,
                f"bundles,{puuid}",
                label=translator.text(locale, "shop-featured-bundles-button"),
            )
        )
    if data.accessory:
        controls.add_item(
            OwnedActionButton(
                "shop_mode",
                owner_id,
                f"accessory,{puuid}",
                label=translator.text(locale, "shop-accessory-button"),
            )
        )


def night_market_view(
    bot: BotFraggBot,
    interaction: discord.Interaction,
    data: ShopData,
    username: str,
    puuid: str,
    *,
    accounts: Sequence[Account],
    vp: str,
    hide_ign: bool,
    mode: str,
) -> tuple[list[discord.Embed], discord.ui.View]:
    """Render Night Market offers and controls without further preparation waits."""
    locale = interaction.locale
    expires = data.night_market_expires or data.expires
    header = bot.translator.text(
        locale,
        "shop-night-market-header",
        username=username,
        timestamp=timestamp(expires),
    )
    if data.night_market:
        savings = sum(
            offer.price - offer.discount_price
            for offer in data.night_market
            if offer.discount_price is not None
        )
        best = max(offer.discount_percent or 0 for offer in data.night_market)
        header = "\n".join(
            (
                header,
                bot.translator.text(
                    locale,
                    "shop-night-market-summary",
                    currency=vp,
                    total=savings,
                    percent=best,
                ),
            )
        )
    cards = offer_cards(
        header,
        data.night_market,
        vp,
        link_item_image=bot.config.link_item_image,
        unknown_skin_name=bot.translator.text(locale, "common-unknown"),
        translator=bot.translator,
        emoji_service=bot.emoji_service,
        header_colour=0xFD4553 if mode == "night" else 0xEAEEB2,
        locale=locale,
    )
    controls = view()
    add_skin_selector(
        controls,
        interaction.user.id,
        data.night_market,
        expires,
        bot.emoji_service,
        bot.translator,
        locale,
    )
    add_account_selector(
        controls,
        interaction.user.id,
        mode,
        puuid,
        accounts=accounts,
        hide_ign=hide_ign,
        translator=bot.translator,
        locale=locale,
    )
    if mode == "night":
        controls.add_item(
            OwnedActionButton(
                "shop_mode",
                interaction.user.id,
                f"daily,{puuid}",
                label=bot.translator.text(locale, "shop-skin-button"),
            )
        )
    return cards, controls
