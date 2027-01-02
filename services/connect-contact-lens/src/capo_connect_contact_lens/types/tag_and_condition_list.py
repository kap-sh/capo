"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#TagAndConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.tag_condition

TagAndConditionList: TypeAlias = list[
    "capo_connect_contact_lens.types.tag_condition.TagCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TagAndConditionList) -> list:
    import capo_connect_contact_lens.types.tag_condition

    out: list = []
    for item in value:
        out.append(capo_connect_contact_lens.types.tag_condition._serialize_json(item))
    return out
