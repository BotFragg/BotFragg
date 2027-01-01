"""Persistent interactive controls scoped to the Discord user who created them."""

from __future__ import annotations

import logging
import re
from typing import Any

import discord

from ..monitoring import location_label, user_label
from .ui import unexpected_error


log = logging.getLogger(__name__)


ACTION_RE = re.compile(
    r"botfragg:(?P<action>[a-z_]+):(?P<owner>\d+):(?P<payload>[^:]*)"
)
SELECT_RE = re.compile(
    r"botfragg_select:(?P<action>[a-z_]+):(?P<owner>\d+):(?P<payload>[^:]*)"
)


def select_custom_id(action: str, owner_id: int, payload: str) -> str:
    """Build the persistent select custom ID shared by menus and their handlers."""
    return f"botfragg_select:{action}:{owner_id}:{payload}"


def without_clicked_button(
    interaction: discord.Interaction[Any],
) -> discord.ui.View | None:
    """Keep the other controls when a DM action has been completed."""
    if interaction.message is None or interaction.data is None:
        return None
    clicked = interaction.data.get("custom_id")
    # Persistent callbacks are registered globally, so this copy can time out.
    controls = discord.ui.View.from_message(interaction.message)
    for item in controls.children:
        if isinstance(item, discord.ui.Button) and item.custom_id == clicked:
            controls.remove_item(item)
            break
    return controls if controls.children else None


async def _reject_other_owner(
    interaction: discord.Interaction[Any], owner_id: int, key: str
) -> bool:
    """Allow the recorded owner and refuse the control to everybody else."""
    if interaction.user.id == owner_id:
        return True
    log.warning(
        "Rejected control owned by Discord user %s used by %s in %s",
        owner_id,
        user_label(interaction.user),
        location_label(interaction),
    )
    await interaction.response.send_message(
        embed=_error_embed(interaction.client.translator.text(interaction.locale, key)),
        ephemeral=True,
    )
    return False


async def _dispatch(
    interaction: discord.Interaction[Any], action: str, payload: str, key: str
) -> None:
    """Run the handler registered for an owned control."""
    log.info(
        "Component action %s with payload %s used by %s in %s",
        action,
        payload or "none",
        user_label(interaction.user),
        location_label(interaction),
    )
    handler = getattr(interaction.client, "component_handlers", {}).get(action)
    if handler is None:
        await interaction.response.send_message(
            embed=_error_embed(
                interaction.client.translator.text(interaction.locale, key)
            ),
            ephemeral=True,
        )
        return
    try:
        await handler(interaction, payload)
    except Exception as exc:
        await unexpected_error(interaction, exc)
    await interaction.client.dev_notices.deliver(interaction)


class OwnedActionButton(discord.ui.DynamicItem[discord.ui.Button], template=ACTION_RE):
    """Create a persistent button whose action can only be used by its owner."""

    def __init__(
        self,
        action: str,
        owner_id: int,
        payload: str = "",
        *,
        label: str | None = None,
        emoji: str | None = None,
        style: discord.ButtonStyle = discord.ButtonStyle.secondary,
        disabled: bool = False,
    ) -> None:
        """Build a stable custom ID containing the action, owner, and payload."""
        self.action = action
        self.owner_id = owner_id
        self.payload = payload
        super().__init__(
            discord.ui.Button(
                label=label,
                emoji=emoji,
                style=style,
                disabled=disabled,
                custom_id=f"botfragg:{action}:{owner_id}:{payload}",
            )
        )

    @classmethod
    async def from_custom_id(
        cls,
        _interaction: discord.Interaction[Any],
        item: discord.ui.Item[Any],
        match: re.Match[str],
    ) -> OwnedActionButton:
        """Reconstruct a persistent button from its custom ID and visible style."""
        assert isinstance(item, discord.ui.Button)
        return cls(
            match["action"],
            int(match["owner"]),
            match["payload"],
            label=item.label,
            emoji=str(item.emoji) if item.emoji else None,
            style=item.style,
            disabled=item.disabled,
        )

    async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool:
        """Block maintenance or a ban before rejecting other owners' controls."""
        if not await interaction.client.dev_notices.allow(interaction):
            return False
        return await _reject_other_owner(
            interaction, self.owner_id, "component-button-other-owner"
        )

    async def callback(self, interaction: discord.Interaction[Any]) -> None:
        """Dispatch the button action to its registered handler inside a trace."""
        await _dispatch(
            interaction, self.action, self.payload, "component-button-unavailable"
        )


def selected_values(interaction: discord.Interaction[Any], custom_id: str) -> set[str]:
    """Read the values actually offered by this message's matching select menu."""
    message = getattr(interaction, "message", None)
    values: set[str] = set()
    for row in getattr(message, "components", ()):
        for component in getattr(row, "children", ()):
            if getattr(component, "custom_id", None) == custom_id:
                values.update(
                    str(option.value) for option in getattr(component, "options", ())
                )
                return values
    return values


class OwnedSelect(discord.ui.DynamicItem[discord.ui.Select], template=SELECT_RE):
    """Create a persistent select menu whose action is restricted to its owner."""

    def __init__(
        self,
        action: str,
        owner_id: int,
        payload: str = "",
        *,
        placeholder: str | None = None,
        options: list[discord.SelectOption] | None = None,
        empty_option_label: str | None = None,
    ) -> None:
        """Build a stable custom ID and a translated placeholder when options are empty."""
        self.action = action
        self.owner_id = owner_id
        self.payload = payload
        select_options = options or []
        if not select_options:
            if not empty_option_label:
                raise ValueError(
                    "empty_option_label is required when options are empty"
                )
            select_options = [
                discord.SelectOption(label=empty_option_label, value="unavailable")
            ]
        super().__init__(
            discord.ui.Select(
                custom_id=select_custom_id(action, owner_id, payload),
                placeholder=placeholder,
                options=select_options,
            )
        )

    @classmethod
    async def from_custom_id(
        cls,
        interaction: discord.Interaction[Any],
        item: discord.ui.Item[Any],
        match: re.Match[str],
    ) -> OwnedSelect:
        """Reconstruct a persistent select menu from its ID and current options."""
        assert isinstance(item, discord.ui.Select)
        return cls(
            match["action"],
            int(match["owner"]),
            match["payload"],
            placeholder=item.placeholder,
            options=item.options,
            empty_option_label=interaction.client.translator.text(
                interaction.locale, "common-unavailable"
            ),
        )

    async def interaction_check(self, interaction: discord.Interaction[Any]) -> bool:
        """Block maintenance or a ban before rejecting other owners' controls."""
        if not await interaction.client.dev_notices.allow(interaction):
            return False
        return await _reject_other_owner(
            interaction, self.owner_id, "component-select-other-owner"
        )

    async def callback(self, interaction: discord.Interaction[Any]) -> None:
        """Dispatch the selected value with the menu payload to its registered handler."""
        selected = self.item.values[0] if self.item.values else ""
        await _dispatch(
            interaction,
            self.action,
            f"{self.payload}|{selected}",
            "component-select-unavailable",
        )


def _error_embed(message: str) -> discord.Embed:
    """Build a compact red embed for an invalid or unavailable component action."""
    return discord.Embed(description=message, colour=0xED4245)
