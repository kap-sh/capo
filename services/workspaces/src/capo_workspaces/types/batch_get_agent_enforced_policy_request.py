"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgentEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_lookup_id_list


class BatchGetAgentEnforcedPolicyRequest(TypedDict, closed=True):
    policy_ids: "capo_workspaces.types.agent_enforced_policy_lookup_id_list.AgentEnforcedPolicyLookupIdList"
    """<p>The identifiers of the policies to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetAgentEnforcedPolicyRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_enforced_policy_lookup_id_list

    out["PolicyIds"] = (
        capo_workspaces.types.agent_enforced_policy_lookup_id_list._serialize_aws_json_1_1(
            value["policy_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetAgentEnforcedPolicyRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_enforced_policy_lookup_id_list

    out["PolicyIds"] = (
        capo_workspaces.types.agent_enforced_policy_lookup_id_list._serialize_cbor(
            value["policy_ids"]
        )
    )
    return out
