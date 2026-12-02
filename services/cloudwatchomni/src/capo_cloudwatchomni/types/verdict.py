"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Verdict``."""

from typing import Literal, TypeAlias, cast

"""The outcome of checking a run against its rule. Runs with a rule only."""
Verdict: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "DID_NOT_FINISH",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Verdict) -> str:
    return value


def deserialize_cbor(data: str) -> Verdict:
    return cast(Verdict, data)
