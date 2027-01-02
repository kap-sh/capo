"""Generated from Smithy shape ``com.amazonaws.workmail#Users``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.user

Users: TypeAlias = list["capo_workmail.types.user.User"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Users:
    import capo_workmail.types.user

    out: Users = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.user._deserialize_aws_json_1_1(item))
    return out
