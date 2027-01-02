"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListCustomerAccountBulkJobResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_result_list
    import capo_partnercentral_selling.types.next_token


class ListCustomerAccountBulkJobResultsResponse(TypedDict, closed=True):
    results: "capo_partnercentral_selling.types.bulk_job_result_list.BulkJobResultList"
    """<p>The outcome of each record in the bulk job.</p>"""
    next_token: NotRequired["capo_partnercentral_selling.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCustomerAccountBulkJobResultsResponse:
    out: ListCustomerAccountBulkJobResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_partnercentral_selling.types.bulk_job_result_list

        out["results"] = (
            capo_partnercentral_selling.types.bulk_job_result_list._deserialize_aws_json_1_0(
                data["Results"]
            )
        )
    else:
        out["results"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
