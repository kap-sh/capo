"""Generated from Smithy shape ``com.amazonaws.ssoadmin#CreatePermissionSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.duration
    import capo_sso_admin.types.instance_arn
    import capo_sso_admin.types.permission_set_description
    import capo_sso_admin.types.permission_set_name
    import capo_sso_admin.types.relay_state
    import capo_sso_admin.types.tag_list


class CreatePermissionSetRequest(TypedDict, closed=True):
    name: "capo_sso_admin.types.permission_set_name.PermissionSetName"
    """<p>The name of the <a>PermissionSet</a>.</p>"""
    description: NotRequired[
        "capo_sso_admin.types.permission_set_description.PermissionSetDescription"
    ]
    """<p>The description of the <a>PermissionSet</a>.</p>"""
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the IAM Identity Center instance under which the operation will be executed. For more information about ARNs, see <a href="/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    session_duration: NotRequired["capo_sso_admin.types.duration.Duration"]
    """<p>The length of time that the application user sessions are valid in the ISO-8601 standard.</p>"""
    relay_state: NotRequired["capo_sso_admin.types.relay_state.RelayState"]
    """<p>Used to redirect users within the application during the federation authentication process.</p>"""
    tags: NotRequired["capo_sso_admin.types.tag_list.TagList"]
    """<p>The tags to attach to the new <a>PermissionSet</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePermissionSetRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["InstanceArn"] = value["instance_arn"]
    if "session_duration" in value:
        out["SessionDuration"] = value["session_duration"]
    if "relay_state" in value:
        out["RelayState"] = value["relay_state"]
    if "tags" in value:
        import capo_sso_admin.types.tag_list

        out["Tags"] = capo_sso_admin.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
