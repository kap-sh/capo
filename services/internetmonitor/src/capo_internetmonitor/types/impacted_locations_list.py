"""Generated from Smithy shape ``com.amazonaws.internetmonitor#ImpactedLocationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.impacted_location

ImpactedLocationsList: TypeAlias = list[
    "capo_internetmonitor.types.impacted_location.ImpactedLocation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ImpactedLocationsList:
    import capo_internetmonitor.types.impacted_location

    out: ImpactedLocationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_internetmonitor.types.impacted_location.deserialize_json(item))
    return out
