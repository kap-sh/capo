"""Generated from Smithy shape ``com.amazonaws.cloud9#UpdateEnvironmentMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_id
    import capo_cloud9.types.member_permissions
    import capo_cloud9.types.user_arn


class UpdateEnvironmentMembershipRequest(TypedDict, closed=True):
    environment_id: "capo_cloud9.types.environment_id.EnvironmentId"
    """<p>The ID of the environment for the environment member whose settings you want to change.</p>"""
    user_arn: "capo_cloud9.types.user_arn.UserArn"
    """<p>The Amazon Resource Name (ARN) of the environment member whose settings you want to change.</p>"""
    permissions: "capo_cloud9.types.member_permissions.MemberPermissions"
    """<p>The replacement type of environment member permissions you want to associate with this environment member. Available values include:</p> <ul> <li> <p> <code>read-only</code>: Has read-only access to the environment.</p> </li> <li> <p> <code>read-write</code>: Has read-write access to the environment.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateEnvironmentMembershipRequest) -> dict:
    out: dict = {}
    out["environmentId"] = value["environment_id"]
    out["userArn"] = value["user_arn"]
    import capo_cloud9.types.member_permissions

    out["permissions"] = capo_cloud9.types.member_permissions._serialize_aws_json_1_1(
        value["permissions"]
    )
    return out
