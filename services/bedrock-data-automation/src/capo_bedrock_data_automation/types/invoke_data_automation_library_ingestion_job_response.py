"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#InvokeDataAutomationLibraryIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.data_automation_library_ingestion_job_arn


class InvokeDataAutomationLibraryIngestionJobResponse(TypedDict, closed=True):
    job_arn: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_ingestion_job_arn.DataAutomationLibraryIngestionJobArn"
    ]
    """ARN of the DataAutomationLibraryIngestionJob"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeDataAutomationLibraryIngestionJobResponse:
    out: InvokeDataAutomationLibraryIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    return out
