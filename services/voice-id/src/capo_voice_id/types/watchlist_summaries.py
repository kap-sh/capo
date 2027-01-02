"""Generated from Smithy shape ``com.amazonaws.voiceid#WatchlistSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.watchlist_summary

WatchlistSummaries: TypeAlias = list[
    "capo_voice_id.types.watchlist_summary.WatchlistSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WatchlistSummaries:
    import capo_voice_id.types.watchlist_summary

    out: WatchlistSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_voice_id.types.watchlist_summary._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: WatchlistSummaries) -> list[Any]:
    import capo_voice_id.types.watchlist_summary

    return [
        capo_voice_id.types.watchlist_summary._redact_sensitive(item) for item in value
    ]
