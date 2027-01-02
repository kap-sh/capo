"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#GetBlueprintOptimizationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint_optimization_job_status
    import capo_bedrock_data_automation.types.blueprint_optimization_output_configuration


class GetBlueprintOptimizationStatusResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_bedrock_data_automation.types.blueprint_optimization_job_status.BlueprintOptimizationJobStatus"
    ]
    """Job Status."""
    error_type: NotRequired["str"]
    """Error Type."""
    error_message: NotRequired["str"]
    """Error Message."""
    output_configuration: NotRequired[
        "capo_bedrock_data_automation.types.blueprint_optimization_output_configuration.BlueprintOptimizationOutputConfiguration"
    ]
    """Output configuration."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBlueprintOptimizationStatusResponse:
    out: GetBlueprintOptimizationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_bedrock_data_automation.types.blueprint_optimization_job_status

        out["status"] = (
            capo_bedrock_data_automation.types.blueprint_optimization_job_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("errorType") is not None:
        out["error_type"] = data["errorType"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("outputConfiguration") is not None:
        import capo_bedrock_data_automation.types.blueprint_optimization_output_configuration

        out["output_configuration"] = (
            capo_bedrock_data_automation.types.blueprint_optimization_output_configuration._deserialize_json(
                data["outputConfiguration"]
            )
        )
    return out
