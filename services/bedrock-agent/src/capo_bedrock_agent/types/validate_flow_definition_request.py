"""Generated from Smithy shape ``com.amazonaws.bedrockagent#ValidateFlowDefinitionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_definition


class ValidateFlowDefinitionRequest(TypedDict, closed=True):
    definition: "capo_bedrock_agent.types.flow_definition.FlowDefinition"
    """<p>The definition of a flow to validate.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidateFlowDefinitionRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.flow_definition

    out["definition"] = capo_bedrock_agent.types.flow_definition.serialize_json(
        value["definition"]
    )
    return out


def redact_sensitive(value: ValidateFlowDefinitionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "definition" in value:
        out["definition"] = "*** Sensitive Data Redacted ***"
    return out
