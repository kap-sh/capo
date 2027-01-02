"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentType``."""

from typing import Literal, TypeAlias, cast

"""The type of an experiment, which determines what its runs test the target against. More types may be added in the future."""
ExperimentType: TypeAlias = Literal["DATASET",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentType) -> str:
    return value


def _deserialize_cbor(data: str) -> ExperimentType:
    return cast(ExperimentType, data)
