"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetExperimentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_details


class GetExperimentOutput(TypedDict, closed=True):
    experiment: "capo_cloudwatchomni.types.experiment_details.ExperimentDetails"
    """The details of the experiment, including its run count and latest run."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetExperimentOutput:
    out: GetExperimentOutput = {}  # type: ignore[typeddict-item]
    if data.get("experiment") is not None:
        import capo_cloudwatchomni.types.experiment_details

        out["experiment"] = (
            capo_cloudwatchomni.types.experiment_details._deserialize_cbor(
                data["experiment"]
            )
        )
    else:
        raise DeserializationError("GetExperimentOutput.experiment required")
    return out


def _redact_sensitive(value: GetExperimentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "experiment" in value:
        import capo_cloudwatchomni.types.experiment_details

        out["experiment"] = (
            capo_cloudwatchomni.types.experiment_details._redact_sensitive(
                value["experiment"]
            )
        )
    return out
