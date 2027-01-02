"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateApprovalPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.applicable_to
    import capo_quicksight.types.approval_group_list
    import capo_quicksight.types.asset_type_list
    import capo_quicksight.types.governed_action_list
    import capo_quicksight.types.policy_description
    import capo_quicksight.types.policy_id
    import capo_quicksight.types.policy_name


class CreateApprovalPolicyRequest(TypedDict, closed=True):
    policy_id: "capo_quicksight.types.policy_id.PolicyId"
    """<p>The unique identifier to assign to the approval policy. You cannot change this value after you create the policy.</p>"""
    name: "capo_quicksight.types.policy_name.PolicyName"
    """<p>The name of the approval policy.</p>"""
    description: NotRequired[
        "capo_quicksight.types.policy_description.PolicyDescription"
    ]
    """<p>A description of the approval policy.</p>"""
    actions: "capo_quicksight.types.governed_action_list.GovernedActionList"
    """<p>The list of governed actions that trigger the approval workflow.</p>"""
    asset_types: "capo_quicksight.types.asset_type_list.AssetTypeList"
    """<p>The list of asset types that the approval policy applies to.</p>"""
    applicable_to: "capo_quicksight.types.applicable_to.ApplicableTo"
    """<p>The scoping configuration that determines who the approval policy applies to.</p>"""
    approval_groups: "capo_quicksight.types.approval_group_list.ApprovalGroupList"
    """<p>The list of group ARNs whose members can approve requests.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateApprovalPolicyRequest) -> dict:
    out: dict = {}
    out["PolicyId"] = value["policy_id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_quicksight.types.governed_action_list

    out["Actions"] = capo_quicksight.types.governed_action_list._serialize_json(
        value["actions"]
    )
    import capo_quicksight.types.asset_type_list

    out["AssetTypes"] = capo_quicksight.types.asset_type_list._serialize_json(
        value["asset_types"]
    )
    import capo_quicksight.types.applicable_to

    out["ApplicableTo"] = capo_quicksight.types.applicable_to._serialize_json(
        value["applicable_to"]
    )
    import capo_quicksight.types.approval_group_list

    out["ApprovalGroups"] = capo_quicksight.types.approval_group_list._serialize_json(
        value["approval_groups"]
    )
    return out
