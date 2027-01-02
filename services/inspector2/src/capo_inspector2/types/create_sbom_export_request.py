"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateSbomExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.destination
    import capo_inspector2.types.resource_filter_criteria
    import capo_inspector2.types.sbom_report_format


class CreateSbomExportRequest(TypedDict, closed=True):
    resource_filter_criteria: NotRequired[
        "capo_inspector2.types.resource_filter_criteria.ResourceFilterCriteria"
    ]
    """<p>The resource filter criteria for the software bill of materials (SBOM) report.</p>"""
    report_format: "capo_inspector2.types.sbom_report_format.SbomReportFormat"
    """<p>The output format for the software bill of materials (SBOM) report.</p>"""
    s3_destination: "capo_inspector2.types.destination.Destination"
    """<p>Contains details of the Amazon S3 bucket and KMS key used to export findings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSbomExportRequest) -> dict:
    out: dict = {}
    if "resource_filter_criteria" in value:
        import capo_inspector2.types.resource_filter_criteria

        out["resourceFilterCriteria"] = (
            capo_inspector2.types.resource_filter_criteria._serialize_json(
                value["resource_filter_criteria"]
            )
        )
    out["reportFormat"] = value["report_format"]
    import capo_inspector2.types.destination

    out["s3Destination"] = capo_inspector2.types.destination._serialize_json(
        value["s3_destination"]
    )
    return out
