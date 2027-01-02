"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#StopExperimentRunInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.detail_text
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_run_id


class StopExperimentRunInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment the run belongs to."""
    run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    """The ID of the run to stop."""
    detail: NotRequired["capo_cloudwatchomni.types.detail_text.DetailText"]
    """An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors"."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopExperimentRunInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    out["runId"] = value["run_id"]
    if "detail" in value:
        out["detail"] = value["detail"]
    return out


def _redact_sensitive(value: StopExperimentRunInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "detail" in value:
        out["detail"] = "*** Sensitive Data Redacted ***"
    return out
