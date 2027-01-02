"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#DisassociateModeEnum``."""

from typing import Literal, TypeAlias

DisassociateModeEnum: TypeAlias = Literal[
    "FORCE",
    "NO_FORCE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateModeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateModeEnum) -> str:
    return value
