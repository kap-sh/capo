"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateHarnessResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness


class CreateHarnessResponse(TypedDict, closed=True):
    harness: "capo_bedrock_agentcore_control.types.harness.Harness"
    """<p>The harness that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateHarnessResponse:
    out: CreateHarnessResponse = {}  # type: ignore[typeddict-item]
    if data.get("harness") is not None:
        import capo_bedrock_agentcore_control.types.harness

        out["harness"] = capo_bedrock_agentcore_control.types.harness._deserialize_json(
            data["harness"]
        )
    else:
        raise DeserializationError("CreateHarnessResponse.harness required")
    return out


def _redact_sensitive(value: CreateHarnessResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "harness" in value:
        import capo_bedrock_agentcore_control.types.harness

        out["harness"] = capo_bedrock_agentcore_control.types.harness._redact_sensitive(
            value["harness"]
        )
    return out
