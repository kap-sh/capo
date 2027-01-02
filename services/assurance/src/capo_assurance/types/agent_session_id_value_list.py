"""Generated from Smithy shape ``com.amazonaws.assurance#AgentSessionIdValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.agent_session_id

AgentSessionIdValueList: TypeAlias = list[
    "capo_assurance.types.agent_session_id.AgentSessionId"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentSessionIdValueList) -> list:
    return list(value)
