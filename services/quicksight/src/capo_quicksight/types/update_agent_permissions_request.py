"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAgentPermissionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agent_id
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.update_agent_permissions_request_grant_permissions_list
    import capo_quicksight.types.update_agent_permissions_request_revoke_permissions_list


class UpdateAgentPermissionsRequest(TypedDict, closed=True):
    agent_id: "capo_quicksight.types.agent_id.AgentId"
    """<p>The unique identifier for the agent.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the agent.</p>"""
    grant_permissions: NotRequired[
        "capo_quicksight.types.update_agent_permissions_request_grant_permissions_list.UpdateAgentPermissionsRequestGrantPermissionsList"
    ]
    """<p>The resource permissions that you want to grant on the agent.</p>"""
    revoke_permissions: NotRequired[
        "capo_quicksight.types.update_agent_permissions_request_revoke_permissions_list.UpdateAgentPermissionsRequestRevokePermissionsList"
    ]
    """<p>The resource permissions that you want to revoke from the agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentPermissionsRequest) -> dict:
    out: dict = {}
    if "grant_permissions" in value:
        import capo_quicksight.types.update_agent_permissions_request_grant_permissions_list

        out["GrantPermissions"] = (
            capo_quicksight.types.update_agent_permissions_request_grant_permissions_list._serialize_json(
                value["grant_permissions"]
            )
        )
    if "revoke_permissions" in value:
        import capo_quicksight.types.update_agent_permissions_request_revoke_permissions_list

        out["RevokePermissions"] = (
            capo_quicksight.types.update_agent_permissions_request_revoke_permissions_list._serialize_json(
                value["revoke_permissions"]
            )
        )
    return out
