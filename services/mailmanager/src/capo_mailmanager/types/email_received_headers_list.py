"""Generated from Smithy shape ``com.amazonaws.mailmanager#EmailReceivedHeadersList``."""

from typing import TypeAlias

EmailReceivedHeadersList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EmailReceivedHeadersList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EmailReceivedHeadersList:
    return [item for item in data if item is not None]
