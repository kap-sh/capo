"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.dataset_experiment_config


class ExperimentConfigDatasetMember(TypedDict, closed=True):
    dataset: (
        "capo_cloudwatchomni.types.dataset_experiment_config.DatasetExperimentConfig"
    )


ExperimentConfig: TypeAlias = ExperimentConfigDatasetMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ExperimentConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dataset" in value:
        import capo_cloudwatchomni.types.dataset_experiment_config

        return {
            "dataset": capo_cloudwatchomni.types.dataset_experiment_config._serialize_cbor(
                value["dataset"]
            )
        }
    else:
        raise SerializationError("ExperimentConfig: no variant present")


def _deserialize_cbor(data: dict) -> ExperimentConfig:
    if data.get("dataset") is not None:
        import capo_cloudwatchomni.types.dataset_experiment_config

        return {
            "dataset": capo_cloudwatchomni.types.dataset_experiment_config._deserialize_cbor(
                data["dataset"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ExperimentConfig: no recognized variant key")
