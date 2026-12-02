"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListCustomerAccountBulkJobResultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn_or_identifier
    import capo_partnercentral_selling.types.bulk_record_status
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.max_results
    import capo_partnercentral_selling.types.next_token


class ListCustomerAccountBulkJobResultsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier"
    """<p>Specifies the ARN or the identifier of the bulk job.</p>"""
    status: NotRequired[
        "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
    ]
    """<p>Filters the results to records with the specified outcome. If you omit this field, records with all outcomes are returned.</p>"""
    max_results: NotRequired["capo_partnercentral_selling.types.max_results.MaxResults"]
    """<p>Specifies the maximum number of results to return in a single call. Use this value together with <code>NextToken</code> to control pagination.</p>"""
    next_token: NotRequired["capo_partnercentral_selling.types.next_token.NextToken"]
    """<p>Specifies the token for the next page of results. Use the <code>NextToken</code> value from a previous response to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListCustomerAccountBulkJobResultsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    if "status" in value:
        import capo_partnercentral_selling.types.bulk_record_status

        out["Status"] = (
            capo_partnercentral_selling.types.bulk_record_status.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListCustomerAccountBulkJobResultsRequest:
    out: ListCustomerAccountBulkJobResultsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_record_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_record_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
