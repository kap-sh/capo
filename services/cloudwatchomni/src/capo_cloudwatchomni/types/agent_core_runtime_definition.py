"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AgentCoreRuntimeDefinition``."""

from typing_extensions import TypedDict


class AgentCoreRuntimeDefinition(TypedDict, closed=True):
    runtime_arn: "str"
    """The ARN of the AgentCore Runtime. Each run specifies one of its endpoints."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentCoreRuntimeDefinition) -> dict:
    out: dict = {}
    out["runtimeArn"] = value["runtime_arn"]
    return out


def _deserialize_cbor(data: dict) -> AgentCoreRuntimeDefinition:
    out: AgentCoreRuntimeDefinition = {}  # type: ignore[typeddict-item]
    if data.get("runtimeArn") is not None:
        out["runtime_arn"] = data["runtimeArn"]
    else:
        out["runtime_arn"] = ""
    return out
