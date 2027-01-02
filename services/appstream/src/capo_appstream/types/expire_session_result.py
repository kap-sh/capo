"""Generated from Smithy shape ``com.amazonaws.appstream#ExpireSessionResult``."""

from typing_extensions import TypedDict


class ExpireSessionResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExpireSessionResult:
    out: ExpireSessionResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExpireSessionResult:
    out: ExpireSessionResult = {}  # type: ignore[typeddict-item]
    return out
