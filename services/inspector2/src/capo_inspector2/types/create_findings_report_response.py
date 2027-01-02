"""Generated from Smithy shape ``com.amazonaws.inspector2#CreateFindingsReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.report_id


class CreateFindingsReportResponse(TypedDict, closed=True):
    report_id: NotRequired["capo_inspector2.types.report_id.ReportId"]
    """<p>The ID of the report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFindingsReportResponse:
    out: CreateFindingsReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    return out
