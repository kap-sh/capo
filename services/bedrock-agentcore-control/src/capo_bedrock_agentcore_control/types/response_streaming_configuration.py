"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ResponseStreamingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.max_events_per_invocation


class ResponseStreamingConfiguration(TypedDict, closed=True):
    max_events_per_invocation: NotRequired[
        "capo_bedrock_agentcore_control.types.max_events_per_invocation.MaxEventsPerInvocation"
    ]
    """<p>Specifies the maximum number of response events that the gateway sends to the interceptor in one invocation. The interceptor's output for the first batch determines the status code and headers of the response. The gateway ignores the status code and headers that the interceptor returns for later batches.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResponseStreamingConfiguration) -> dict:
    out: dict = {}
    if "max_events_per_invocation" in value:
        out["maxEventsPerInvocation"] = value["max_events_per_invocation"]
    return out


def _deserialize_json(data: dict) -> ResponseStreamingConfiguration:
    out: ResponseStreamingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("maxEventsPerInvocation") is not None:
        out["max_events_per_invocation"] = data["maxEventsPerInvocation"]
    return out
