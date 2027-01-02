"""Generated from Smithy shape ``com.amazonaws.workspaces#Application``."""

from typing import Literal, TypeAlias

Application: TypeAlias = Literal[
    "Microsoft_Office_2016",
    "Microsoft_Office_2019",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Application) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Application) -> str:
    return value
