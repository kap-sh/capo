"""Generated from Smithy shape ``com.amazonaws.workmail#Members``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.member

Members: TypeAlias = list["capo_workmail.types.member.Member"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Members:
    import capo_workmail.types.member

    out: Members = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.member._deserialize_aws_json_1_1(item))
    return out
