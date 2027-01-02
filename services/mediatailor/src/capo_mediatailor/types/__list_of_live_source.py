"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfLiveSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.live_source

__listOfLiveSource: TypeAlias = list["capo_mediatailor.types.live_source.LiveSource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfLiveSource:
    import capo_mediatailor.types.live_source

    out: __listOfLiveSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.live_source._deserialize_json(item))
    return out
