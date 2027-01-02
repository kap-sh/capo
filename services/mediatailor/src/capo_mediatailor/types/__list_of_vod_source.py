"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfVodSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.vod_source

__listOfVodSource: TypeAlias = list["capo_mediatailor.types.vod_source.VodSource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVodSource:
    import capo_mediatailor.types.vod_source

    out: __listOfVodSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.vod_source._deserialize_json(item))
    return out
