"""Generated from Smithy shape ``com.amazonaws.location#PositionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.position

PositionList: TypeAlias = list["capo_location.types.position.Position"]


# --- restJson1 ser/de ---
def _serialize_json(value: PositionList) -> list:
    import capo_location.types.position

    out: list = []
    for item in value:
        out.append(capo_location.types.position._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PositionList:
    import capo_location.types.position

    out: PositionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.position._deserialize_json(item))
    return out


def _redact_sensitive(value: PositionList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
