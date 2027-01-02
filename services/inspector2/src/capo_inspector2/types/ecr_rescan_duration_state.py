"""Generated from Smithy shape ``com.amazonaws.inspector2#EcrRescanDurationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.ecr_pull_date_rescan_duration
    import capo_inspector2.types.ecr_pull_date_rescan_mode
    import capo_inspector2.types.ecr_rescan_duration
    import capo_inspector2.types.ecr_rescan_duration_status


class EcrRescanDurationState(TypedDict, closed=True):
    rescan_duration: NotRequired[
        "capo_inspector2.types.ecr_rescan_duration.EcrRescanDuration"
    ]
    """<p>The rescan duration configured for image push date. </p>"""
    status: NotRequired[
        "capo_inspector2.types.ecr_rescan_duration_status.EcrRescanDurationStatus"
    ]
    """<p>The status of changes to the ECR automated re-scan duration.</p>"""
    updated_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>A timestamp representing when the last time the ECR scan duration setting was changed.</p>"""
    pull_date_rescan_duration: NotRequired[
        "capo_inspector2.types.ecr_pull_date_rescan_duration.EcrPullDateRescanDuration"
    ]
    """<p>The rescan duration configured for image pull date.</p>"""
    pull_date_rescan_mode: NotRequired[
        "capo_inspector2.types.ecr_pull_date_rescan_mode.EcrPullDateRescanMode"
    ]
    """<p>The pull date for the re-scan mode.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EcrRescanDurationState:
    out: EcrRescanDurationState = {}  # type: ignore[typeddict-item]
    if data.get("rescanDuration") is not None:
        out["rescan_duration"] = data["rescanDuration"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("updatedAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["updated_at"] = capo_inspector2.types.date_time_timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("pullDateRescanDuration") is not None:
        out["pull_date_rescan_duration"] = data["pullDateRescanDuration"]
    if data.get("pullDateRescanMode") is not None:
        out["pull_date_rescan_mode"] = data["pullDateRescanMode"]
    return out
