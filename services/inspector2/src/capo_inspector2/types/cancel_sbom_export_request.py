"""Generated from Smithy shape ``com.amazonaws.inspector2#CancelSbomExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.report_id


class CancelSbomExportRequest(TypedDict, closed=True):
    report_id: "capo_inspector2.types.report_id.ReportId"
    """<p>The report ID of the SBOM export to cancel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelSbomExportRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    return out
