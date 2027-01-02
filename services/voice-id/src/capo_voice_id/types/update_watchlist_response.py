"""Generated from Smithy shape ``com.amazonaws.voiceid#UpdateWatchlistResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.watchlist


class UpdateWatchlistResponse(TypedDict, closed=True):
    watchlist: NotRequired["capo_voice_id.types.watchlist.Watchlist"]
    """<p>Details about the updated watchlist.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateWatchlistResponse:
    out: UpdateWatchlistResponse = {}  # type: ignore[typeddict-item]
    if data.get("Watchlist") is not None:
        import capo_voice_id.types.watchlist

        out["watchlist"] = capo_voice_id.types.watchlist._deserialize_aws_json_1_0(
            data["Watchlist"]
        )
    return out


def _redact_sensitive(value: UpdateWatchlistResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "watchlist" in value:
        import capo_voice_id.types.watchlist

        out["watchlist"] = capo_voice_id.types.watchlist._redact_sensitive(
            value["watchlist"]
        )
    return out
