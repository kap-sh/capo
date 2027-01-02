"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DatasetSourceType``."""

from typing import Literal, TypeAlias, cast

"""Where a run's dataset comes from."""
DatasetSourceType: TypeAlias = Literal[
    "AGENTCORE",
    "FILE",
    "OTHER",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DatasetSourceType) -> str:
    return value


def _deserialize_cbor(data: str) -> DatasetSourceType:
    return cast(DatasetSourceType, data)
