"""Post bot statistics to top.gg when an API token is configured."""

from __future__ import annotations

from .http import HTTPClient, HTTPFailureError


TOPGG_STATS_URL = "https://top.gg/api/bots/{bot_id}/stats"


async def post_stats(
    http: HTTPClient,
    *,
    token: str,
    bot_id: int,
    server_count: int,
    shard_count: int | None = None,
) -> None:
    """Post the guild and shard counts to top.gg.

    Raises
    ------
        HTTPFailureError: If top.gg rejects the request or the transport fails.
    """
    payload: dict[str, int] = {"server_count": server_count}
    if shard_count is not None:
        payload["shard_count"] = shard_count
    # top.gg v0 tokens are sent without a Bearer prefix.
    response = await http.request(
        "POST",
        TOPGG_STATS_URL.format(bot_id=bot_id),
        headers={"Authorization": token},
        json=payload,
    )
    if not 200 <= response.status < 300:
        raise HTTPFailureError(f"top.gg stats returned {response.status}")
