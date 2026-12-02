"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListOpportunityBulkJobResultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_id
    import capo_partnercentral_selling.types.bulk_record_status
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.page_size


class ListOpportunityBulkJobResultsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    max_results: NotRequired["capo_partnercentral_selling.types.page_size.PageSize"]
    """<p>Specifies the maximum number of results to return in a single call.</p> <p>Default: 20</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token used to retrieve the next set of results in subsequent calls. This token is included in the response only if there are additional result pages available.</p>"""
    job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
    """<p>Specifies the identifier of the bulk job.</p>"""
    status: NotRequired[
        "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
    ]
    """<p>Filters the results to records with this status.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListOpportunityBulkJobResultsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["JobId"] = value["job_id"]
    if "status" in value:
        import capo_partnercentral_selling.types.bulk_record_status

        out["Status"] = (
            capo_partnercentral_selling.types.bulk_record_status.serialize_aws_json_1_0(
                value["status"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListOpportunityBulkJobResultsRequest:
    out: ListOpportunityBulkJobResultsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_record_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_record_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
