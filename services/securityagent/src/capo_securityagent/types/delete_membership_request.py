"""Generated from Smithy shape ``com.amazonaws.securityagent#DeleteMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id
    import capo_securityagent.types.application_id
    import capo_securityagent.types.membership_id
    import capo_securityagent.types.membership_type


class DeleteMembershipRequest(TypedDict, closed=True):
    application_id: "capo_securityagent.types.application_id.ApplicationId"
    """<p>The unique identifier of the application that contains the agent space.</p>"""
    agent_space_id: "capo_securityagent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the agent space to revoke access from.</p>"""
    membership_id: "capo_securityagent.types.membership_id.MembershipId"
    """<p>The unique identifier of the membership to delete.</p>"""
    member_type: NotRequired["capo_securityagent.types.membership_type.MembershipType"]
    """<p>The type of member to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteMembershipRequest) -> dict:
    out: dict = {}
    out["applicationId"] = value["application_id"]
    out["agentSpaceId"] = value["agent_space_id"]
    out["membershipId"] = value["membership_id"]
    if "member_type" in value:
        import capo_securityagent.types.membership_type

        out["memberType"] = capo_securityagent.types.membership_type._serialize_json(
            value["member_type"]
        )
    return out
