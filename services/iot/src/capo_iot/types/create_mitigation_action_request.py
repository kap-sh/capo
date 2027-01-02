"""Generated from Smithy shape ``com.amazonaws.iot#CreateMitigationActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.mitigation_action_params
    import capo_iot.types.role_arn
    import capo_iot.types.tag_list


class CreateMitigationActionRequest(TypedDict, closed=True):
    action_name: "capo_iot.types.mitigation_action_name.MitigationActionName"
    """<p>A friendly name for the action. Choose a friendly name that accurately describes the action (for example, <code>EnableLoggingAction</code>).</p>"""
    role_arn: "capo_iot.types.role_arn.RoleArn"
    """<p>The ARN of the IAM role that is used to apply the mitigation action.</p>"""
    action_params: "capo_iot.types.mitigation_action_params.MitigationActionParams"
    """<p>Defines the type of action and the parameters for that action.</p>"""
    tags: NotRequired["capo_iot.types.tag_list.TagList"]
    """<p>Metadata that can be used to manage the mitigation action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMitigationActionRequest) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    import capo_iot.types.mitigation_action_params

    out["actionParams"] = capo_iot.types.mitigation_action_params._serialize_json(
        value["action_params"]
    )
    if "tags" in value:
        import capo_iot.types.tag_list

        out["tags"] = capo_iot.types.tag_list._serialize_json(value["tags"])
    return out
