"""Generated from Smithy shape ``com.amazonaws.inspector2#FailedMemberAccountEc2DeepInspectionStatusStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state

FailedMemberAccountEc2DeepInspectionStatusStateList: TypeAlias = list[
    "capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state.FailedMemberAccountEc2DeepInspectionStatusState"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> FailedMemberAccountEc2DeepInspectionStatusStateList:
    import capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state

    out: FailedMemberAccountEc2DeepInspectionStatusStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state._deserialize_json(
                item
            )
        )
    return out
