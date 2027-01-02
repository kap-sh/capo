"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DeleteHarnessEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_endpoint


class DeleteHarnessEndpointResponse(TypedDict, closed=True):
    endpoint: "capo_bedrock_agentcore_control.types.harness_endpoint.HarnessEndpoint"
    """<p>The endpoint that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteHarnessEndpointResponse:
    out: DeleteHarnessEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("endpoint") is not None:
        import capo_bedrock_agentcore_control.types.harness_endpoint

        out["endpoint"] = (
            capo_bedrock_agentcore_control.types.harness_endpoint._deserialize_json(
                data["endpoint"]
            )
        )
    else:
        raise DeserializationError("DeleteHarnessEndpointResponse.endpoint required")
    return out
