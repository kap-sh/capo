"""Generated from Smithy shape ``com.amazonaws.mailmanager#EmailReplyToList``."""

from typing import TypeAlias

EmailReplyToList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EmailReplyToList) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> EmailReplyToList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EmailReplyToList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> EmailReplyToList:
    return [item for item in data if item is not None]
