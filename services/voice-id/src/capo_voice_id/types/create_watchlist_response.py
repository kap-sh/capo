"""Generated from Smithy shape ``com.amazonaws.voiceid#CreateWatchlistResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.watchlist


class CreateWatchlistResponse(TypedDict, closed=True):
    watchlist: NotRequired["capo_voice_id.types.watchlist.Watchlist"]
    """<p>Information about the newly created watchlist.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateWatchlistResponse:
    out: CreateWatchlistResponse = {}  # type: ignore[typeddict-item]
    if data.get("Watchlist") is not None:
        import capo_voice_id.types.watchlist

        out["watchlist"] = capo_voice_id.types.watchlist._deserialize_aws_json_1_0(
            data["Watchlist"]
        )
    return out


def _redact_sensitive(value: CreateWatchlistResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "watchlist" in value:
        import capo_voice_id.types.watchlist

        out["watchlist"] = capo_voice_id.types.watchlist._redact_sensitive(
            value["watchlist"]
        )
    return out
