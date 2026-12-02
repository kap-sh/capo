"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloBudgetUnit``."""

from typing import Literal, TypeAlias, cast

"""The unit an error budget is counted in."""
SloBudgetUnit: TypeAlias = Literal[
    "EVENTS",
    "PERIODS",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloBudgetUnit) -> str:
    return value


def deserialize_cbor(data: str) -> SloBudgetUnit:
    return cast(SloBudgetUnit, data)
