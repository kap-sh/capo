"""Generated from Smithy shape ``com.amazonaws.s3files#AccessPoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3files.types.list_access_points_description

AccessPoints: TypeAlias = list[
    "capo_s3files.types.list_access_points_description.ListAccessPointsDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPoints:
    import capo_s3files.types.list_access_points_description

    out: AccessPoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3files.types.list_access_points_description._deserialize_json(item)
        )
    return out
