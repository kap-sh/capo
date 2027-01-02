"""Generated from Smithy shape ``com.amazonaws.securityhub#GroupByResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_result

GroupByResults: TypeAlias = list["capo_securityhub.types.group_by_result.GroupByResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupByResults:
    import capo_securityhub.types.group_by_result

    out: GroupByResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.group_by_result._deserialize_json(item))
    return out
