"""Generated from Smithy shape ``com.amazonaws.medialive#BatchStartRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string


class BatchStartRequest(TypedDict, closed=True):
    channel_ids: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """List of channel IDs"""
    multiplex_ids: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """List of multiplex IDs"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchStartRequest) -> dict:
    out: dict = {}
    if "channel_ids" in value:
        import capo_medialive.types.__list_of__string

        out["channelIds"] = capo_medialive.types.__list_of__string._serialize_json(
            value["channel_ids"]
        )
    if "multiplex_ids" in value:
        import capo_medialive.types.__list_of__string

        out["multiplexIds"] = capo_medialive.types.__list_of__string._serialize_json(
            value["multiplex_ids"]
        )
    return out
