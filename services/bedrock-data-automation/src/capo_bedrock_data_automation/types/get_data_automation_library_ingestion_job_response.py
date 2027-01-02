"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#GetDataAutomationLibraryIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.data_automation_library_ingestion_job


class GetDataAutomationLibraryIngestionJobResponse(TypedDict, closed=True):
    job: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_ingestion_job.DataAutomationLibraryIngestionJob"
    ]
    """Contains the information of a library ingestion job"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataAutomationLibraryIngestionJobResponse:
    out: GetDataAutomationLibraryIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_bedrock_data_automation.types.data_automation_library_ingestion_job

        out["job"] = (
            capo_bedrock_data_automation.types.data_automation_library_ingestion_job._deserialize_json(
                data["job"]
            )
        )
    return out
