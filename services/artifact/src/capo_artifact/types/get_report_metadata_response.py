"""Generated from Smithy shape ``com.amazonaws.artifact#GetReportMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.report_detail


class GetReportMetadataResponse(TypedDict, closed=True):
    report_details: NotRequired["capo_artifact.types.report_detail.ReportDetail"]
    """<p>Report resource detail.</p>"""


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> GetReportMetadataResponse:
    out: GetReportMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportDetails") is not None:
        import capo_artifact.types.report_detail

        out["report_details"] = capo_artifact.types.report_detail.deserialize_json(
            data["reportDetails"]
        )
    return out
