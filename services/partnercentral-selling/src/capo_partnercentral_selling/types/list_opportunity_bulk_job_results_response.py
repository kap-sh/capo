"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListOpportunityBulkJobResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_result_list


class ListOpportunityBulkJobResultsResponse(TypedDict, closed=True):
    results: "capo_partnercentral_selling.types.bulk_job_result_list.BulkJobResultList"
    """<p>The outcome of each record in the bulk job.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListOpportunityBulkJobResultsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.bulk_job_result_list

    out["Results"] = (
        capo_partnercentral_selling.types.bulk_job_result_list.serialize_aws_json_1_0(
            value["results"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListOpportunityBulkJobResultsResponse:
    out: ListOpportunityBulkJobResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_partnercentral_selling.types.bulk_job_result_list

        out["results"] = (
            capo_partnercentral_selling.types.bulk_job_result_list.deserialize_aws_json_1_0(
                data["Results"]
            )
        )
    else:
        out["results"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
