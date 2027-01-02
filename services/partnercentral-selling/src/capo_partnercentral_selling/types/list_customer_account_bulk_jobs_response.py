"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListCustomerAccountBulkJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_account_bulk_job_summary_list
    import capo_partnercentral_selling.types.next_token


class ListCustomerAccountBulkJobsResponse(TypedDict, closed=True):
    items: "capo_partnercentral_selling.types.customer_account_bulk_job_summary_list.CustomerAccountBulkJobSummaryList"
    """<p>The bulk jobs that match the request.</p>"""
    next_token: NotRequired["capo_partnercentral_selling.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. This value is absent when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCustomerAccountBulkJobsResponse:
    out: ListCustomerAccountBulkJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_partnercentral_selling.types.customer_account_bulk_job_summary_list

        out["items"] = (
            capo_partnercentral_selling.types.customer_account_bulk_job_summary_list._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
