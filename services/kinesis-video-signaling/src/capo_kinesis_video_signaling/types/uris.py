"""Generated from Smithy shape ``com.amazonaws.kinesisvideosignaling#Uris``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video_signaling.types.uri

Uris: TypeAlias = list["capo_kinesis_video_signaling.types.uri.Uri"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Uris:
    return [item for item in data if item is not None]
