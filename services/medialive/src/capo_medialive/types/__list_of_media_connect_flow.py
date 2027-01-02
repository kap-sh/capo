"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMediaConnectFlow``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.media_connect_flow

__listOfMediaConnectFlow: TypeAlias = list[
    "capo_medialive.types.media_connect_flow.MediaConnectFlow"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMediaConnectFlow:
    import capo_medialive.types.media_connect_flow

    out: __listOfMediaConnectFlow = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.media_connect_flow._deserialize_json(item))
    return out
