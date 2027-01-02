"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#PointsOfInterest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.point_of_interest

PointsOfInterest: TypeAlias = list[
    "capo_connect_contact_lens.types.point_of_interest.PointOfInterest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PointsOfInterest:
    import capo_connect_contact_lens.types.point_of_interest

    out: PointsOfInterest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect_contact_lens.types.point_of_interest._deserialize_json(item)
        )
    return out
