"""Generated from Smithy shape ``com.amazonaws.ec2#CreateImageUsageReportResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_report_id


class CreateImageUsageReportResult(TypedDict, closed=True):
    report_id: NotRequired["capo_ec2.types.image_usage_report_id.ImageUsageReportId"]
    """<p>The ID of the report.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateImageUsageReportResult:
    out: CreateImageUsageReportResult = {}  # type: ignore[typeddict-item]
    child_report_id = el.find("reportId")
    if child_report_id is not None:
        out["report_id"] = str(child_report_id.text or "")
    return out
