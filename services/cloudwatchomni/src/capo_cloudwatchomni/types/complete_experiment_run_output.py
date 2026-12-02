"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CompleteExperimentRunOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_details


class CompleteExperimentRunOutput(TypedDict, closed=True):
    run: "capo_cloudwatchomni.types.experiment_run_details.ExperimentRunDetails"
    """The details of the completed run, with its summary, evaluator metrics, and its verdict when it has a rule."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CompleteExperimentRunOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.experiment_run_details

    out["run"] = capo_cloudwatchomni.types.experiment_run_details.serialize_cbor(
        value["run"]
    )
    return out


def deserialize_cbor(data: dict) -> CompleteExperimentRunOutput:
    out: CompleteExperimentRunOutput = {}  # type: ignore[typeddict-item]
    if data.get("run") is not None:
        import capo_cloudwatchomni.types.experiment_run_details

        out["run"] = capo_cloudwatchomni.types.experiment_run_details.deserialize_cbor(
            data["run"]
        )
    else:
        raise DeserializationError("CompleteExperimentRunOutput.run required")
    return out


def redact_sensitive(value: CompleteExperimentRunOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "run" in value:
        import capo_cloudwatchomni.types.experiment_run_details

        out["run"] = capo_cloudwatchomni.types.experiment_run_details.redact_sensitive(
            value["run"]
        )
    return out
