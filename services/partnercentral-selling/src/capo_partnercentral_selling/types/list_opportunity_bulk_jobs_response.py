"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListOpportunityBulkJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary_list


class ListOpportunityBulkJobsResponse(TypedDict, closed=True):
    opportunity_bulk_job_summaries: "capo_partnercentral_selling.types.opportunity_bulk_job_summary_list.OpportunityBulkJobSummaryList"
    """<p>The bulk jobs that match the request, newest first.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListOpportunityBulkJobsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.opportunity_bulk_job_summary_list

    out["OpportunityBulkJobSummaries"] = (
        capo_partnercentral_selling.types.opportunity_bulk_job_summary_list.serialize_aws_json_1_0(
            value["opportunity_bulk_job_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListOpportunityBulkJobsResponse:
    out: ListOpportunityBulkJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("OpportunityBulkJobSummaries") is not None:
        import capo_partnercentral_selling.types.opportunity_bulk_job_summary_list

        out["opportunity_bulk_job_summaries"] = (
            capo_partnercentral_selling.types.opportunity_bulk_job_summary_list.deserialize_aws_json_1_0(
                data["OpportunityBulkJobSummaries"]
            )
        )
    else:
        out["opportunity_bulk_job_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
