"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetExperimentRunOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_details


class GetExperimentRunOutput(TypedDict, closed=True):
    run: "capo_cloudwatchomni.types.experiment_run_details.ExperimentRunDetails"
    """The details of the run in its current state."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetExperimentRunOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.experiment_run_details

    out["run"] = capo_cloudwatchomni.types.experiment_run_details.serialize_cbor(
        value["run"]
    )
    return out


def deserialize_cbor(data: dict) -> GetExperimentRunOutput:
    out: GetExperimentRunOutput = {}  # type: ignore[typeddict-item]
    if data.get("run") is not None:
        import capo_cloudwatchomni.types.experiment_run_details

        out["run"] = capo_cloudwatchomni.types.experiment_run_details.deserialize_cbor(
            data["run"]
        )
    else:
        raise DeserializationError("GetExperimentRunOutput.run required")
    return out


def redact_sensitive(value: GetExperimentRunOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "run" in value:
        import capo_cloudwatchomni.types.experiment_run_details

        out["run"] = capo_cloudwatchomni.types.experiment_run_details.redact_sensitive(
            value["run"]
        )
    return out
