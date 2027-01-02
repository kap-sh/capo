"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ListDataIngestionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.data_ingestion_job_summaries
    import capo_lookoutequipment.types.next_token


class ListDataIngestionJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lookoutequipment.types.next_token.NextToken"]
    """<p> An opaque pagination token indicating where to continue the listing of data ingestion jobs. </p>"""
    data_ingestion_job_summaries: NotRequired[
        "capo_lookoutequipment.types.data_ingestion_job_summaries.DataIngestionJobSummaries"
    ]
    """<p>Specifies information about the specific data ingestion job, including dataset name and status. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListDataIngestionJobsResponse:
    out: ListDataIngestionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DataIngestionJobSummaries") is not None:
        import capo_lookoutequipment.types.data_ingestion_job_summaries

        out["data_ingestion_job_summaries"] = (
            capo_lookoutequipment.types.data_ingestion_job_summaries._deserialize_aws_json_1_0(
                data["DataIngestionJobSummaries"]
            )
        )
    return out
