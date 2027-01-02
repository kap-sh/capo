"""Generated from Smithy shape ``com.amazonaws.iot#MitigationAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_id
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.mitigation_action_params
    import capo_iot.types.role_arn


class MitigationAction(TypedDict, closed=True):
    name: NotRequired["capo_iot.types.mitigation_action_name.MitigationActionName"]
    """<p>A user-friendly name for the mitigation action.</p>"""
    id: NotRequired["capo_iot.types.mitigation_action_id.MitigationActionId"]
    """<p>A unique identifier for the mitigation action.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The IAM role ARN used to apply this mitigation action.</p>"""
    action_params: NotRequired[
        "capo_iot.types.mitigation_action_params.MitigationActionParams"
    ]
    """<p>The set of parameters for this mitigation action. The parameters vary, depending on the kind of action you apply.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MitigationAction:
    out: MitigationAction = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("actionParams") is not None:
        import capo_iot.types.mitigation_action_params

        out["action_params"] = (
            capo_iot.types.mitigation_action_params._deserialize_json(
                data["actionParams"]
            )
        )
    return out
