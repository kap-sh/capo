"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfAudienceMedia``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.audience_media

__listOfAudienceMedia: TypeAlias = list[
    "capo_mediatailor.types.audience_media.AudienceMedia"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAudienceMedia) -> list:
    import capo_mediatailor.types.audience_media

    out: list = []
    for item in value:
        out.append(capo_mediatailor.types.audience_media._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAudienceMedia:
    import capo_mediatailor.types.audience_media

    out: __listOfAudienceMedia = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.audience_media._deserialize_json(item))
    return out
