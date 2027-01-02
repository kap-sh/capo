"""Generated from Smithy shape ``com.amazonaws.directoryservice#CreateLogSubscriptionResult``."""

from typing_extensions import TypedDict


class CreateLogSubscriptionResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateLogSubscriptionResult:
    out: CreateLogSubscriptionResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateLogSubscriptionResult:
    out: CreateLogSubscriptionResult = {}  # type: ignore[typeddict-item]
    return out
