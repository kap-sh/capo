"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateExperimentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_details


class UpdateExperimentOutput(TypedDict, closed=True):
    experiment: "capo_cloudwatchomni.types.experiment_details.ExperimentDetails"
    """The updated details of the experiment."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateExperimentOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.experiment_details

    out["experiment"] = capo_cloudwatchomni.types.experiment_details.serialize_cbor(
        value["experiment"]
    )
    return out


def deserialize_cbor(data: dict) -> UpdateExperimentOutput:
    out: UpdateExperimentOutput = {}  # type: ignore[typeddict-item]
    if data.get("experiment") is not None:
        import capo_cloudwatchomni.types.experiment_details

        out["experiment"] = (
            capo_cloudwatchomni.types.experiment_details.deserialize_cbor(
                data["experiment"]
            )
        )
    else:
        raise DeserializationError("UpdateExperimentOutput.experiment required")
    return out


def redact_sensitive(value: UpdateExperimentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "experiment" in value:
        import capo_cloudwatchomni.types.experiment_details

        out["experiment"] = (
            capo_cloudwatchomni.types.experiment_details.redact_sensitive(
                value["experiment"]
            )
        )
    return out
