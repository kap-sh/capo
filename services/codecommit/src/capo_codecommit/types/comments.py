"""Generated from Smithy shape ``com.amazonaws.codecommit#Comments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.comment

Comments: TypeAlias = list["capo_codecommit.types.comment.Comment"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Comments:
    import capo_codecommit.types.comment

    out: Comments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.comment._deserialize_aws_json_1_1(item))
    return out
