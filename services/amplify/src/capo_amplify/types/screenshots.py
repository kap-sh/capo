"""Generated from Smithy shape ``com.amazonaws.amplify#Screenshots``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.thumbnail_name
    import capo_amplify.types.thumbnail_url

Screenshots: TypeAlias = dict[
    "capo_amplify.types.thumbnail_name.ThumbnailName",
    "capo_amplify.types.thumbnail_url.ThumbnailUrl",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Screenshots:
    out: Screenshots = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
