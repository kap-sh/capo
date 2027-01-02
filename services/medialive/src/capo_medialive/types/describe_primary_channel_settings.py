"""Generated from Smithy shape ``com.amazonaws.medialive#DescribePrimaryChannelSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.linked_channel_type


class DescribePrimaryChannelSettings(TypedDict, closed=True):
    following_channel_arns: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """The ARNs of the following channels for this primary channel"""
    linked_channel_type: NotRequired[
        "capo_medialive.types.linked_channel_type.LinkedChannelType"
    ]
    """Specifies this as a primary channel"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePrimaryChannelSettings:
    out: DescribePrimaryChannelSettings = {}  # type: ignore[typeddict-item]
    if data.get("followingChannelArns") is not None:
        import capo_medialive.types.__list_of__string

        out["following_channel_arns"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["followingChannelArns"]
            )
        )
    if data.get("linkedChannelType") is not None:
        import capo_medialive.types.linked_channel_type

        out["linked_channel_type"] = (
            capo_medialive.types.linked_channel_type._deserialize_json(
                data["linkedChannelType"]
            )
        )
    return out
