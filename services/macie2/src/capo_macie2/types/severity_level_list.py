"""Generated from Smithy shape ``com.amazonaws.macie2#SeverityLevelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.severity_level

SeverityLevelList: TypeAlias = list["capo_macie2.types.severity_level.SeverityLevel"]


# --- restJson1 ser/de ---
def _serialize_json(value: SeverityLevelList) -> list:
    import capo_macie2.types.severity_level

    out: list = []
    for item in value:
        out.append(capo_macie2.types.severity_level._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SeverityLevelList:
    import capo_macie2.types.severity_level

    out: SeverityLevelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.severity_level._deserialize_json(item))
    return out
