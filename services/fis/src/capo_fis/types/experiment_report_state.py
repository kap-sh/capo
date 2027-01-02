"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_error
    import capo_fis.types.experiment_report_reason
    import capo_fis.types.experiment_report_status


class ExperimentReportState(TypedDict, closed=True):
    status: NotRequired[
        "capo_fis.types.experiment_report_status.ExperimentReportStatus"
    ]
    """<p>The state of the experiment report generation.</p>"""
    reason: NotRequired[
        "capo_fis.types.experiment_report_reason.ExperimentReportReason"
    ]
    """<p>The reason for the state of the experiment report generation.</p>"""
    error: NotRequired["capo_fis.types.experiment_report_error.ExperimentReportError"]
    """<p>The error information of the experiment when the experiment report generation has failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentReportState:
    out: ExperimentReportState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_fis.types.experiment_report_status

        out["status"] = capo_fis.types.experiment_report_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("error") is not None:
        import capo_fis.types.experiment_report_error

        out["error"] = capo_fis.types.experiment_report_error._deserialize_json(
            data["error"]
        )
    return out
