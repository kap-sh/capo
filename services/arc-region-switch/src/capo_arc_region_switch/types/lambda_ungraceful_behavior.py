"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#LambdaUngracefulBehavior``."""

from typing import Literal, TypeAlias, cast

LambdaUngracefulBehavior: TypeAlias = Literal["skip",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LambdaUngracefulBehavior) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> LambdaUngracefulBehavior:
    return cast(LambdaUngracefulBehavior, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LambdaUngracefulBehavior) -> str:
    return value


def _deserialize_cbor(data: str) -> LambdaUngracefulBehavior:
    return cast(LambdaUngracefulBehavior, data)
