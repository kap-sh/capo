"""Generated from Smithy shape ``com.amazonaws.connecthealth#SectionNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.base_section_name

SectionNameList: TypeAlias = list[
    "capo_connecthealth.types.base_section_name.BaseSectionName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SectionNameList) -> list:
    import capo_connecthealth.types.base_section_name

    out: list = []
    for item in value:
        out.append(capo_connecthealth.types.base_section_name._serialize_json(item))
    return out
