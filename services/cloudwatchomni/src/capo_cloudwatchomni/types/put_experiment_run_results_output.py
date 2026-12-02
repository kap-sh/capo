"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#PutExperimentRunResultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_write_result_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_run_id


class PutExperimentRunResultsOutput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment the run belongs to."""
    run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    """The ID of the run the cases were reported for."""
    case_writes: "capo_cloudwatchomni.types.case_write_result_list.CaseWriteResultList"
    """One entry for each reported case, with the status the service derived from its scores and the run's rule."""
    run_created: "bool"
    """Whether this call created the run."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutExperimentRunResultsOutput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    out["runId"] = value["run_id"]
    import capo_cloudwatchomni.types.case_write_result_list

    out["caseWrites"] = capo_cloudwatchomni.types.case_write_result_list.serialize_cbor(
        value["case_writes"]
    )
    out["runCreated"] = value["run_created"]
    return out


def deserialize_cbor(data: dict) -> PutExperimentRunResultsOutput:
    out: PutExperimentRunResultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    else:
        out["run_id"] = ""
    if data.get("caseWrites") is not None:
        import capo_cloudwatchomni.types.case_write_result_list

        out["case_writes"] = (
            capo_cloudwatchomni.types.case_write_result_list.deserialize_cbor(
                data["caseWrites"]
            )
        )
    else:
        out["case_writes"] = []
    if data.get("runCreated") is not None:
        out["run_created"] = data["runCreated"]
    else:
        out["run_created"] = False
    return out
