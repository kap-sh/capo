"""Generated from Smithy shape ``com.amazonaws.apigateway#DeploymentCanarySettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.boolean
    import capo_api_gateway.types.double
    import capo_api_gateway.types.map_of_string_to_string


class DeploymentCanarySettings(TypedDict, closed=True):
    percent_traffic: "capo_api_gateway.types.double.Double"
    """<p>The percentage (0.0-100.0) of traffic routed to the canary deployment.</p>"""
    stage_variable_overrides: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>A stage variable overrides used for the canary release deployment. They can override existing stage variables or add new stage variables for the canary release deployment. These stage variables are represented as a string-to-string map between stage variable names and their values.</p>"""
    use_stage_cache: "capo_api_gateway.types.boolean.Boolean"
    """<p>A Boolean flag to indicate whether the canary release deployment uses the stage cache or not.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentCanarySettings) -> dict:
    out: dict = {}
    out["percentTraffic"] = (
        "NaN"
        if value.get("percent_traffic", 0) != value.get("percent_traffic", 0)
        else "Infinity"
        if value.get("percent_traffic", 0) == float("inf")
        else "-Infinity"
        if value.get("percent_traffic", 0) == float("-inf")
        else value.get("percent_traffic", 0)
    )
    if "stage_variable_overrides" in value:
        import capo_api_gateway.types.map_of_string_to_string

        out["stageVariableOverrides"] = (
            capo_api_gateway.types.map_of_string_to_string._serialize_json(
                value["stage_variable_overrides"]
            )
        )
    out["useStageCache"] = value.get("use_stage_cache", False)
    return out
