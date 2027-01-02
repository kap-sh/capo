"""Generated from Smithy shape ``com.amazonaws.codedeploy#AutoRollbackEvent``."""

from typing import Literal, TypeAlias, cast

AutoRollbackEvent: TypeAlias = Literal[
    "DEPLOYMENT_FAILURE",
    "DEPLOYMENT_STOP_ON_ALARM",
    "DEPLOYMENT_STOP_ON_REQUEST",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoRollbackEvent) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AutoRollbackEvent:
    return cast(AutoRollbackEvent, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoRollbackEvent) -> str:
    return value


def _deserialize_cbor(data: str) -> AutoRollbackEvent:
    return cast(AutoRollbackEvent, data)
