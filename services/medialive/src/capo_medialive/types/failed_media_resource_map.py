"""Generated from Smithy shape ``com.amazonaws.medialive#FailedMediaResourceMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.media_resource

FailedMediaResourceMap: TypeAlias = dict[
    "capo_medialive.types.__string.__string",
    "capo_medialive.types.media_resource.MediaResource",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedMediaResourceMap:
    out: FailedMediaResourceMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_medialive.types.media_resource

        out[key] = capo_medialive.types.media_resource._deserialize_json(value)
    return out
