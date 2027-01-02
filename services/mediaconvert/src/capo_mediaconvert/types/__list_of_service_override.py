"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfServiceOverride``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.service_override

__listOfServiceOverride: TypeAlias = list[
    "capo_mediaconvert.types.service_override.ServiceOverride"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfServiceOverride:
    import capo_mediaconvert.types.service_override

    out: __listOfServiceOverride = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.service_override._deserialize_json(item))
    return out
