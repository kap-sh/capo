"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountBulkJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn_or_identifier
    import capo_partnercentral_selling.types.catalog_identifier


class GetCustomerAccountBulkJobRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier"
    """<p>Specifies the ARN or the identifier of the bulk job.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCustomerAccountBulkJobRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountBulkJobRequest:
    out: GetCustomerAccountBulkJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
