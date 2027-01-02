"""Generated from Smithy shape ``com.amazonaws.location#LineString``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.position

LineString: TypeAlias = list["capo_location.types.position.Position"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LineString:
    import capo_location.types.position

    out: LineString = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.position._deserialize_json(item))
    return out


def _redact_sensitive(value: LineString) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
