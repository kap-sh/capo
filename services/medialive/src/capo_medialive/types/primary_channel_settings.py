"""Generated from Smithy shape ``com.amazonaws.medialive#PrimaryChannelSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.linked_channel_type


class PrimaryChannelSettings(TypedDict, closed=True):
    linked_channel_type: NotRequired[
        "capo_medialive.types.linked_channel_type.LinkedChannelType"
    ]
    """Specifies this as a primary channel"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrimaryChannelSettings) -> dict:
    out: dict = {}
    if "linked_channel_type" in value:
        import capo_medialive.types.linked_channel_type

        out["linkedChannelType"] = (
            capo_medialive.types.linked_channel_type._serialize_json(
                value["linked_channel_type"]
            )
        )
    return out
