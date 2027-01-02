"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentActionState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_action_status
    import capo_fis.types.experiment_action_status_reason


class ExperimentActionState(TypedDict, closed=True):
    status: NotRequired[
        "capo_fis.types.experiment_action_status.ExperimentActionStatus"
    ]
    """<p>The state of the action.</p>"""
    reason: NotRequired[
        "capo_fis.types.experiment_action_status_reason.ExperimentActionStatusReason"
    ]
    """<p>The reason for the state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentActionState:
    out: ExperimentActionState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_fis.types.experiment_action_status

        out["status"] = capo_fis.types.experiment_action_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
