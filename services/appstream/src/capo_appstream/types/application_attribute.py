"""Generated from Smithy shape ``com.amazonaws.appstream#ApplicationAttribute``."""

from typing import Literal, TypeAlias

ApplicationAttribute: TypeAlias = Literal[
    "LAUNCH_PARAMETERS",
    "WORKING_DIRECTORY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationAttribute) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationAttribute) -> str:
    return value
