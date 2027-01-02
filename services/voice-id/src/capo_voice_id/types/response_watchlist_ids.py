"""Generated from Smithy shape ``com.amazonaws.voiceid#ResponseWatchlistIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.watchlist_id

ResponseWatchlistIds: TypeAlias = list["capo_voice_id.types.watchlist_id.WatchlistId"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResponseWatchlistIds:
    return [item for item in data if item is not None]
