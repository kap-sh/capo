"""Generated from Smithy shape ``com.amazonaws.applicationcostprofiler#DeleteReportDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_applicationcostprofiler.types.report_id


class DeleteReportDefinitionRequest(TypedDict, closed=True):
    report_id: "capo_applicationcostprofiler.types.report_id.ReportId"
    """<p>Required. ID of the report to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteReportDefinitionRequest) -> dict:
    out: dict = {}
    return out
