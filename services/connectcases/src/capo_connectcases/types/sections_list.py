"""Generated from Smithy shape ``com.amazonaws.connectcases#SectionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.section

SectionsList: TypeAlias = list["capo_connectcases.types.section.Section"]


# --- restJson1 ser/de ---
def _serialize_json(value: SectionsList) -> list:
    import capo_connectcases.types.section

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.section._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SectionsList:
    import capo_connectcases.types.section

    out: SectionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.section._deserialize_json(item))
    return out
