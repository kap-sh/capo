"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#PutExperimentRunResultsInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.experiment_case_result_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.reported_run_info


class PutExperimentRunResultsInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment the run belongs to."""
    run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    """The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token."""
    run: NotRequired["capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo"]
    """The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present."""
    results: (
        "capo_cloudwatchomni.types.experiment_case_result_list.ExperimentCaseResultList"
    )
    """The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutExperimentRunResultsInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    out["runId"] = value["run_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "run" in value:
        import capo_cloudwatchomni.types.reported_run_info

        out["run"] = capo_cloudwatchomni.types.reported_run_info.serialize_cbor(
            value["run"]
        )
    import capo_cloudwatchomni.types.experiment_case_result_list

    out["results"] = (
        capo_cloudwatchomni.types.experiment_case_result_list.serialize_cbor(
            value["results"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> PutExperimentRunResultsInput:
    out: PutExperimentRunResultsInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    else:
        out["run_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("run") is not None:
        import capo_cloudwatchomni.types.reported_run_info

        out["run"] = capo_cloudwatchomni.types.reported_run_info.deserialize_cbor(
            data["run"]
        )
    if data.get("results") is not None:
        import capo_cloudwatchomni.types.experiment_case_result_list

        out["results"] = (
            capo_cloudwatchomni.types.experiment_case_result_list.deserialize_cbor(
                data["results"]
            )
        )
    else:
        out["results"] = []
    return out


def redact_sensitive(value: PutExperimentRunResultsInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "run" in value:
        import capo_cloudwatchomni.types.reported_run_info

        out["run"] = capo_cloudwatchomni.types.reported_run_info.redact_sensitive(
            value["run"]
        )
    if "results" in value:
        import capo_cloudwatchomni.types.experiment_case_result_list

        out["results"] = (
            capo_cloudwatchomni.types.experiment_case_result_list.redact_sensitive(
                value["results"]
            )
        )
    return out
