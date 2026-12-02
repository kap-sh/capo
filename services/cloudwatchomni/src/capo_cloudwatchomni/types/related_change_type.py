"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RelatedChangeType``."""

from typing import Literal, TypeAlias, cast

"""The kind of a related change."""
RelatedChangeType: TypeAlias = Literal[
    "DEPLOY",
    "CONFIG_CHANGE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RelatedChangeType) -> str:
    return value


def deserialize_cbor(data: str) -> RelatedChangeType:
    return cast(RelatedChangeType, data)
