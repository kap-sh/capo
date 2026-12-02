"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountBulkJobReportUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn_or_identifier
    import capo_partnercentral_selling.types.bulk_report_type
    import capo_partnercentral_selling.types.catalog_identifier


class GetCustomerAccountBulkJobReportUrlRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    identifier: "capo_partnercentral_selling.types.bulk_job_arn_or_identifier.BulkJobArnOrIdentifier"
    """<p>Specifies the ARN or the identifier of the bulk job.</p>"""
    report_type: NotRequired[
        "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
    ]
    """<p>Specifies which records the report covers. If you omit this field, the report covers the records that failed.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCustomerAccountBulkJobReportUrlRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    if "report_type" in value:
        import capo_partnercentral_selling.types.bulk_report_type

        out["ReportType"] = (
            capo_partnercentral_selling.types.bulk_report_type.serialize_aws_json_1_0(
                value["report_type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountBulkJobReportUrlRequest:
    out: GetCustomerAccountBulkJobReportUrlRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("ReportType") is not None:
        import capo_partnercentral_selling.types.bulk_report_type

        out["report_type"] = (
            capo_partnercentral_selling.types.bulk_report_type.deserialize_aws_json_1_0(
                data["ReportType"]
            )
        )
    return out
