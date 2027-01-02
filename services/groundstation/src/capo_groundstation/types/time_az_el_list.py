"""Generated from Smithy shape ``com.amazonaws.groundstation#TimeAzElList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.time_az_el

TimeAzElList: TypeAlias = list["capo_groundstation.types.time_az_el.TimeAzEl"]


# --- restJson1 ser/de ---
def _serialize_json(value: TimeAzElList) -> list:
    import capo_groundstation.types.time_az_el

    out: list = []
    for item in value:
        out.append(capo_groundstation.types.time_az_el._serialize_json(item))
    return out
