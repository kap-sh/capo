"""Generated from Smithy shape ``com.amazonaws.workmail#Groups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.group

Groups: TypeAlias = list["capo_workmail.types.group.Group"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Groups:
    import capo_workmail.types.group

    out: Groups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.group._deserialize_aws_json_1_1(item))
    return out
