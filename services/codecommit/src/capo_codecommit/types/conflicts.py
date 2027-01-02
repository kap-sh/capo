"""Generated from Smithy shape ``com.amazonaws.codecommit#Conflicts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.conflict

Conflicts: TypeAlias = list["capo_codecommit.types.conflict.Conflict"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Conflicts:
    import capo_codecommit.types.conflict

    out: Conflicts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.conflict._deserialize_aws_json_1_1(item))
    return out
