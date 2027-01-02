"""Generated from Smithy shape ``com.amazonaws.datazone#PolicyGrantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.policy_grant_member

PolicyGrantList: TypeAlias = list[
    "capo_datazone.types.policy_grant_member.PolicyGrantMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyGrantList:
    import capo_datazone.types.policy_grant_member

    out: PolicyGrantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.policy_grant_member._deserialize_json(item))
    return out
