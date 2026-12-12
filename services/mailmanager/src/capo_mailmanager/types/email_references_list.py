"""Generated from Smithy shape ``com.amazonaws.mailmanager#EmailReferencesList``."""

from typing import TypeAlias

EmailReferencesList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EmailReferencesList) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> EmailReferencesList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EmailReferencesList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> EmailReferencesList:
    return [item for item in data if item is not None]
