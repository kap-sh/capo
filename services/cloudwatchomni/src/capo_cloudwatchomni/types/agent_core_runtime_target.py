"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AgentCoreRuntimeTarget``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.request_template


class AgentCoreRuntimeTarget(TypedDict, closed=True):
    endpoint_arn: "str"
    """The ARN of the runtime endpoint. Must belong to the experiment's runtimeArn."""
    request_template: NotRequired[
        "capo_cloudwatchomni.types.request_template.RequestTemplate"
    ]
    """The request sent to the agent for each turn, in the AgentCore datasetExecutionConfig format: a JSON object containing exactly one {{turn.input}} as a complete string value. The AgentCore default is {"prompt":"{{turn.input}}"}. An invalid template fails with a ValidationException."""
    version: NotRequired["str"]
    """The runtime version the endpoint pointed to. For hosted runs, output only and resolved when the run starts. Optional for reported runs."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentCoreRuntimeTarget) -> dict:
    out: dict = {}
    out["endpointArn"] = value["endpoint_arn"]
    if "request_template" in value:
        out["requestTemplate"] = value["request_template"]
    if "version" in value:
        out["version"] = value["version"]
    return out


def _deserialize_cbor(data: dict) -> AgentCoreRuntimeTarget:
    out: AgentCoreRuntimeTarget = {}  # type: ignore[typeddict-item]
    if data.get("endpointArn") is not None:
        out["endpoint_arn"] = data["endpointArn"]
    else:
        out["endpoint_arn"] = ""
    if data.get("requestTemplate") is not None:
        out["request_template"] = data["requestTemplate"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out


def _redact_sensitive(value: AgentCoreRuntimeTarget) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request_template" in value:
        out["request_template"] = "*** Sensitive Data Redacted ***"
    return out
