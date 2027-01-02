"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#NeptuneUngracefulBehavior``."""

from typing import Literal, TypeAlias, cast

NeptuneUngracefulBehavior: TypeAlias = Literal["failover",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NeptuneUngracefulBehavior) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> NeptuneUngracefulBehavior:
    return cast(NeptuneUngracefulBehavior, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NeptuneUngracefulBehavior) -> str:
    return value


def _deserialize_cbor(data: str) -> NeptuneUngracefulBehavior:
    return cast(NeptuneUngracefulBehavior, data)
