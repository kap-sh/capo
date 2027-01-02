"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateMembershipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_id
    import capo_securityagent.types.application_id
    import capo_securityagent.types.membership_config
    import capo_securityagent.types.membership_id
    import capo_securityagent.types.membership_type


class CreateMembershipRequest(TypedDict, closed=True):
    application_id: "capo_securityagent.types.application_id.ApplicationId"
    """<p>The unique identifier of the application that contains the agent space.</p>"""
    agent_space_id: "capo_securityagent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the agent space to grant access to.</p>"""
    membership_id: "capo_securityagent.types.membership_id.MembershipId"
    """<p>The unique identifier for the membership.</p>"""
    member_type: "capo_securityagent.types.membership_type.MembershipType"
    """<p>The type of member. Use USER for an individual user or GROUP for an IAM Identity Center group. All members of a group have access to the agent space.</p>"""
    config: NotRequired["capo_securityagent.types.membership_config.MembershipConfig"]
    """<p>The configuration for the membership, such as the user role.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMembershipRequest) -> dict:
    out: dict = {}
    out["applicationId"] = value["application_id"]
    out["agentSpaceId"] = value["agent_space_id"]
    out["membershipId"] = value["membership_id"]
    import capo_securityagent.types.membership_type

    out["memberType"] = capo_securityagent.types.membership_type._serialize_json(
        value["member_type"]
    )
    if "config" in value:
        import capo_securityagent.types.membership_config

        out["config"] = capo_securityagent.types.membership_config._serialize_json(
            value["config"]
        )
    return out
