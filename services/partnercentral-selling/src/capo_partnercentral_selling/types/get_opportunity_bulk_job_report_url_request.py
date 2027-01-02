"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetOpportunityBulkJobReportUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_file_format
    import capo_partnercentral_selling.types.bulk_job_id
    import capo_partnercentral_selling.types.bulk_report_type
    import capo_partnercentral_selling.types.catalog_identifier


class GetOpportunityBulkJobReportUrlRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    job_id: "capo_partnercentral_selling.types.bulk_job_id.BulkJobId"
    """<p>Specifies the identifier of the bulk job.</p>"""
    report_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat"
    """<p>Specifies the format of the report. The only supported value is <code>CSV</code>.</p>"""
    report_type: NotRequired[
        "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
    ]
    """<p>Specifies which records the report covers. If you omit this field, the report covers the records that failed. <code>ALL_RECORDS</code> isn't supported yet, and a request for it fails with a <code>ValidationException</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetOpportunityBulkJobReportUrlRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["JobId"] = value["job_id"]
    import capo_partnercentral_selling.types.bulk_file_format

    out["ReportFormat"] = (
        capo_partnercentral_selling.types.bulk_file_format._serialize_aws_json_1_0(
            value["report_format"]
        )
    )
    if "report_type" in value:
        import capo_partnercentral_selling.types.bulk_report_type

        out["ReportType"] = (
            capo_partnercentral_selling.types.bulk_report_type._serialize_aws_json_1_0(
                value["report_type"]
            )
        )
    return out
