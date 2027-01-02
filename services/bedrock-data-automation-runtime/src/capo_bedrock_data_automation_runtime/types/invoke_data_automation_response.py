"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#InvokeDataAutomationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.output_configuration
    import capo_bedrock_data_automation_runtime.types.output_segment_list
    import capo_bedrock_data_automation_runtime.types.semantic_modality


class InvokeDataAutomationResponse(TypedDict, closed=True):
    output_configuration: NotRequired[
        "capo_bedrock_data_automation_runtime.types.output_configuration.OutputConfiguration"
    ]
    """Output configuration"""
    semantic_modality: (
        "capo_bedrock_data_automation_runtime.types.semantic_modality.SemanticModality"
    )
    """Detected semantic modality"""
    output_segments: "capo_bedrock_data_automation_runtime.types.output_segment_list.OutputSegmentList"
    """List of outputs for each logical sub-doc"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvokeDataAutomationResponse:
    out: InvokeDataAutomationResponse = {}  # type: ignore[typeddict-item]
    if data.get("outputConfiguration") is not None:
        import capo_bedrock_data_automation_runtime.types.output_configuration

        out["output_configuration"] = (
            capo_bedrock_data_automation_runtime.types.output_configuration._deserialize_aws_json_1_1(
                data["outputConfiguration"]
            )
        )
    if data.get("semanticModality") is not None:
        import capo_bedrock_data_automation_runtime.types.semantic_modality

        out["semantic_modality"] = (
            capo_bedrock_data_automation_runtime.types.semantic_modality._deserialize_aws_json_1_1(
                data["semanticModality"]
            )
        )
    else:
        import typing

        out["semantic_modality"] = typing.cast(
            "capo_bedrock_data_automation_runtime.types.semantic_modality.SemanticModality",
            "",
        )
    if data.get("outputSegments") is not None:
        import capo_bedrock_data_automation_runtime.types.output_segment_list

        out["output_segments"] = (
            capo_bedrock_data_automation_runtime.types.output_segment_list._deserialize_aws_json_1_1(
                data["outputSegments"]
            )
        )
    else:
        out["output_segments"] = []
    return out
