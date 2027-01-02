"""Generated from Smithy shape ``com.amazonaws.pinpointemail#IspPlacements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.isp_placement

IspPlacements: TypeAlias = list["capo_pinpoint_email.types.isp_placement.IspPlacement"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IspPlacements:
    import capo_pinpoint_email.types.isp_placement

    out: IspPlacements = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_email.types.isp_placement._deserialize_json(item))
    return out
