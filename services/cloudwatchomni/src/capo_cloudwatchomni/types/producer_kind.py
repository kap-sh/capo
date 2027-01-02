"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ProducerKind``."""

from typing import Literal, TypeAlias, cast

"""The kind of producer that reported a run. Reported runs only."""
ProducerKind: TypeAlias = Literal[
    "SDK",
    "CUSTOM",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProducerKind) -> str:
    return value


def _deserialize_cbor(data: str) -> ProducerKind:
    return cast(ProducerKind, data)
