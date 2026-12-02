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
def serialize_aws_json_1_0(value: GetOpportunityBulkJobReportUrlRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["JobId"] = value["job_id"]
    import capo_partnercentral_selling.types.bulk_file_format

    out["ReportFormat"] = (
        capo_partnercentral_selling.types.bulk_file_format.serialize_aws_json_1_0(
            value["report_format"]
        )
    )
    if "report_type" in value:
        import capo_partnercentral_selling.types.bulk_report_type

        out["ReportType"] = (
            capo_partnercentral_selling.types.bulk_report_type.serialize_aws_json_1_0(
                value["report_type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetOpportunityBulkJobReportUrlRequest:
    out: GetOpportunityBulkJobReportUrlRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    else:
        out["job_id"] = ""
    if data.get("ReportFormat") is not None:
        import capo_partnercentral_selling.types.bulk_file_format

        out["report_format"] = (
            capo_partnercentral_selling.types.bulk_file_format.deserialize_aws_json_1_0(
                data["ReportFormat"]
            )
        )
    else:
        import typing

        out["report_format"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat", ""
        )
    if data.get("ReportType") is not None:
        import capo_partnercentral_selling.types.bulk_report_type

        out["report_type"] = (
            capo_partnercentral_selling.types.bulk_report_type.deserialize_aws_json_1_0(
                data["ReportType"]
            )
        )
    return out
