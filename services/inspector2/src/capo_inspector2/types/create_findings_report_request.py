"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateFindingsReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.destination
    import capo_inspector2.types.filter_criteria
    import capo_inspector2.types.report_format


class CreateFindingsReportRequest(TypedDict, closed=True):
    filter_criteria: NotRequired["capo_inspector2.types.filter_criteria.FilterCriteria"]
    """<p>The filter criteria to apply to the results of the finding report.</p>"""
    report_format: "capo_inspector2.types.report_format.ReportFormat"
    """<p>The format to generate the report in.</p>"""
    s3_destination: "capo_inspector2.types.destination.Destination"
    """<p>The Amazon S3 export destination for the report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateFindingsReportRequest) -> dict:
    out: dict = {}
    if "filter_criteria" in value:
        import capo_inspector2.types.filter_criteria

        out["filterCriteria"] = capo_inspector2.types.filter_criteria._serialize_json(
            value["filter_criteria"]
        )
    out["reportFormat"] = value["report_format"]
    import capo_inspector2.types.destination

    out["s3Destination"] = capo_inspector2.types.destination._serialize_json(
        value["s3_destination"]
    )
    return out
