"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_error
    import capo_fis.types.experiment_status
    import capo_fis.types.experiment_status_reason


class ExperimentState(TypedDict, closed=True):
    status: NotRequired["capo_fis.types.experiment_status.ExperimentStatus"]
    """<p>The state of the experiment.</p>"""
    reason: NotRequired[
        "capo_fis.types.experiment_status_reason.ExperimentStatusReason"
    ]
    """<p>The reason for the state.</p>"""
    error: NotRequired["capo_fis.types.experiment_error.ExperimentError"]
    """<p>The error information of the experiment when the action has <code>failed</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentState:
    out: ExperimentState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_fis.types.experiment_status

        out["status"] = capo_fis.types.experiment_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("error") is not None:
        import capo_fis.types.experiment_error

        out["error"] = capo_fis.types.experiment_error._deserialize_json(data["error"])
    return out
