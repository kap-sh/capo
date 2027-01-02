"""Generated from Smithy shape ``com.amazonaws.datasync#AgentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datasync.types.agent_list_entry

AgentList: TypeAlias = list["capo_datasync.types.agent_list_entry.AgentListEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentList:
    import capo_datasync.types.agent_list_entry

    out: AgentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datasync.types.agent_list_entry._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgentList:
    import capo_datasync.types.agent_list_entry

    out: AgentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datasync.types.agent_list_entry._deserialize_cbor(item))
    return out
