"""Generated from Smithy shape ``com.amazonaws.efs#AccessPointDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.access_point_description

AccessPointDescriptions: TypeAlias = list[
    "capo_efs.types.access_point_description.AccessPointDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPointDescriptions:
    import capo_efs.types.access_point_description

    out: AccessPointDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.access_point_description._deserialize_json(item))
    return out
