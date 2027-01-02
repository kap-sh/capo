"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgentRuntimeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_lookup_id_list


class BatchGetAgentRuntimeRequest(TypedDict, closed=True):
    agent_runtime_ids: (
        "capo_workspaces.types.agent_runtime_lookup_id_list.AgentRuntimeLookupIdList"
    )
    """<p>The identifiers of the agent runtimes to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetAgentRuntimeRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_runtime_lookup_id_list

    out["AgentRuntimeIds"] = (
        capo_workspaces.types.agent_runtime_lookup_id_list._serialize_aws_json_1_1(
            value["agent_runtime_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetAgentRuntimeRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_runtime_lookup_id_list

    out["AgentRuntimeIds"] = (
        capo_workspaces.types.agent_runtime_lookup_id_list._serialize_cbor(
            value["agent_runtime_ids"]
        )
    )
    return out
