"""Generated from Smithy shape ``com.amazonaws.sesv2#GetDeliverabilityTestReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.report_id


class GetDeliverabilityTestReportRequest(TypedDict, closed=True):
    report_id: "capo_sesv2.types.report_id.ReportId"
    """<p>A unique string that identifies the predictive inbox placement test.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDeliverabilityTestReportRequest) -> dict:
    out: dict = {}
    return out
