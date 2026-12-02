"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListCustomerAccountBulkJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.customer_account_bulk_job_filter
    import capo_partnercentral_selling.types.max_results
    import capo_partnercentral_selling.types.next_token


class ListCustomerAccountBulkJobsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    filter: NotRequired[
        "capo_partnercentral_selling.types.customer_account_bulk_job_filter.CustomerAccountBulkJobFilter"
    ]
    """<p>Specifies criteria to filter the bulk jobs, such as the job identifier or status.</p>"""
    max_results: NotRequired["capo_partnercentral_selling.types.max_results.MaxResults"]
    """<p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>"""
    next_token: NotRequired["capo_partnercentral_selling.types.next_token.NextToken"]
    """<p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListCustomerAccountBulkJobsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "filter" in value:
        import capo_partnercentral_selling.types.customer_account_bulk_job_filter

        out["Filter"] = (
            capo_partnercentral_selling.types.customer_account_bulk_job_filter.serialize_aws_json_1_0(
                value["filter"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListCustomerAccountBulkJobsRequest:
    out: ListCustomerAccountBulkJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Filter") is not None:
        import capo_partnercentral_selling.types.customer_account_bulk_job_filter

        out["filter"] = (
            capo_partnercentral_selling.types.customer_account_bulk_job_filter.deserialize_aws_json_1_0(
                data["Filter"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
