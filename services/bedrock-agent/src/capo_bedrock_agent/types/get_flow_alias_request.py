"""Generated from Smithy shape ``com.amazonaws.bedrockagent#GetFlowAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_alias_identifier
    import capo_bedrock_agent.types.flow_identifier


class GetFlowAliasRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow that the alias belongs to.</p>"""
    alias_identifier: (
        "capo_bedrock_agent.types.flow_alias_identifier.FlowAliasIdentifier"
    )
    """<p>The unique identifier of the alias for which to retrieve information.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFlowAliasRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetFlowAliasRequest:
    out: GetFlowAliasRequest = {}  # type: ignore[typeddict-item]
    if data.get("flowIdentifier") is not None:
        out["flow_identifier"] = data["flowIdentifier"]
    else:
        out["flow_identifier"] = ""
    if data.get("aliasIdentifier") is not None:
        out["alias_identifier"] = data["aliasIdentifier"]
    else:
        out["alias_identifier"] = ""
    return out
