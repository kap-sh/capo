"""Generated from Smithy shape ``com.amazonaws.iot#DescribeMitigationActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_arn
    import capo_iot.types.mitigation_action_id
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.mitigation_action_params
    import capo_iot.types.mitigation_action_type
    import capo_iot.types.role_arn
    import capo_iot.types.timestamp


class DescribeMitigationActionResponse(TypedDict, closed=True):
    action_name: NotRequired[
        "capo_iot.types.mitigation_action_name.MitigationActionName"
    ]
    """<p>The friendly name that uniquely identifies the mitigation action.</p>"""
    action_type: NotRequired[
        "capo_iot.types.mitigation_action_type.MitigationActionType"
    ]
    """<p>The type of mitigation action.</p>"""
    action_arn: NotRequired["capo_iot.types.mitigation_action_arn.MitigationActionArn"]
    """<p>The ARN that identifies this migration action.</p>"""
    action_id: NotRequired["capo_iot.types.mitigation_action_id.MitigationActionId"]
    """<p>A unique identifier for this action.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role used to apply this action.</p>"""
    action_params: NotRequired[
        "capo_iot.types.mitigation_action_params.MitigationActionParams"
    ]
    """<p>Parameters that control how the mitigation action is applied, specific to the type of mitigation action.</p>"""
    creation_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time when the mitigation action was added to your Amazon Web Services accounts.</p>"""
    last_modified_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time when the mitigation action was last changed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMitigationActionResponse:
    out: DescribeMitigationActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("actionType") is not None:
        import capo_iot.types.mitigation_action_type

        out["action_type"] = capo_iot.types.mitigation_action_type._deserialize_json(
            data["actionType"]
        )
    if data.get("actionArn") is not None:
        out["action_arn"] = data["actionArn"]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("actionParams") is not None:
        import capo_iot.types.mitigation_action_params

        out["action_params"] = (
            capo_iot.types.mitigation_action_params._deserialize_json(
                data["actionParams"]
            )
        )
    if data.get("creationDate") is not None:
        import capo_iot.types.timestamp

        out["creation_date"] = capo_iot.types.timestamp._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.timestamp

        out["last_modified_date"] = capo_iot.types.timestamp._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
