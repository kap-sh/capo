"""Generated from Smithy shape ``com.amazonaws.inspector2#CancelFindingsReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.report_id


class CancelFindingsReportRequest(TypedDict, closed=True):
    report_id: "capo_inspector2.types.report_id.ReportId"
    """<p>The ID of the report to be canceled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelFindingsReportRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    return out
