"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetResourcePermissionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.arn
    import capo_ssm_sap.types.permission_action_type


class GetResourcePermissionInput(TypedDict, closed=True):
    action_type: NotRequired[
        "capo_ssm_sap.types.permission_action_type.PermissionActionType"
    ]
    """<p/>"""
    resource_arn: "capo_ssm_sap.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcePermissionInput) -> dict:
    out: dict = {}
    if "action_type" in value:
        import capo_ssm_sap.types.permission_action_type

        out["ActionType"] = capo_ssm_sap.types.permission_action_type._serialize_json(
            value["action_type"]
        )
    out["ResourceArn"] = value["resource_arn"]
    return out
