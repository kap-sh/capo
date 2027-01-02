"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfSmpte2110ReceiverGroup``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.smpte2110_receiver_group

__listOfSmpte2110ReceiverGroup: TypeAlias = list[
    "capo_medialive.types.smpte2110_receiver_group.Smpte2110ReceiverGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSmpte2110ReceiverGroup) -> list:
    import capo_medialive.types.smpte2110_receiver_group

    out: list = []
    for item in value:
        out.append(capo_medialive.types.smpte2110_receiver_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfSmpte2110ReceiverGroup:
    import capo_medialive.types.smpte2110_receiver_group

    out: __listOfSmpte2110ReceiverGroup = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.smpte2110_receiver_group._deserialize_json(item)
        )
    return out
