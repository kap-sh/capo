"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentCaseSummary``."""

from typing_extensions import NotRequired, TypedDict


class ExperimentCaseSummary(TypedDict, closed=True):
    cases_total: NotRequired["int"]
    """The total number of cases in the run."""
    cases_reported: NotRequired["int"]
    """The number of cases reported so far."""
    cases_done: NotRequired["int"]
    """The number of cases that have reached a final status."""
    passed: NotRequired["int"]
    """The number of cases with status PASSED."""
    failed: NotRequired["int"]
    """The number of cases with status FAILED."""
    completed: NotRequired["int"]
    """The number of cases with status COMPLETED."""
    target_error: NotRequired["int"]
    """The number of cases with status TARGET_ERROR."""
    timed_out: NotRequired["int"]
    """The number of cases with status TIMED_OUT."""
    not_scored: NotRequired["int"]
    """The number of cases with status NOT_SCORED."""
    not_run: NotRequired["int"]
    """The number of cases with status NOT_RUN, including cases that were never reported."""
    pass_rate: NotRequired["float"]
    """The share of cases that passed, from 0 to 1. Present only for runs with a rule."""
    not_scored_rate: NotRequired["float"]
    """The share of cases with no score, from 0 to 1."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExperimentCaseSummary:
    out: ExperimentCaseSummary = {}  # type: ignore[typeddict-item]
    if data.get("casesTotal") is not None:
        out["cases_total"] = data["casesTotal"]
    if data.get("casesReported") is not None:
        out["cases_reported"] = data["casesReported"]
    if data.get("casesDone") is not None:
        out["cases_done"] = data["casesDone"]
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    if data.get("failed") is not None:
        out["failed"] = data["failed"]
    if data.get("completed") is not None:
        out["completed"] = data["completed"]
    if data.get("targetError") is not None:
        out["target_error"] = data["targetError"]
    if data.get("timedOut") is not None:
        out["timed_out"] = data["timedOut"]
    if data.get("notScored") is not None:
        out["not_scored"] = data["notScored"]
    if data.get("notRun") is not None:
        out["not_run"] = data["notRun"]
    if data.get("passRate") is not None:
        out["pass_rate"] = float(data["passRate"])
    if data.get("notScoredRate") is not None:
        out["not_scored_rate"] = float(data["notScoredRate"])
    return out
