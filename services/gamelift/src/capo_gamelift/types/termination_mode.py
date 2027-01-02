"""Generated from Smithy shape ``com.amazonaws.gamelift#TerminationMode``."""

from typing import Literal, TypeAlias

TerminationMode: TypeAlias = Literal[
    "TRIGGER_ON_PROCESS_TERMINATE",
    "FORCE_TERMINATE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TerminationMode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TerminationMode) -> str:
    return value
