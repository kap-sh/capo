"""Generated from Smithy shape ``com.amazonaws.continuum#CodeScanSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.scan_failure_stage
    import capo_continuum.types.scan_origin
    import capo_continuum.types.scan_run_failure_message
    import capo_continuum.types.scan_run_id
    import capo_continuum.types.scan_status


class CodeScanSummary(TypedDict, closed=True):
    scan_run_id: "capo_continuum.types.scan_run_id.ScanRunId"
    """<p>The identifier of the scan Run.</p>"""
    status: "capo_continuum.types.scan_status.ScanStatus"
    """<p>The current status of the resource.</p>"""
    origin: "capo_continuum.types.scan_origin.ScanOrigin"
    """<p>The origin.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>The completed At.</p>"""
    failure_message: NotRequired[
        "capo_continuum.types.scan_run_failure_message.ScanRunFailureMessage"
    ]
    """<p>The failure Message.</p>"""
    failure_stage: NotRequired[
        "capo_continuum.types.scan_failure_stage.ScanFailureStage"
    ]
    """<p>The failure Stage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeScanSummary:
    out: CodeScanSummary = {}  # type: ignore[typeddict-item]
    if data.get("scanRunId") is not None:
        out["scan_run_id"] = data["scanRunId"]
    else:
        out["scan_run_id"] = ""
    if data.get("status") is not None:
        import capo_continuum.types.scan_status

        out["status"] = capo_continuum.types.scan_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_continuum.types.scan_status.ScanStatus", "")
    if data.get("origin") is not None:
        import capo_continuum.types.scan_origin

        out["origin"] = capo_continuum.types.scan_origin._deserialize_json(
            data["origin"]
        )
    else:
        import typing

        out["origin"] = typing.cast("capo_continuum.types.scan_origin.ScanOrigin", "")
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("completedAt") is not None:
        import datetime

        out["completed_at"] = datetime.datetime.fromisoformat(
            data["completedAt"].replace("Z", "+00:00")
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    if data.get("failureStage") is not None:
        import capo_continuum.types.scan_failure_stage

        out["failure_stage"] = (
            capo_continuum.types.scan_failure_stage._deserialize_json(
                data["failureStage"]
            )
        )
    return out
