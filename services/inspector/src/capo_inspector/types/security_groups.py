"""Generated from Smithy shape ``com.amazonaws.inspector#SecurityGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.security_group

SecurityGroups: TypeAlias = list["capo_inspector.types.security_group.SecurityGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityGroups:
    import capo_inspector.types.security_group

    out: SecurityGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.security_group._deserialize_aws_json_1_1(item))
    return out
