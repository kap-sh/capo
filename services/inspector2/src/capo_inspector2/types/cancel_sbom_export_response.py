"""Generated from Smithy shape ``com.amazonaws.inspector2#CancelSbomExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.report_id


class CancelSbomExportResponse(TypedDict, closed=True):
    report_id: NotRequired["capo_inspector2.types.report_id.ReportId"]
    """<p>The report ID of the canceled SBOM export.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelSbomExportResponse:
    out: CancelSbomExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    return out
