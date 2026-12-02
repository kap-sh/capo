"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AgentCoreEvaluationRoleConfiguration``."""

from typing_extensions import TypedDict


class AgentCoreEvaluationRoleConfiguration(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentCoreEvaluationRoleConfiguration) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> AgentCoreEvaluationRoleConfiguration:
    out: AgentCoreEvaluationRoleConfiguration = {}  # type: ignore[typeddict-item]
    return out
