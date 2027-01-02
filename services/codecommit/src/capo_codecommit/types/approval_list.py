"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.approval

ApprovalList: TypeAlias = list["capo_codecommit.types.approval.Approval"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApprovalList:
    import capo_codecommit.types.approval

    out: ApprovalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.approval._deserialize_aws_json_1_1(item))
    return out
