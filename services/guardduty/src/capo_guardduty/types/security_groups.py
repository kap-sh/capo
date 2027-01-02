"""Generated from Smithy shape ``com.amazonaws.guardduty#SecurityGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.security_group

SecurityGroups: TypeAlias = list["capo_guardduty.types.security_group.SecurityGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecurityGroups:
    import capo_guardduty.types.security_group

    out: SecurityGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.security_group._deserialize_json(item))
    return out
