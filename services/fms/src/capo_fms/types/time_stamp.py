"""Generated from Smithy shape ``com.amazonaws.fms#TimeStamp``."""

import datetime
from typing import TypeAlias

TimeStamp: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeStamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_aws_json_1_1(data: float) -> TimeStamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TimeStamp) -> TimeStamp:
    return value


def _deserialize_cbor(data: TimeStamp) -> TimeStamp:
    return data
