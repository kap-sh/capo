"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#OutputSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.custom_output_status


class OutputSegment(TypedDict, closed=True):
    custom_output_status: NotRequired[
        "capo_bedrock_data_automation_runtime.types.custom_output_status.CustomOutputStatus"
    ]
    """Status of blueprint match"""
    custom_output: NotRequired["str"]
    """Custom output response"""
    standard_output: NotRequired["str"]
    """Standard output response"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OutputSegment:
    out: OutputSegment = {}  # type: ignore[typeddict-item]
    if data.get("customOutputStatus") is not None:
        import capo_bedrock_data_automation_runtime.types.custom_output_status

        out["custom_output_status"] = (
            capo_bedrock_data_automation_runtime.types.custom_output_status._deserialize_aws_json_1_1(
                data["customOutputStatus"]
            )
        )
    if data.get("customOutput") is not None:
        out["custom_output"] = data["customOutput"]
    if data.get("standardOutput") is not None:
        out["standard_output"] = data["standardOutput"]
    return out
