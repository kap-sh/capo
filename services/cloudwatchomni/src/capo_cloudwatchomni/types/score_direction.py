"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ScoreDirection``."""

from typing import Literal, TypeAlias, cast

"""Whether a higher or a lower score is better for an evaluator."""
ScoreDirection: TypeAlias = Literal[
    "HIGHER_IS_BETTER",
    "LOWER_IS_BETTER",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ScoreDirection) -> str:
    return value


def _deserialize_cbor(data: str) -> ScoreDirection:
    return cast(ScoreDirection, data)
