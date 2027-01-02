"""Generated from Smithy shape ``com.amazonaws.location#WaypointPositionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.position

WaypointPositionList: TypeAlias = list["capo_location.types.position.Position"]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointPositionList) -> list:
    import capo_location.types.position

    out: list = []
    for item in value:
        out.append(capo_location.types.position._serialize_json(item))
    return out


def _redact_sensitive(value: WaypointPositionList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
