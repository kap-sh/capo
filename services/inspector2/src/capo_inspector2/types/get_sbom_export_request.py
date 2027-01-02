"""Generated from Smithy shape ``com.amazonaws.inspector2#GetSbomExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.report_id


class GetSbomExportRequest(TypedDict, closed=True):
    report_id: "capo_inspector2.types.report_id.ReportId"
    """<p>The report ID of the SBOM export to get details for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSbomExportRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    return out
