"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthVitalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.health_vital

HealthVitalList: TypeAlias = list["capo_sesv2.types.health_vital.HealthVital"]


# --- restJson1 ser/de ---
def serialize_json(value: HealthVitalList) -> list:
    import capo_sesv2.types.health_vital

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.health_vital.serialize_json(item))
    return out


def deserialize_json(data: list) -> HealthVitalList:
    import capo_sesv2.types.health_vital

    out: HealthVitalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.health_vital.deserialize_json(item))
    return out
