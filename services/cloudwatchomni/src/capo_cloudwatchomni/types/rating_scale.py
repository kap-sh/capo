"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RatingScale``."""

from typing import Literal, TypeAlias, cast

"""The kind of result an evaluator produces."""
RatingScale: TypeAlias = Literal[
    "NUMERIC",
    "CATEGORICAL",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RatingScale) -> str:
    return value


def _deserialize_cbor(data: str) -> RatingScale:
    return cast(RatingScale, data)
