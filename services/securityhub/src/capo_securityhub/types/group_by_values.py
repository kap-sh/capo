"""Generated from Smithy shape ``com.amazonaws.securityhub#GroupByValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_value

GroupByValues: TypeAlias = list["capo_securityhub.types.group_by_value.GroupByValue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupByValues:
    import capo_securityhub.types.group_by_value

    out: GroupByValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.group_by_value._deserialize_json(item))
    return out
