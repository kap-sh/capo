"""Generated from Smithy shape ``com.amazonaws.bedrockagent#Function``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.function_description
    import capo_bedrock_agent.types.name
    import capo_bedrock_agent.types.parameter_map
    import capo_bedrock_agent.types.require_confirmation


class Function(TypedDict, closed=True):
    name: "capo_bedrock_agent.types.name.Name"
    """<p>A name for the function.</p>"""
    description: NotRequired[
        "capo_bedrock_agent.types.function_description.FunctionDescription"
    ]
    """<p>A description of the function and its purpose.</p>"""
    parameters: NotRequired["capo_bedrock_agent.types.parameter_map.ParameterMap"]
    """<p>The parameters that the agent elicits from the user to fulfill the function.</p>"""
    require_confirmation: NotRequired[
        "capo_bedrock_agent.types.require_confirmation.RequireConfirmation"
    ]
    """<p>Contains information if user confirmation is required to invoke the function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Function) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "parameters" in value:
        import capo_bedrock_agent.types.parameter_map

        out["parameters"] = capo_bedrock_agent.types.parameter_map._serialize_json(
            value["parameters"]
        )
    if "require_confirmation" in value:
        import capo_bedrock_agent.types.require_confirmation

        out["requireConfirmation"] = (
            capo_bedrock_agent.types.require_confirmation._serialize_json(
                value["require_confirmation"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Function:
    out: Function = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parameters") is not None:
        import capo_bedrock_agent.types.parameter_map

        out["parameters"] = capo_bedrock_agent.types.parameter_map._deserialize_json(
            data["parameters"]
        )
    if data.get("requireConfirmation") is not None:
        import capo_bedrock_agent.types.require_confirmation

        out["require_confirmation"] = (
            capo_bedrock_agent.types.require_confirmation._deserialize_json(
                data["requireConfirmation"]
            )
        )
    return out
