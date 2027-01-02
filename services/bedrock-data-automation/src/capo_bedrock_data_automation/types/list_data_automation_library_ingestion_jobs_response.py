"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#ListDataAutomationLibraryIngestionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.data_automation_library_ingestion_job_summaries
    import capo_bedrock_data_automation.types.next_token


class ListDataAutomationLibraryIngestionJobsResponse(TypedDict, closed=True):
    jobs: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_ingestion_job_summaries.DataAutomationLibraryIngestionJobSummaries"
    ]
    """List of data automation library ingestion jobs"""
    next_token: NotRequired["capo_bedrock_data_automation.types.next_token.NextToken"]
    """Pagination token for retrieving the next set of results"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataAutomationLibraryIngestionJobsResponse:
    out: ListDataAutomationLibraryIngestionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_bedrock_data_automation.types.data_automation_library_ingestion_job_summaries

        out["jobs"] = (
            capo_bedrock_data_automation.types.data_automation_library_ingestion_job_summaries._deserialize_json(
                data["jobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
