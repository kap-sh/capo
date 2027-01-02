"""Generated from Smithy shape ``com.amazonaws.ssmsap#PutResourcePermissionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.arn
    import capo_ssm_sap.types.permission_action_type


class PutResourcePermissionInput(TypedDict, closed=True):
    action_type: "capo_ssm_sap.types.permission_action_type.PermissionActionType"
    """<p/>"""
    source_resource_arn: "capo_ssm_sap.types.arn.Arn"
    """<p/>"""
    resource_arn: "capo_ssm_sap.types.arn.Arn"
    """<p/>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutResourcePermissionInput) -> dict:
    out: dict = {}
    import capo_ssm_sap.types.permission_action_type

    out["ActionType"] = capo_ssm_sap.types.permission_action_type._serialize_json(
        value["action_type"]
    )
    out["SourceResourceArn"] = value["source_resource_arn"]
    out["ResourceArn"] = value["resource_arn"]
    return out
