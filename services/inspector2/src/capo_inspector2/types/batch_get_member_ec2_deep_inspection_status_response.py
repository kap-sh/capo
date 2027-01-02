"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchGetMemberEc2DeepInspectionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state_list
    import capo_inspector2.types.member_account_ec2_deep_inspection_status_state_list


class BatchGetMemberEc2DeepInspectionStatusResponse(TypedDict, closed=True):
    account_ids: NotRequired[
        "capo_inspector2.types.member_account_ec2_deep_inspection_status_state_list.MemberAccountEc2DeepInspectionStatusStateList"
    ]
    """<p>An array of objects that provide details on the activation status of Amazon Inspector deep inspection for each of the requested accounts. </p>"""
    failed_account_ids: NotRequired[
        "capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state_list.FailedMemberAccountEc2DeepInspectionStatusStateList"
    ]
    """<p>An array of objects that provide details on any accounts that failed to activate Amazon Inspector deep inspection and why. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetMemberEc2DeepInspectionStatusResponse:
    out: BatchGetMemberEc2DeepInspectionStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountIds") is not None:
        import capo_inspector2.types.member_account_ec2_deep_inspection_status_state_list

        out["account_ids"] = (
            capo_inspector2.types.member_account_ec2_deep_inspection_status_state_list._deserialize_json(
                data["accountIds"]
            )
        )
    if data.get("failedAccountIds") is not None:
        import capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state_list

        out["failed_account_ids"] = (
            capo_inspector2.types.failed_member_account_ec2_deep_inspection_status_state_list._deserialize_json(
                data["failedAccountIds"]
            )
        )
    return out
