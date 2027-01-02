"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfAdBreak``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.ad_break

__listOfAdBreak: TypeAlias = list["capo_mediatailor.types.ad_break.AdBreak"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAdBreak) -> list:
    import capo_mediatailor.types.ad_break

    out: list = []
    for item in value:
        out.append(capo_mediatailor.types.ad_break._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAdBreak:
    import capo_mediatailor.types.ad_break

    out: __listOfAdBreak = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.ad_break._deserialize_json(item))
    return out
