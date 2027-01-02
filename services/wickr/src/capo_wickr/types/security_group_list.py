"""Generated from Smithy shape ``com.amazonaws.wickr#SecurityGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.security_group

SecurityGroupList: TypeAlias = list["capo_wickr.types.security_group.SecurityGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityGroupList:
    import capo_wickr.types.security_group

    out: SecurityGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.security_group._deserialize_json(item))
    return out
