"""Generated from Smithy shape ``com.amazonaws.applicationcostprofiler#PutReportDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_applicationcostprofiler.types.format
    import capo_applicationcostprofiler.types.report_description
    import capo_applicationcostprofiler.types.report_frequency
    import capo_applicationcostprofiler.types.report_id
    import capo_applicationcostprofiler.types.s3_location


class PutReportDefinitionRequest(TypedDict, closed=True):
    report_id: "capo_applicationcostprofiler.types.report_id.ReportId"
    """<p>Required. ID of the report. You can choose any valid string matching the pattern for the ID.</p>"""
    report_description: (
        "capo_applicationcostprofiler.types.report_description.ReportDescription"
    )
    """<p>Required. Description of the report.</p>"""
    report_frequency: (
        "capo_applicationcostprofiler.types.report_frequency.ReportFrequency"
    )
    """<p>Required. The cadence to generate the report.</p>"""
    format: "capo_applicationcostprofiler.types.format.Format"
    """<p>Required. The format to use for the generated report.</p>"""
    destination_s3_location: "capo_applicationcostprofiler.types.s3_location.S3Location"
    """<p>Required. Amazon Simple Storage Service (Amazon S3) location where Application Cost Profiler uploads the report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutReportDefinitionRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    out["reportDescription"] = value["report_description"]
    import capo_applicationcostprofiler.types.report_frequency

    out["reportFrequency"] = (
        capo_applicationcostprofiler.types.report_frequency._serialize_json(
            value["report_frequency"]
        )
    )
    import capo_applicationcostprofiler.types.format

    out["format"] = capo_applicationcostprofiler.types.format._serialize_json(
        value["format"]
    )
    import capo_applicationcostprofiler.types.s3_location

    out["destinationS3Location"] = (
        capo_applicationcostprofiler.types.s3_location._serialize_json(
            value["destination_s3_location"]
        )
    )
    return out
